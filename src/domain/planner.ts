// Motor de agenda: gera tarefas diárias sem exceder o orçamento de cada dia.
import { dayBudget } from './availability';
import { addDays, rangeInclusive, weekday, weekStart } from './dates';
import type { PriorityResult } from './priority';
import type { ISODate, ISODateTime, Settings, StudyTask, Subject, Topic } from './types';

export type Phase = 1 | 2 | 3 | 4;

export function phaseOf(date: ISODate, s: Pick<Settings, 'startDate' | 'examDate'>): Phase {
  if (date >= addDays(s.examDate, -13)) return 4;
  if (date >= addDays(s.examDate, -27)) return 3;
  if (date < addDays(s.startDate, 3)) return 1;
  return 2;
}

export const PHASE_LABEL: Record<Phase, string> = {
  1: 'Etapa 1 — diagnóstico e organização',
  2: 'Etapa 2 — primeira cobertura com questões',
  3: 'Etapa 3 — consolidação e simulados semanais',
  4: 'Etapa 4 — simulados, erros e revisão final',
};

const REVIEW_SHARE: Record<Phase, number> = { 1: 0, 2: 0.2, 3: 0.3, 4: 0.4 };
const floor5 = (n: number) => Math.floor(n / 5) * 5;

/** Divide minutos em sessões entre min e max (múltiplos de 5), sem exceder o total. */
export function splitSessions(total: number, min: number, max: number): number[] {
  const rem = floor5(total);
  if (rem <= 0) return [];
  if (rem < min) return rem >= 15 ? [rem] : [];
  const n = Math.ceil(rem / max);
  const base = floor5(rem / n);
  const out = Array(n).fill(base) as number[];
  let left = rem - base * n;
  for (let i = 0; left >= 5; i = (i + 1) % n) {
    if (out[i] + 5 > max) break;
    out[i] += 5;
    left -= 5;
  }
  return out;
}

/** Normaliza a distribuição (percentuais) para somar 1. */
export function normalizeDistribution(d: Record<string, number>, subjectIds: string[]): Record<string, number> {
  const sum = subjectIds.reduce((s, id) => s + Math.max(0, d[id] ?? 0), 0);
  const out: Record<string, number> = {};
  for (const id of subjectIds) out[id] = sum ? Math.max(0, d[id] ?? 0) / sum : 1 / subjectIds.length;
  return out;
}

export interface PlanInput {
  settings: Settings;
  subjects: Subject[];
  topics: Topic[];
  priorities: Map<string, PriorityResult>;
  fromDate: ISODate;
  usedMinutes: Record<ISODate, number>;
  covered: Set<string>;
  diagnosticsDone: Set<string>;
  organizationDone: boolean;
  /** questões validadas por disciplina: diagnóstico por questões só quando há estoque */
  validatedBySubject?: Record<string, number>;
  /** partes de estudo por tópico (padrão 1) */
  topicParts?: Record<string, number>;
  /** tópicos com o mesmo conteúdo: estudar um cobre o outro */
  equivalents?: Record<string, string[]>;
  planId: string;
  now: ISODateTime;
  newId: () => string;
}

export interface DayLoad {
  date: ISODate;
  budget: number;
  planned: number;
  phase: Phase;
}

export interface PlanOutput {
  tasks: StudyTask[];
  uncovered: Topic[];
  days: DayLoad[];
}

