// Regras de negócio com persistência. Recebem o banco como parâmetro para serem testáveis.
import { dayBudget } from '../domain/availability';
import { addDays, todayInTZ } from '../domain/dates';
import { questionHash } from '../domain/dedupe';
import { evaluateMastery } from '../domain/mastery';
import { buildPlan, selectForReplan } from '../domain/planner';
import { priority, topicWeights, type PriorityResult } from '../domain/priority';
import { type OfficialRules, isCorrect, scoreMock } from '../domain/scoring';
import { nextReview } from '../domain/spaced';
import { accuracySplit } from '../domain/stats';
import * as T from '../domain/timer';
import type {
  Confidence, ErrorReason, ISODate, KanbanStatus, Mock, Question, Settings, StudyTask, Topic,
} from '../domain/types';
import { type AppDB, nowISO, uid } from './db';
import { EDITAL, EDITAL_VERSION } from './seed';
import { equivalentsMap, topicParts } from '../services/guides';

export async function audit(db: AppDB, entity: string, entityId: string, action: string, detail = '') {
  await db.audit.put({ id: uid(), at: nowISO(), entity, entityId, action, detail });
}

export async function getSettings(db: AppDB): Promise<Settings> {
  const s = await db.settings.get('main');
  if (!s) throw new Error('Configurações ausentes — recarregue o app.');
  return s;
}

export async function saveSettings(db: AppDB, patch: Partial<Settings>) {
  const s = await getSettings(db);
  await db.settings.put({ ...s, ...patch, id: 'main' });
  await audit(db, 'settings', 'main', 'alteração', Object.keys(patch).join(', '));
}

export const STATUS_LABEL: Record<KanbanStatus, string> = {
  a_estudar: 'A estudar',
  em_estudo: 'Em estudo',
  estudado: 'Estudado',
  em_revisao: 'Em revisão',
  dominado: 'Dominado',
};
export const STATUS_ORDER: KanbanStatus[] = ['a_estudar', 'em_estudo', 'estudado', 'em_revisao', 'dominado'];

export async function setTopicStatus(db: AppDB, topicId: string, status: KanbanStatus, why = 'manual') {
  const t = await db.topics.get(topicId);
  if (!t || t.status === status) return;
  await db.topics.update(topicId, { status, updatedAt: nowISO() });
  await audit(db, 'topic', topicId, 'status', `${STATUS_LABEL[t.status]} → ${STATUS_LABEL[status]} (${why})`);
}

export function officialRules(): OfficialRules {
  return {
    validated: EDITAL.validation.status === 'validated',
    blocks: EDITAL.official.matrix.blocks as OfficialRules['blocks'],
    minimums: EDITAL.official.minimums as OfficialRules['minimums'],
  };
}

// ---------- prioridade e plano ----------

export async function computePriorities(db: AppDB, today: ISODate): Promise<Map<string, PriorityResult>> {
  const [subjects, topics, attempts, questions, reviews, settings] = await Promise.all([
    db.subjects.toArray(), db.topics.toArray(), db.attempts.toArray(), db.questions.toArray(), db.reviews.toArray(), getSettings(db),
  ]);
  const qById = new Map(questions.map((q) => [q.id, q]));
  const weights = topicWeights(subjects, topics);
  const out = new Map<string, PriorityResult>();
  for (const t of topics) {
    if (t.parentId) continue;
    const acc = accuracySplit(attempts, qById, (q) => q.topicIds.includes(t.id)).valid;
    const overdue = reviews.filter((r) => r.topicId === t.id && r.status === 'pending' && r.dueDate < today).length;
    out.set(t.id, priority(t.id, weights.get(t.id) ?? 0.5, {
      accuracy: acc.ratio,
      answered: acc.answered,
      overdueReviews: overdue,
      status: t.status,
      selfAssessment: settings.selfAssessment[t.subjectId] ?? null,
      manualBoost: settings.manualPriority[t.id] ?? 0,
    }));
  }
  return out;
}

export interface PlanSummary {
  created: number;
  missed: number;
  removed: number;
  uncovered: Topic[];
  overBudgetDays: string[];
}

