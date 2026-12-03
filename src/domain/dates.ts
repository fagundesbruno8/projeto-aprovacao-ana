// Datas de calendário (AAAA-MM-DD) sem horário, imunes ao fuso da máquina.
import type { ISODate } from './types';

export const TZ = 'America/Sao_Paulo';

/** Data de calendário em America/Sao_Paulo para o instante informado. */
export function todayInTZ(now: Date = new Date(), tz = TZ): ISODate {
  const parts = new Intl.DateTimeFormat('en-CA', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(now);
  const get = (t: string) => parts.find((p) => p.type === t)!.value;
  return `${get('year')}-${get('month')}-${get('day')}`;
}

function toUTC(d: ISODate): number {
  const [y, m, dd] = d.split('-').map(Number);
  return Date.UTC(y, m - 1, dd);
}

function fromUTC(ms: number): ISODate {
  return new Date(ms).toISOString().slice(0, 10);
}

export function addDays(d: ISODate, n: number): ISODate {
  return fromUTC(toUTC(d) + n * 86400000);
}

/** b − a em dias de calendário */
export function diffDays(a: ISODate, b: ISODate): number {
  return Math.round((toUTC(b) - toUTC(a)) / 86400000);
}

/** 0 = domingo ... 6 = sábado */
export function weekday(d: ISODate): number {
  return new Date(toUTC(d)).getUTCDay();
}

export function rangeInclusive(a: ISODate, b: ISODate): ISODate[] {
  const out: ISODate[] = [];
  for (let d = a; d <= b; d = addDays(d, 1)) out.push(d);
  return out;
}

/** Segunda-feira da semana da data */
export function weekStart(d: ISODate): ISODate {
  const w = weekday(d);
  return addDays(d, w === 0 ? -6 : 1 - w);
}

export function isValidISODate(s: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  return fromUTC(toUTC(s)) === s;
}

const WD = ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'];
export const WEEKDAY_LONG = ['Domingo', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado'];

export function fmtDate(d: ISODate, withWeekday = false): string {
  const [y, m, dd] = d.split('-');
  return `${withWeekday ? WD[weekday(d)] + ', ' : ''}${dd}/${m}/${y}`;
}

export function fmtShort(d: ISODate): string {
  const [, m, dd] = d.split('-');
  return `${dd}/${m}`;
}

export function fmtMinutes(min: number): string {
  const m = Math.round(min);
  if (m < 60) return `${m} min`;
  const h = Math.floor(m / 60);
  const r = m % 60;
  return r ? `${h}h${String(r).padStart(2, '0')}` : `${h}h`;
}
