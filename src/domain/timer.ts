// Cronômetro baseado em timestamps: sobrevive a recarregar a página.

export interface TimerState {
  activeSeconds: number;
  running: boolean;
  lastResumedAt: string | null;
}

export const newTimer = (): TimerState => ({ activeSeconds: 0, running: false, lastResumedAt: null });

export function elapsed(t: TimerState, now: Date = new Date()): number {
  if (!t.running || !t.lastResumedAt) return t.activeSeconds;
  const extra = Math.max(0, (now.getTime() - new Date(t.lastResumedAt).getTime()) / 1000);
  return Math.floor(t.activeSeconds + extra);
}

export function start(t: TimerState, now: Date = new Date()): TimerState {
  if (t.running) return t;
  return { ...t, running: true, lastResumedAt: now.toISOString() };
}

export function pause(t: TimerState, now: Date = new Date()): TimerState {
  if (!t.running) return t;
  return { activeSeconds: elapsed(t, now), running: false, lastResumedAt: null };
}

export function fmtClock(sec: number): string {
  const s = Math.max(0, Math.floor(sec));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const r = s % 60;
  const mm = String(m).padStart(2, '0');
  const ss = String(r).padStart(2, '0');
  return h ? `${h}:${mm}:${ss}` : `${mm}:${ss}`;
}