/** Gera (ou regera) a agenda a partir de hoje, preservando histórico e tarefas feitas/manuais. */
export async function generatePlan(db: AppDB, today: ISODate = todayInTZ(), reason = 'replanejamento'): Promise<PlanSummary> {
  const settings = await getSettings(db);
  const [subjects, topics, tasks] = await Promise.all([db.subjects.toArray(), db.topics.toArray(), db.tasks.toArray()]);
  const priorities = await computePriorities(db, today);
  const sel = selectForReplan(tasks, today);
  const kept = tasks.filter((t) => !sel.toDelete.includes(t.id));
  const covered = new Set(kept.filter((t) => t.type === 'estudo' && (t.status === 'done' || t.status === 'in_progress' || (t.date >= today && t.status === 'planned'))).map((t) => t.topicId!));
  for (const t of topics) if (!t.parentId && ['estudado', 'em_revisao', 'dominado'].includes(t.status)) covered.add(t.id);
  const diagnosticsDone = new Set(kept.filter((t) => t.type === 'diagnostico' && t.status !== 'missed' && t.status !== 'skipped').map((t) => t.subjectId!));
  for (const [sid, v] of Object.entries(settings.selfAssessment)) if (v) diagnosticsDone.add(sid);
  const organizationDone = kept.some((t) => t.type === 'organizacao' && t.status !== 'missed');
  const validatedBySubject: Record<string, number> = {};
  for (const q of await db.questions.toArray()) if (q.validation === 'validated' && !q.annulled) validatedBySubject[q.subjectId] = (validatedBySubject[q.subjectId] ?? 0) + 1;
  const planId = uid();
  const now = nowISO();
  const out = buildPlan({
    settings, subjects, topics, priorities, fromDate: today, usedMinutes: sel.usedMinutes, covered,
    diagnosticsDone, organizationDone, validatedBySubject, planId, now, newId: uid,
    equivalents: equivalentsMap(),
    topicParts: Object.fromEntries(topics.filter((t) => !t.parentId).map((t) => [t.id, topicParts(t.id)])),
  });
  await db.transaction('rw', db.tasks, db.audit, async () => {
    for (const id of sel.toMiss) await db.tasks.update(id, { status: 'missed', updatedAt: now });
    await db.tasks.bulkDelete(sel.toDelete);
    await db.tasks.bulkPut(out.tasks);
    await audit(db, 'plan', planId, reason, `${out.tasks.length} tarefas criadas, ${sel.toMiss.length} atrasadas registradas, ${sel.toDelete.length} futuras substituídas; ${out.uncovered.length} tópico(s) sem espaço na cobertura`);
  });
  await db.meta.put({ key: 'lastPlan', value: { at: now, planId, uncovered: out.uncovered.map((t) => t.id) } });
  return {
    created: out.tasks.length, missed: sel.toMiss.length, removed: sel.toDelete.length, uncovered: out.uncovered,
    overBudgetDays: out.days.filter((d) => d.planned > d.budget).map((d) => d.date),
  };
}

// ---------- tarefas e sessões ----------

export async function activeSession(db: AppDB, taskId: string) {
  return (await db.sessions.where('taskId').equals(taskId).toArray()).find((s) => s.end === null) ?? null;
}

export async function startTask(db: AppDB, taskId: string, now = new Date()) {
  // só um cronômetro rodando por vez
  const running = (await db.sessions.toArray()).filter((s) => s.running && s.taskId !== taskId);
  for (const s of running) await pauseTask(db, s.taskId, now);
  let s = await activeSession(db, taskId);
  if (!s) {
    s = { id: uid(), taskId, start: now.toISOString(), end: null, activeSeconds: 0, running: false, lastResumedAt: null };
  }
  const t = T.start(s, now);
  await db.sessions.put({ ...s, ...t });
  await db.tasks.update(taskId, { status: 'in_progress', updatedAt: now.toISOString() });
}

export async function pauseTask(db: AppDB, taskId: string, now = new Date()) {
  const s = await activeSession(db, taskId);
  if (!s) return;
  await db.sessions.put({ ...s, ...T.pause(s, now) });
}

export async function taskSeconds(db: AppDB, taskId: string, now = new Date()) {
  const ss = await db.sessions.where('taskId').equals(taskId).toArray();
  return ss.reduce((sum, s) => sum + T.elapsed(s, now), 0);
}

