import { liveQuery } from 'dexie';
import { useEffect, useState } from 'react';
import { todayInTZ } from './domain/dates';

/** Assina uma consulta Dexie e re-renderiza quando os dados mudam. */
export function useLive<T>(query: () => Promise<T>, deps: unknown[] = []): T | undefined {
  const [v, setV] = useState<T>();
  useEffect(() => {
    const sub = liveQuery(query).subscribe({ next: setV, error: (e) => console.error(e) });
    return () => sub.unsubscribe();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  return v;
}

/** Relógio que atualiza a cada `ms` (cronômetros). */
export function useNow(ms = 1000): Date {
  const [n, setN] = useState(() => new Date());
  useEffect(() => {
    const t = setInterval(() => setN(new Date()), ms);
    return () => clearInterval(t);
  }, [ms]);
  return n;
}

export function useToday(): string {
  const now = useNow(60000);
  return todayInTZ(now);
}

export function useHashRoute(): [string, (r: string) => void] {
  const get = () => window.location.hash.replace(/^#\/?/, '') || 'inicio';
  const [r, setR] = useState(get);
  useEffect(() => {
    const f = () => setR(get());
    window.addEventListener('hashchange', f);
    return () => window.removeEventListener('hashchange', f);
  }, []);
  return [r, (x: string) => (window.location.hash = '/' + x)];
}

export function download(name: string, content: string, type = 'application/json') {
  const blob = new Blob([content], { type });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