export function buildPlan(inp: PlanInput): PlanOutput {
  const s = inp.settings;
  const subjIds = inp.subjects.map((x) => x.id);
  const dist = normalizeDistribution(s.distribution, subjIds);
  const roots = inp.topics.filter((t) => !t.parentId && t.validation === 'validated');
  const score = (t: Topic) => inp.priorities.get(t.id)?.score ?? 0;
  const byPriority = (a: Topic, b: Topic) => score(b) - score(a) || a.order - b.order;

  const coverQ = new Map<string, { t: Topic; part: number; parts: number }[]>();
  const practiceQ = new Map<string, Topic[]>();
  for (const id of subjIds) {
    const ts = roots.filter((t) => t.subjectId === id && t.status !== 'dominado');
    coverQ.set(id, ts.filter((t) => !inp.covered.has(t.id) && (t.status === 'a_estudar' || t.status === 'em_estudo')).sort(byPriority)
      .flatMap((t) => { const n = inp.topicParts?.[t.id] ?? 1; return Array.from({ length: n }, (_, k) => ({ t, part: k + 1, parts: n })); }));
    practiceQ.set(id, [...ts].sort((a, b) => (inp.priorities.get(b.id)?.components.gap ?? 0) - (inp.priorities.get(a.id)?.components.gap ?? 0) || byPriority(a, b)));
  }
  const practiceIdx = new Map<string, number>(subjIds.map((id) => [id, 0]));
  const covered = new Set(inp.covered);
  // sem questões validadas, o diagnóstico é a autoavaliação feita no onboarding
  const diagPending = subjIds.filter((id) => !inp.diagnosticsDone.has(id) && (inp.validatedBySubject?.[id] ?? 0) >= 5);

  const swrr = new Map<string, number>(subjIds.map((id) => [id, 0]));
  let weekSeen = new Set<string>();
  let curWeek = '';
  const pickSubject = (date: ISODate): string => {
    const wk = weekStart(date);
    if (wk !== curWeek) {
      curWeek = wk;
      weekSeen = new Set();
    }
    const wd = weekday(date);
    const missing = subjIds.filter((id) => !weekSeen.has(id) && dist[id] > 0);
    if ((wd === 6 || wd === 0) && missing.length) {
      const id = missing.sort((a, b) => dist[b] - dist[a])[0];
      weekSeen.add(id);
      return id;
    }
    let best = subjIds[0];
    for (const id of subjIds) {
      swrr.set(id, swrr.get(id)! + dist[id]);
      if (swrr.get(id)! > swrr.get(best)!) best = id;
    }
    swrr.set(best, swrr.get(best)! - 1);
    weekSeen.add(best);
    return best;
  };

  const tasks: StudyTask[] = [];
  const days: DayLoad[] = [];
  const subjName = (id: string) => inp.subjects.find((x) => x.id === id)?.name ?? id;
  // createdAt crescente preserva a ordem do dia ao ordenar na interface
  const base = Date.parse(inp.now);
  let seq = 0;
  const stamp = () => (Number.isNaN(base) ? inp.now : new Date(base + seq++).toISOString());
  const mk = (date: ISODate, phase: Phase, p: Partial<StudyTask> & Pick<StudyTask, 'type' | 'title' | 'objective' | 'criterion' | 'plannedMinutes'>): StudyTask => ({
    id: inp.newId(),
    topicId: null,
    subjectId: null,
    date,
    actualMinutes: 0,
    status: 'planned',
    phase,
    planId: inp.planId,
    createdAt: stamp(),
    updatedAt: inp.now,
    ...p,
  });

  const lastDay = addDays(s.examDate, -1);
  const from = inp.fromDate > s.startDate ? inp.fromDate : s.startDate;
  for (const date of rangeInclusive(from, lastDay)) {
    const phase = phaseOf(date, s);
    let budget = Math.max(0, dayBudget(date, s) - (inp.usedMinutes[date] ?? 0));
    const eve = date === lastDay;
    if (eve) budget = floor5(budget * 0.5);
    const dayTasks: StudyTask[] = [];
    let left = floor5(budget);

    if (eve && left >= 15) {
      dayTasks.push(mk(date, phase, {
        type: 'revisao', title: 'Véspera: revisão leve', plannedMinutes: left,
        objective: 'Rever flashcards e o caderno de erros sem conteúdo novo; conferir local e documentos da prova.',
        criterion: 'Revisão leve concluída e checklist da prova conferido.',
      }));
      left = 0;
    }

    if (phase === 1 && left > 0) {
      while (diagPending.length && left >= 25) {
        const sid = diagPending.shift()!;
        const m = Math.min(30, left);
        dayTasks.push(mk(date, phase, {
          type: 'diagnostico', subjectId: sid, title: `Diagnóstico: ${subjName(sid)}`, plannedMinutes: m,
          objective: 'Resolver questões validadas da disciplina sem consultar material, para medir o ponto de partida.',
          criterion: 'Questões corrigidas e erros classificados.',
        }));
        left -= m;
      }
    }

    const mockDay = !eve && ((phase === 3 && weekday(date) === 6) || (phase === 4 && (weekday(date) === 6 || weekday(date) === 3)));
    if (mockDay && left >= 90) {
      dayTasks.push(mk(date, phase, {
        type: 'simulado', title: left >= 240 ? 'Simulado completo' : `Simulado parcial (${left} min)`, plannedMinutes: left,
        objective: 'Resolver simulado em modo prova, corrigir e registrar motivos dos erros.',
        criterion: 'Simulado entregue, correção revisada e erros classificados no caderno.',
      }));
      left = 0;
    }

    const share = REVIEW_SHARE[phase];
    if (share > 0 && left > 0) {
      const r = Math.min(left, Math.max(15, floor5(budget * share)));
      if (r >= 15) {
        dayTasks.push(mk(date, phase, {
          type: 'revisao', title: 'Revisões programadas e flashcards', plannedMinutes: r,
          objective: 'Fazer as revisões vencidas primeiro, depois as do dia e os flashcards.',
          criterion: 'Fila de revisão do dia zerada ou tempo esgotado.',
        }));
        left -= r;
      }
    }

    for (const minutes of splitSessions(left, s.sessionMin, s.sessionMax)) {
      const sid = pickSubject(date);
      const cq = coverQ.get(sid)!;
      const pq = practiceQ.get(sid)!;
      let task: StudyTask | null = null;
      if ((phase === 1 || phase === 2 || phase === 3) && cq.length) {
        const { t, part, parts } = cq.shift()!;
        if (part === parts) {
          covered.add(t.id);
          for (const eq of inp.equivalents?.[t.id] ?? []) {
            covered.add(eq);
            for (const q of coverQ.values()) for (let k = q.length - 1; k >= 0; k--) if (q[k].t.id === eq) q.splice(k, 1);
          }
        }
        task = mk(date, phase, {
          type: 'estudo', topicId: t.id, subjectId: sid, plannedMinutes: minutes, part, parts,
          title: `${phase === 3 ? 'Cobertura tardia' : 'Estudar'}: ${t.title}${parts > 1 ? ` (parte ${part}/${parts})` : ''}`,
          objective: 'Ler o texto oficial e o material do tópico, escrever um resumo de memória e resolver questões do tópico.',
          criterion: 'Resumo de memória feito e pelo menos 10 questões (ou todas as disponíveis) corrigidas.',
          reason: inp.priorities.get(t.id)?.reason,
        });
      } else if (pq.length) {
        const i = practiceIdx.get(sid)! % pq.length;
        practiceIdx.set(sid, i + 1);
        const t = pq[i];
        const erros = phase === 4 && i % 2 === 1;
        task = mk(date, phase, {
          type: erros ? 'erros' : 'questoes', topicId: t.id, subjectId: sid, plannedMinutes: minutes,
          title: erros ? `Caderno de erros: ${subjName(sid)}` : `Questões: ${t.title}`,
          objective: erros
            ? 'Refazer questões erradas da disciplina sem olhar o gabarito e reler as explicações.'
            : 'Resolver questões do tópico e classificar cada erro no caderno.',
          criterion: erros ? 'Erros refeitos e notas atualizadas.' : 'Pelo menos 15 questões corrigidas e erros classificados.',
          reason: inp.priorities.get(t.id)?.reason,
        });
      }
      if (task) dayTasks.push(task);
    }

    tasks.push(...dayTasks);
    days.push({ date, budget: dayBudget(date, s), planned: dayTasks.reduce((x, t) => x + t.plannedMinutes, 0) + (inp.usedMinutes[date] ?? 0), phase });
  }

  const uncovered = roots.filter((t) => t.status !== 'dominado' && !covered.has(t.id));
  return { tasks, uncovered, days };
}

/**
 * Seleção para replanejar a partir de `today`: tarefas passadas não feitas viram 'missed'
 * (histórico preservado); futuras planejadas automáticas são substituídas; o resto é mantido.
 */
export function selectForReplan(tasks: StudyTask[], today: ISODate) {
  const toMiss: string[] = [];
  const toDelete: string[] = [];
  const usedMinutes: Record<ISODate, number> = {};
  for (const t of tasks) {
    if (t.date < today) {
      if (t.status === 'planned' || t.status === 'in_progress') toMiss.push(t.id);
      continue;
    }
    const keep = t.status !== 'planned' || t.manual || t.actualMinutes > 0;
    if (!keep) toDelete.push(t.id);
    else if (t.status !== 'skipped') usedMinutes[t.date] = (usedMinutes[t.date] ?? 0) + Math.max(t.plannedMinutes, t.actualMinutes);
  }
  return { toMiss, toDelete, usedMinutes };
}
