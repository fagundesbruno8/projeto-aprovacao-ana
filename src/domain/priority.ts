// Prioridade semanal: peso oficial 40% · lacuna de desempenho 35% · urgência de revisão 15% · não coberto 10%.
import type { KanbanStatus, Subject, Topic } from './types';

export const PRIORITY_WEIGHTS = { weight: 0.4, gap: 0.35, review: 0.15, uncovered: 0.1 };
export const NEUTRAL = 0.5;
export const MIN_SAMPLE_FOR_GAP = 5;

export interface TopicSignals {
  /** acertos válidos do tópico (null = sem dados) */
  accuracy: number | null;
  answered: number;
  overdueReviews: number;
  status: KanbanStatus;
  /** autoavaliação 1–5 da disciplina (identificada como tal) */
  selfAssessment?: number | null;
  manualBoost?: number;
}

export interface PriorityResult {
  topicId: string;
  score: number;
  components: { weight: number; gap: number; review: number; uncovered: number };
  reason: string;
}

export function topicWeights(subjects: Subject[], topics: Topic[]): Map<string, number> {
  const count = new Map<string, number>();
  for (const t of topics) if (!t.parentId) count.set(t.subjectId, (count.get(t.subjectId) ?? 0) + 1);
  const raw = new Map<string, number>();
  for (const t of topics) {
    if (t.parentId) continue;
    const s = subjects.find((x) => x.id === t.subjectId);
    raw.set(t.id, (s?.officialQuestions ?? 0) / (count.get(t.subjectId) || 1));
  }
  const max = Math.max(0, ...raw.values());
  const out = new Map<string, number>();
  for (const [k, v] of raw) out.set(k, max ? v / max : NEUTRAL);
  return out;
}

const uncoveredValue: Record<KanbanStatus, number> = { a_estudar: 1, em_estudo: 0.5, estudado: 0, em_revisao: 0, dominado: 0 };

export function priority(topicId: string, weightNorm: number, sig: TopicSignals): PriorityResult {
  let gap = NEUTRAL;
  let gapWhy = 'sem dados de desempenho (valor neutro)';
  if (sig.accuracy !== null && sig.answered >= MIN_SAMPLE_FOR_GAP) {
    gap = 1 - sig.accuracy;
    gapWhy = `acertos ${Math.round(sig.accuracy * 100)}% em ${sig.answered} questões`;
  } else if (sig.selfAssessment) {
    gap = (5 - sig.selfAssessment) / 4;
    gapWhy = `autoavaliação ${sig.selfAssessment}/5 (não é desempenho medido)`;
  } else if (sig.answered > 0) {
    gapWhy = `amostra insuficiente (${sig.answered} questões) — valor neutro`;
  }
  const review = Math.min(1, sig.overdueReviews / 3);
  const uncovered = uncoveredValue[sig.status];
  const W = PRIORITY_WEIGHTS;
  let score = W.weight * weightNorm + W.gap * gap + W.review * review + W.uncovered * uncovered;
  const boost = sig.manualBoost ?? 0;
  score = Math.max(0, Math.min(1.5, score + boost));
  const parts = [
    `peso oficial ${Math.round(weightNorm * 100)}%`,
    gapWhy,
    review ? `${sig.overdueReviews} revisão(ões) vencida(s)` : null,
    uncovered === 1 ? 'ainda não estudado' : uncovered ? 'estudo em andamento' : null,
    boost ? `ajuste manual ${boost > 0 ? '+' : ''}${boost}` : null,
  ].filter(Boolean);
  return { topicId, score, components: { weight: weightNorm, gap, review, uncovered }, reason: parts.join(' · ') };
}
