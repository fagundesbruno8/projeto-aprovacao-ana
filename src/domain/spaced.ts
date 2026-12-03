import { addDays } from './dates';
import type { ISODate } from './types';

export const DEFAULT_INTERVALS = [1, 3, 7, 14, 30];

export interface NextReview {
  step: number;
  interval: number;
  dueDate: ISODate | null; // null = não cabe antes da prova
}

/**
 * Próxima revisão. Acerto avança um passo; erro reinicia no intervalo curto.
 * A data é limitada à véspera da prova; se nem a véspera couber, não agenda.
 */
export function nextReview(
  currentStep: number | null,
  success: boolean,
  from: ISODate,
  examDate: ISODate,
  intervals: number[] = DEFAULT_INTERVALS,
): NextReview {
  const step = !success || currentStep === null ? 0 : Math.min(currentStep + 1, intervals.length - 1);
  const interval = intervals[step];
  let due = addDays(from, interval);
  const lastDay = addDays(examDate, -1);
  if (due > lastDay) due = lastDay;
  if (due <= from) return { step, interval, dueDate: null };
  return { step, interval, dueDate: due };
}
