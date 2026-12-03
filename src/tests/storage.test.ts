import 'fake-indexeddb/auto';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { AppDB } from '../storage/db';
import { seedIfNeeded } from '../storage/seed';
import * as A from '../storage/actions';
import { exportBackup, previewBackup, restoreBackup, wipeAll } from '../storage/backup';

let db: AppDB;
let n = 0;
beforeEach(async () => {
  db = new AppDB(`teste-${n++}`);
  await seedIfNeeded(db);
  await A.saveSettings(db, { onboarded: true });
});
afterEach(async () => {
  db.close();
});

describe('persistência e integração', () => {
  it('carga inicial com edital, fontes e configurações padrão', async () => {
    expect(await db.subjects.count()).toBe(5);
    expect((await db.topics.toArray()).filter((t) => !t.parentId)).toHaveLength(65);
    const s = await A.getSettings(db);
    expect(s.weekdayMinutes).toEqual([180, 120, 120, 120, 120, 120, 180]);
    expect(await seedIfNeeded(db)).toBe('ok');
  });

  it('dados persistem após fechar e reabrir o banco', async () => {
    const name = db.name;
    await A.saveSettings(db, { goalPct: 85 });
    db.close();
    const again = new AppDB(name);
    expect((await again.settings.get('main'))!.goalPct).toBe(85);
    again.close();
  });

  it('plano → sessão com cronômetro → conclusão → revisão agendada', async () => {
    const sum = await A.generatePlan(db, '2026-12-07');
    expect(sum.created).toBeGreaterThan(50);
    expect(sum.overBudgetDays).toEqual([]);
    const task = (await db.tasks.where('date').equals('2026-12-07').toArray()).find((t) => t.type === 'estudo')!;
    const t0 = new Date('2026-12-07T13:00:00Z');
    await A.startTask(db, task.id, t0);
    await A.pauseTask(db, task.id, new Date('2026-12-07T13:20:00Z'));
    await A.startTask(db, task.id, new Date('2026-12-07T13:30:00Z'));
    expect(await A.taskSeconds(db, task.id, new Date('2026-12-07T13:40:00Z'))).toBe(1800);
    await A.completeTask(db, task.id, { criterionMet: true }, new Date('2026-12-07T13:45:00Z'));
    const done = (await db.tasks.get(task.id))!;
    expect(done).toMatchObject({ status: 'done', actualMinutes: 35 });
    expect((await db.topics.get(task.topicId!))!.status).toBe('estudado');
    const rev = await db.reviews.where('topicId').equals(task.topicId!).toArray();
    expect(rev[0].dueDate).toBe('2026-12-08');
  });

  it('replanejar preserva histórico e marca atrasos', async () => {
    await A.generatePlan(db, '2026-12-07');
    const first = (await db.tasks.where('date').equals('2026-12-07').toArray())[0];
    await A.completeTask(db, first.id, { criterionMet: true, manualMinutes: 30 });
    await A.generatePlan(db, '2026-12-09');
    expect((await db.tasks.get(first.id))!.status).toBe('done');
    const missed = await db.tasks.where('date').equals('2026-12-08').toArray();
    expect(missed.every((t) => t.status === 'missed')).toBe(true);
    const s = await A.getSettings(db);
    const { dayBudget } = await import('../domain/availability');
    const byDay = new Map<string, number>();
    for (const t of await db.tasks.toArray()) if (t.date >= '2026-12-09') byDay.set(t.date, (byDay.get(t.date) ?? 0) + t.plannedMinutes);
    for (const [d, m] of byDay) expect(m).toBeLessThanOrEqual(dayBudget(d, s));
  });

  it('erro alimenta caderno e revisão; acerto posterior avança o intervalo', async () => {
    const q = (await db.questions.toArray())[0];
    const wrong = (q.correctOption + 1) % 5;
    await A.answerQuestion(db, { questionId: q.id, selected: wrong, confidence: 'alta', seconds: 40, mode: 'treino' }, '2026-12-10');
    expect(await db.errors.where('questionId').equals(q.id).count()).toBe(1);
    let r = (await db.reviews.where('questionId').equals(q.id).toArray()).filter((x) => x.status === 'pending');
    expect(r).toHaveLength(1);
    expect(r[0]).toMatchObject({ dueDate: '2026-12-11', step: 0 });
    await A.answerQuestion(db, { questionId: q.id, selected: q.correctOption, confidence: 'media', seconds: 20, mode: 'revisao' }, '2026-12-11');
    r = (await db.reviews.where('questionId').equals(q.id).toArray()).filter((x) => x.status === 'pending');
    expect(r[0]).toMatchObject({ dueDate: '2026-12-14', step: 1 });
  });

  it('simulado em modo prova persiste e é entregue ao vencer o prazo', async () => {
    const qs = (await db.questions.toArray()).slice(0, 5);
    const start = new Date('2026-12-20T13:00:00Z');
    const m = await A.createMock(db, { title: 'Parcial', mode: 'prova', kind: 'parcial', questionIds: qs.map((q) => q.id), durationMinutes: 20 }, start);
    await A.saveMockState(db, m.id, { answers: { [qs[0].id]: qs[0].correctOption }, doubts: [qs[1].id], current: 2 });
    expect(await A.autoSubmitExpired(db, new Date('2026-12-20T13:10:00Z'))).toBe(0);
    expect(await A.autoSubmitExpired(db, new Date('2026-12-20T13:21:00Z'))).toBe(1);
    const done = (await db.mocks.get(m.id))!;
    expect(done.result).toMatchObject({ total: 5, correct: 1, answered: 1, minimums: null, officialCriteriaApplied: false, unvalidatedCount: 5 });
    expect(await db.attempts.where('mockId').equals(m.id).count()).toBe(5);
  });

  it('importação detecta duplicatas e força questões de IA como pendentes', async () => {
    const q = (await db.questions.toArray())[0];
    const r = await A.importQuestions(db, [
      { ...q, validation: 'validated' },
      { ...q, stem: 'Outra questão totalmente nova sobre prazos', validation: 'validated', origin: 'ai_original' },
    ], 'teste');
    expect(r.added).toBe(1);
    expect(r.dupes).toHaveLength(1);
    const novo = (await db.questions.toArray()).find((x) => x.stem.startsWith('Outra'))!;
    expect(novo.validation).toBe('pending');
  });

  it('backup round-trip restaura todo o progresso', async () => {
    await A.generatePlan(db, '2026-12-07');
    const q = (await db.questions.toArray())[0];
    await A.answerQuestion(db, { questionId: q.id, selected: 0, confidence: null, seconds: 10, mode: 'treino' });
    await A.setTopicStatus(db, 'ce-16', 'dominado');
    const b = await exportBackup(db);
    const raw = JSON.stringify(b);
    await wipeAll(db);
    expect(await db.tasks.count()).toBe(0);
    const p = previewBackup(raw);
    expect(p.ok).toBe(true);
    await restoreBackup(db, p.data!);
    expect(await db.tasks.count()).toBe(b.tables.tasks.length);
    expect(await db.attempts.count()).toBe(1);
    expect((await db.topics.get('ce-16'))!.status).toBe('dominado');
  });

  it('backup inválido é recusado sem gravar nada', async () => {
    expect(previewBackup('não é json').ok).toBe(false);
    expect(previewBackup(JSON.stringify({ app: 'outro' })).ok).toBe(false);
    const b = await exportBackup(db);
    (b.tables.attempts as unknown[]).push({ id: 'x', questionId: 'inexistente' });
    const p = previewBackup(JSON.stringify(b));
    expect(p.ok).toBe(false);
    expect(p.errors.join()).toMatch(/inexistente/);
  });
});

describe('compatibilidade e conversas', () => {
  it('backup da versão 1 (sem conversas) ainda é aceito', async () => {
    const d = new AppDB('teste-compat');
    await seedIfNeeded(d);
    const b = await exportBackup(d);
    const old = { ...b, schemaVersion: 1, tables: { ...b.tables } } as Record<string, unknown> & { tables: Record<string, unknown> };
    delete old.tables.chats;
    const p = previewBackup(JSON.stringify(old));
    expect(p.ok).toBe(true);
    expect(p.counts.chats).toBe(0);
    d.close();
  });
  it('conversas com a IA entram no backup', async () => {
    const d = new AppDB('teste-chat');
    await seedIfNeeded(d);
    await d.chats.put({ id: 'c1', topicId: 'ce-16', title: 'dúvida', provider: 'claude', model: 'claude-opus-5-5', messages: [{ role: 'user', content: 'oi', at: '2026-12-04T00:00:00Z' }], createdAt: '', updatedAt: '' });
    const b = await exportBackup(d);
    expect(b.tables.chats).toHaveLength(1);
    expect(JSON.stringify(b)).not.toMatch(/sk-ant|sk-proj/);
    d.close();
  });
});
