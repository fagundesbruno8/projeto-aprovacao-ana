import { addDays } from './dates';
import type { Attempt, ISODate, Question, Review, StudyTask } from './types';
import { isValidForMetrics } from './stats';

export interface MasteryConfig {
  minQuestions: number;
  minAccuracy: number;
  recentReviewDays: number;
}

export interface MasteryEval {
  mastered: boolean;
  insufficientSample: boolean;
  distinctValid: number;
  accuracy: number | null;
  recentReview: boolean;
  studyDays: number;
  missing: string[];
}

/**
 * Domínio sugerido: ≥80% em ≥10 questões válidas distintas (última tentativa de cada),
 * revisão concluída recentemente e estudo em ≥2 dias diferentes.
 */
export function evaluateMastery(
  topicId: string,
  today: ISODate,
  cfg: MasteryConfig,
  attempts: Attempt[],
  qById: Map<string, Question>,
  reviews: Review[],
  tasks: StudyTask[],
): MasteryEval {
  const last = new Map<string, Attempt>();
  for (const a of attempts) {
    const q = qById.get(a.questionId);
    if (!isValidForMetrics(q) || !q!.topicIds.includes(topicId) || a.selected === null) continue;
    const prev = last.get(a.questionId);
    if (!prev || prev.at < a.at) last.set(a.questionId, a);
  }
  const distinctValid = last.size;
  const correct = [...last.values()].filter((a) => a.correct).length;
  const accuracy = distinctValid ? correct / distinctValid : null;
  const since = addDays(today, -cfg.recentReviewDays);
  const recentReview = reviews.some((r) => r.topicId === topicId && r.status === 'done' && !!r.doneAt && r.doneAt.slice(0, 10) >= since);
  const studyDays = new Set(
    tasks.filter((t) => t.topicId === topicId && t.status === 'done' && t.type !== 'diagnostico').map((t) => t.date),
  ).size;
  const missing: string[] = [];
  if (distinctValid < cfg.minQuestions) missing.push(`responder ${cfg.minQuestions - distinctValid} questão(ões) válida(s) distinta(s)`);
  if (accuracy === null || accuracy < cfg.minAccuracy) missing.push(`atingir ${Math.round(cfg.minAccuracy * 100)}% de acertos`);
  if (!recentReview) missing.push(`concluir uma revisão nos últimos ${cfg.recentReviewDays} dias`);
  if (studyDays < 2) missing.push('estudar em pelo menos 2 dias diferentes');
  return {
    mastered: missing.length === 0,
    insufficientSample: distinctValid < cfg.minQuestions,
    distinctValid,
    accuracy,
    recentReview,
    studyDays,
    missing,
  };
}
