// Detecção de questões duplicadas por enunciado normalizado.

export function normalizeText(s: string): string {
  return s
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

/** Hash FNV-1a 32 bits (hex) — suficiente para deduplicar localmente. */
export function fnv1a(s: string): string {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, '0');
}

export function questionHash(stem: string, options: string[]): string {
  return fnv1a(normalizeText(stem) + '|' + options.map(normalizeText).sort().join('|'));
}