/** Conclui a tarefa: fecha a sessão, grava minutos reais e alimenta revisão/kanban. */
export async function completeTask(db: AppDB, taskId: string, opts: { criterionMet: boolean; manualMinutes?: number }, now = new Date()) {
  const task = await db.tasks.get(taskId);
  if (!task) throw new Error('Tarefa não encontrada');
  const s = await activeSession(db, taskId);
  if (s) await db.sessions.put({ ...s, ...T.pause(s, now), end: now.toISOString() });
  const secs = await taskSeconds(db, taskId, now);
  const actual = opts.manualMinutes ?? Math.round(secs / 60);
  await db.tasks.update(taskId, { status: opts.criterionMet ? 'done' : 'skipped', actualMinutes: actual, updatedAt: now.toISOString() });
  await audit(db, 'task', taskId, opts.criterionMet ? 'concluída' : 'encerrada sem critério', `${task.title} — ${actual} min`);
  if (opts.criterionMet && task.type === 'estudo' && task.topicId) {
    const topic = await db.topics.get(task.topicId);
    if (topic && (topic.status === 'a_estudar' || topic.status === 'em_estudo')) await setTopicStatus(db, topic.id, 'estudado', 'sessão de estudo concluída');
    await scheduleTopicReview(db, task.topicId, todayInTZ(now), true);
  }
}

export async function logManual(db: AppDB, p: { date: ISODate; minutes: number; title: string; topicId: string | null; type: StudyTask['type'] }) {
  if (p.minutes <= 0 || p.minutes > 600) throw new Error('Minutos devem estar entre 1 e 600.');
  const topic = p.topicId ? await db.topics.get(p.topicId) : null;
  const now = nowISO();
  const s = await getSettings(db);
  const { phaseOf } = await import('../domain/planner');
  const t: StudyTask = {
    id: uid(), topicId: p.topicId, subjectId: topic?.subjectId ?? null, date: p.date, type: p.type, title: p.title || 'Registro manual',
    objective: 'Registro manual de estudo.', criterion: 'Registrado pela usuária.', plannedMinutes: p.minutes, actualMinutes: p.minutes,
    status: 'done', phase: phaseOf(p.date, s), planId: 'manual', manual: true, createdAt: now, updatedAt: now,
  };
  await db.tasks.put(t);
  await audit(db, 'task', t.id, 'registro manual', `${p.minutes} min em ${p.date}`);
  if (p.topicId && p.type === 'estudo') await scheduleTopicReview(db, p.topicId, p.date, true);
  return t;
}

/** Reagenda; devolve aviso se o dia de destino ficar acima do orçamento (não bloqueia). */
export async function rescheduleTask(db: AppDB, taskId: string, date: ISODate): Promise<string | null> {
  const s = await getSettings(db);
  const task = await db.tasks.get(taskId);
  if (!task) throw new Error('Tarefa não encontrada');
  if (date >= s.examDate) throw new Error('Não é possível agendar no dia da prova ou depois.');
  const budget = dayBudget(date, s);
  const used = (await db.tasks.where('date').equals(date).toArray()).filter((t) => t.status !== 'skipped' && t.status !== 'missed').reduce((x, t) => x + t.plannedMinutes, 0);
  await db.tasks.update(taskId, { date, status: 'planned', manual: true, updatedAt: nowISO() });
  await audit(db, 'task', taskId, 'reagendada', `${task.date} → ${date}`);
  if (budget === 0) return 'Dia bloqueado ou sem disponibilidade: a tarefa ficou acima do orçamento.';
  if (used + task.plannedMinutes > budget) return `O dia passa a ter ${used + task.plannedMinutes} min planejados para ${budget} disponíveis.`;
  return null;
}

// ---------- revisão espaçada ----------

export async function scheduleTopicReview(db: AppDB, topicId: string, from: ISODate, success: boolean) {
  const s = await getSettings(db);
  const pending = (await db.reviews.where('topicId').equals(topicId).toArray()).filter((r) => r.status === 'pending' && !r.questionId);
  const lastStep = pending.length ? Math.max(...pending.map((r) => r.step)) : null;
  const nr = nextReview(lastStep, success, from, s.examDate, s.reviewIntervals);
  for (const r of pending) await db.reviews.delete(r.id);
  if (!nr.dueDate) return null;
  const r = { id: uid(), topicId, questionId: null, dueDate: nr.dueDate, interval: nr.interval, step: nr.step, reason: success ? 'estudo' : 'erro', status: 'pending', createdAt: nowISO(), doneAt: null } as const;
  await db.reviews.put({ ...r });
  return r;
}

