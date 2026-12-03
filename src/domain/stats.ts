import type { Attempt, Question } from './types';

export interface Accuracy {
  correct: number;
  answered: number;
  unanswered: number;
  ratio: number | null; // null = sem respostas
}

export const emptyAcc = (): Accuracy => ({ correct: 0, answered: 0, unanswered: 0, ratio: null });

/** Questão conta na métrica principal só se validada e não anulada. */
export const isValidForMetrics = (q: Question | undefined) => !!q && q.validation === 'validated' && !q.annulled;

function finish(a: Accuracy): Accuracy {
  return { ...a, ratio: a.answered ? a.correct / a.answered : null };
}

/**
 * Acertos separados: `valid` (métrica principal) e `unvalidated` (questões pendentes/revisadas,
 * exibidas à parte com aviso). Anuladas ficam fora de ambas.
 */
export function accuracySplit(attempts: Attempt[], qById: Map<string, Question>, filter?: (q: Question) => boolean) {
  const valid = emptyAcc();
  const unvalidated = emptyAcc();
  for (const a of attempts) {
    const q = qById.get(a.questionId);
    if (!q || q.annulled || q.validation === 'rejected') continue;
    if (filter && !filter(q)) continue;
    const bucket = isValidForMetrics(q) ? valid : unvalidated;
    if (a.selected === null) bucket.unanswered++;
    else {
      bucket.answered++;
      if (a.correct) bucket.correct++;
    }
  }
  return { valid: finish(valid), unvalidated: finish(unvalidated) };
}

export function pct(r: number | null, digits = 0): string {
  return r === null ? '—' : `${(r * 100).toFixed(digits).replace('.', ',')}%`;
}
