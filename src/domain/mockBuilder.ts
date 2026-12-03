// Seleção de questões para simulados.
import type { MatrixBlock, Question } from './types';

export interface MockPlan {
  questionIds: string[];
  kind: 'oficial' | 'parcial';
  shortages: { subjectId: string; wanted: number; got: number }[];
  usedUnvalidated: boolean;
}

/** Embaralhamento determinístico quando `seed` é informado (testes). */
export function shuffle<T>(arr: T[], seed?: number): T[] {
  const a = [...arr];
  let x = seed ?? Math.floor(Math.random() * 2 ** 31);
  const rnd = () => ((x = (x * 1103515245 + 12345) % 2 ** 31) / 2 ** 31);
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/**
 * Monta o simulado por blocos. Evita questões recentes quando há estoque e só usa
 * questões não validadas se `allowUnvalidated` (o simulado vira 'parcial').
 */
export function buildMock(
  pool: Question[],
  blocks: MatrixBlock[],
  opts: { scale: number; recentIds: Set<string>; allowUnvalidated: boolean; editalValidated: boolean; seed?: number },
): MockPlan {
  const ids: string[] = [];
  const shortages: MockPlan['shortages'] = [];
  let usedUnvalidated = false;
  for (const b of blocks) {
    const wanted = Math.max(1, Math.round(b.questions * opts.scale));
    const usable = pool.filter((q) => q.subjectId === b.subjectId && !q.annulled && q.validation !== 'rejected' && (opts.allowUnvalidated || q.validation === 'validated'));
    const fresh = shuffle(usable.filter((q) => !opts.recentIds.has(q.id)), opts.seed);
    const recent = shuffle(usable.filter((q) => opts.recentIds.has(q.id)), opts.seed);
    const picked = [...fresh, ...recent].slice(0, wanted);
    if (picked.some((q) => q.validation !== 'validated')) usedUnvalidated = true;
    if (picked.length < wanted) shortages.push({ subjectId: b.subjectId, wanted, got: picked.length });
    ids.push(...picked.map((q) => q.id));
  }
  const full = opts.scale === 1 && shortages.length === 0 && !usedUnvalidated && opts.editalValidated;
  return { questionIds: ids, kind: full ? 'oficial' : 'parcial', shortages, usedUnvalidated };
}