export async function completeReview(db: AppDB, reviewId: string, success: boolean, today: ISODate = todayInTZ()) {
  const r = await db.reviews.get(reviewId);
  if (!r) return;
  const s = await getSettings(db);
  await db.reviews.update(reviewId, { status: 'done', doneAt: nowISO() });
  const nr = nextReview(r.step, success, today, s.examDate, s.reviewIntervals);
  if (nr.dueDate)
    await db.reviews.put({ id: uid(), topicId: r.topicId, questionId: r.questionId, dueDate: nr.dueDate, interval: nr.interval, step: nr.step, reason: success ? 'acerto' : 'erro', status: 'pending', createdAt: nowISO(), doneAt: null });
  if (r.topicId) {
    const t = await db.topics.get(r.topicId);
    if (t && t.status === 'estudado') await setTopicStatus(db, t.id, 'em_revisao', 'revisão concluída');
  }
}

export async function gradeFlashcard(db: AppDB, id: string, success: boolean, today: ISODate = todayInTZ()) {
  const f = await db.flashcards.get(id);
  if (!f) return;
  const s = await getSettings(db);
  const nr = nextReview(f.step < 0 ? null : f.step, success, today, s.examDate, s.reviewIntervals);
  await db.flashcards.update(id, { step: nr.step, dueDate: nr.dueDate ?? addDays(s.examDate, 1), lapses: f.lapses + (success ? 0 : 1) });
}

// ---------- questões ----------

export async function answerQuestion(
  db: AppDB,
  p: { questionId: string; selected: number | null; confidence: Confidence | null; seconds: number; mode: 'treino' | 'diagnostico' | 'revisao' },
  today: ISODate = todayInTZ(),
) {
  const q = await db.questions.get(p.questionId);
  if (!q) throw new Error('Questão não encontrada');
  const correct = isCorrect(q, p.selected);
  const attempt = { id: uid(), questionId: q.id, selected: p.selected, correct, confidence: p.confidence, seconds: Math.round(p.seconds), mode: p.mode, at: nowISO() };
  await db.attempts.put(attempt);
  await afterAnswer(db, q, attempt.id, correct, today);
  return attempt;
}

async function afterAnswer(db: AppDB, q: Question, attemptId: string, correct: boolean, today: ISODate) {
  const s = await getSettings(db);
  const pending = (await db.reviews.where('questionId').equals(q.id).toArray()).filter((r) => r.status === 'pending');
  const lastStep = pending.length ? Math.max(...pending.map((r) => r.step)) : null;
  // revisões vencidas contam como feitas (histórico); futuras são substituídas
  for (const r of pending) {
    if (r.dueDate <= today) await db.reviews.update(r.id, { status: 'done', doneAt: nowISO() });
    else await db.reviews.delete(r.id);
  }
  if (!correct) {
    await db.errors.put({ id: uid(), questionId: q.id, attemptId, reason: null, confidence: null, note: '', createdAt: nowISO() });
  }
  // acertos só entram na fila se já havia revisão (a questão foi errada antes)
  if (!correct || lastStep !== null) {
    const nr = nextReview(lastStep, correct, today, s.examDate, s.reviewIntervals);
    if (nr.dueDate)
      await db.reviews.put({ id: uid(), topicId: q.topicIds[0] ?? null, questionId: q.id, dueDate: nr.dueDate, interval: nr.interval, step: nr.step, reason: correct ? 'acerto' : 'erro', status: 'pending', createdAt: nowISO(), doneAt: null });
  }
  for (const tid of q.topicIds) {
    const t = await db.topics.get(tid);
    if (t?.status === 'a_estudar') await setTopicStatus(db, tid, 'em_estudo', 'questão respondida');
  }
}

export async function classifyError(db: AppDB, id: string, patch: { reason?: ErrorReason | null; confidence?: Confidence | null; note?: string }) {
  await db.errors.update(id, patch);
}

export type NewQuestion = Omit<Question, 'id' | 'hash' | 'createdAt'>;

export async function importQuestions(db: AppDB, items: NewQuestion[], label: string) {
  const existing = new Set((await db.questions.toArray()).map((q) => q.hash));
  let added = 0;
  const dupes: string[] = [];
  for (const it of items) {
    const hash = questionHash(it.stem, it.options);
    if (existing.has(hash)) {
      dupes.push(it.stem.slice(0, 80));
      continue;
    }
    existing.add(hash);
    // questão de IA nunca entra como validada
    const validation = it.origin === 'ai_original' ? 'pending' : it.validation;
    await db.questions.put({ ...it, validation, id: uid(), hash, createdAt: nowISO() });
    added++;
  }
  await audit(db, 'questions', label, 'importação', `${added} adicionadas, ${dupes.length} duplicadas ignoradas`);
  return { added, dupes };
}

