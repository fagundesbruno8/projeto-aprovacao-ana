import { addDays, rangeInclusive, weekday } from './dates';
import type { ISODate, Settings } from './types';

export type AvailabilitySettings = Pick<Settings, 'examDate' | 'startDate' | 'weekdayMinutes' | 'blockedDates' | 'breakMinutes' | 'sessionMax'>;

/** Orçamento bruto do dia: zero em dias bloqueados, no dia da prova e fora do período. */
export function dayBudget(date: ISODate, s: AvailabilitySettings): number {
  if (date < s.startDate || date >= s.examDate) return 0;
  if (s.blockedDates.includes(date)) return 0;
  return Math.max(0, Math.round(s.weekdayMinutes[weekday(date)] ?? 0));
}

/** Minutos líquidos: desconta uma pausa por bloco de sessão máxima, se configurada. */
export function netMinutes(gross: number, s: Pick<Settings, 'breakMinutes' | 'sessionMax'>): number {
  if (!s.breakMinutes || gross <= 0) return gross;
  const blocks = Math.ceil(gross / (s.sessionMax + s.breakMinutes));
  return Math.max(0, gross - Math.max(0, blocks - 1) * s.breakMinutes);
}

export function studyDates(s: AvailabilitySettings): ISODate[] {
  return rangeInclusive(s.startDate, addDays(s.examDate, -1));
}

export function totals(s: AvailabilitySettings) {
  const dates = studyDates(s);
  let gross = 0;
  let net = 0;
  let activeDays = 0;
  for (const d of dates) {
    const b = dayBudget(d, s);
    gross += b;
    net += netMinutes(b, s);
    if (b > 0) activeDays++;
  }
  return { days: dates.length, activeDays, grossMinutes: gross, netMinutes: net };
}

/** Bloqueios sugeridos (não aplicados automaticamente). */
export function holidayPresets(examYear: number) {
  const y0 = examYear - 1;
  return [
    { label: 'Véspera e Natal', dates: [`${y0}-12-24`, `${y0}-12-25`] },
    { label: 'Réveillon e Ano Novo', dates: [`${y0}-12-31`, `${examYear}-01-01`] },
    { label: 'Carnaval (se cair antes da prova)', dates: [] as string[] },
  ];
}
