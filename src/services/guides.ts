import guidesData from '../../data/guides.json';

export interface GuideVideo { id: string; title: string; channel: string; minutes: number }
export interface GuideReading { title: string; url: string; locator: string }
export interface Guide { readings: GuideReading[]; videos: GuideVideo[]; tip: string }

const G = (guidesData as { guides: Record<string, Guide> }).guides;
const EMPTY: Guide = { readings: [], videos: [], tip: '' };

export function guideFor(topicId: string | null | undefined): Guide {
  return (topicId && G[topicId]) || EMPTY;
}

/** Partes de estudo do tópico (1 a 3), pela carga estimada de vídeo (a 1,25×), leitura e prática. */
export function topicParts(topicId: string): number {
  const g = guideFor(topicId);
  const load = g.videos.reduce((a, v) => a + v.minutes / 1.25, 0) + g.readings.length * 20 + 25;
  return Math.max(1, Math.min(3, Math.round(load / 60)));
}

/** Fatia do roteiro que cabe na parte `part` (1-based) de `parts`. */
export function guideSlice(topicId: string | null | undefined, part = 1, parts = 1): Guide {
  const g = guideFor(topicId);
  if (parts <= 1) return g;
  // fatias contíguas: a parte 1 começa pelo início da matéria
  const pick = <T,>(xs: T[]) => { const size = Math.ceil(xs.length / parts); return xs.slice((part - 1) * size, part * size); };
  return { ...g, videos: pick(g.videos), readings: pick(g.readings) };
}

/** Tópicos de Noções de Adm. Pública que repetem conteúdo dos Específicos: estudar um cobre o outro. */
export const EQUIVALENT_TOPICS: [string, string][] = [
  ['nap-02', 'ce-02'], ['nap-03', 'ce-03'], ['nap-04', 'ce-05'], ['nap-05', 'ce-16'], ['nap-06', 'ce-19'],
  ['nap-07', 'ce-13'], ['nap-08', 'ce-31'], ['nap-09', 'ce-12'], ['nap-11', 'ce-14'],
];

export function equivalentsMap(): Record<string, string[]> {
  const m: Record<string, string[]> = {};
  for (const [a, b] of EQUIVALENT_TOPICS) {
    (m[a] ??= []).push(b);
    (m[b] ??= []).push(a);
  }
  return m;
}