export async function toggleGuideItem(db: AppDB, taskId: string, key: string) {
  const t = await db.tasks.get(taskId);
  if (!t) return;
  const checklist = { ...(t.checklist ?? {}), [key]: !t.checklist?.[key] };
  await db.tasks.update(taskId, { checklist, updatedAt: nowISO() });
}

export async function setQuestionFlags(db: AppDB, id: string, patch: Partial<Pick<Question, 'validation' | 'annulled' | 'difficulty'>>) {
  await db.questions.update(id, patch);
  await audit(db, 'question', id, 'alteração', JSON.stringify(patch));
}

// ---------- domínio ----------

export async function masteryFor(db: AppDB, topicId: string, today = todayInTZ()) {
  const [s, attempts, questions, reviews, tasks] = await Promise.all([getSettings(db), db.attempts.toArray(), db.questions.toArray(), db.reviews.toArray(), db.tasks.toArray()]);
  return evaluateMastery(topicId, today, { minQuestions: s.masteryMinQuestions, minAccuracy: s.masteryMinAccuracy, recentReviewDays: s.masteryRecentReviewDays }, attempts, new Map(questions.map((q) => [q.id, q])), reviews, tasks);
}

// ---------- simulados ----------

export async function createMock(db: AppDB, p: { title: string; mode: 'treino' | 'prova'; kind: 'oficial' | 'parcial'; questionIds: string[]; durationMinutes: number }, now = new Date()) {
  if (!p.questionIds.length) throw new Error('Nenhuma questão disponível para o simulado.');
  const mock: Mock = {
    id: uid(), title: p.title, mode: p.mode, kind: p.kind, questionIds: p.questionIds,
    matrixSnapshot: EDITAL.official.matrix.blocks as Mock['matrixSnapshot'], editalVersion: EDITAL_VERSION,
    answers: {}, doubts: [], current: 0, startedAt: now.toISOString(), durationMinutes: p.durationMinutes,
    deadline: p.mode === 'prova' ? new Date(now.getTime() + p.durationMinutes * 60000).toISOString() : null,
    submittedAt: null, result: null,
  };
  await db.mocks.put(mock);
  await audit(db, 'mock', mock.id, 'iniciado', `${p.title} (${p.questionIds.length} questões)`);
  return mock;
}

export async function saveMockState(db: AppDB, id: string, patch: Partial<Pick<Mock, 'answers' | 'doubts' | 'current'>>) {
  const m = await db.mocks.get(id);
  if (!m || m.submittedAt) return;
  await db.mocks.update(id, patch);
}

export async function submitMock(db: AppDB, id: string, now = new Date(), today: ISODate = todayInTZ(now)) {
  const m = await db.mocks.get(id);
  if (!m || m.submittedAt) return m;
  const qs = await db.questions.bulkGet(m.questionIds);
  const qById = new Map(qs.filter(Boolean).map((q) => [q!.id, q!]));
  const result = scoreMock(m, qById, officialRules());
  await db.mocks.update(id, { submittedAt: now.toISOString(), result });
  for (const qid of m.questionIds) {
    const q = qById.get(qid);
    if (!q) continue;
    const sel = m.answers[qid] ?? null;
    const correct = isCorrect(q, sel);
    const a = { id: uid(), questionId: qid, selected: sel, correct, confidence: null, seconds: 0, mode: 'simulado' as const, mockId: id, at: now.toISOString() };
    await db.attempts.put(a);
    if (sel !== null && !q.annulled) await afterAnswer(db, q, a.id, correct, today);
  }
  await audit(db, 'mock', id, 'entregue', `${result.correct}/${result.total}`);
  return db.mocks.get(id);
}

/** Simulados em modo prova com prazo vencido são entregues automaticamente. */
export async function autoSubmitExpired(db: AppDB, now = new Date()) {
  const open = (await db.mocks.toArray()).filter((m) => !m.submittedAt && m.deadline && new Date(m.deadline) <= now);
  for (const m of open) await submitMock(db, m.id, now);
  return open.length;
}

// ---------- exclusões ----------

export async function deleteQuestion(db: AppDB, id: string) {
  await db.transaction('rw', [db.questions, db.attempts, db.reviews, db.errors, db.audit], async () => {
    await db.questions.delete(id);
    await db.attempts.where('questionId').equals(id).delete();
    await db.reviews.where('questionId').equals(id).delete();
    await db.errors.where('questionId').equals(id).delete();
    await audit(db, 'question', id, 'excluída');
  });
}
