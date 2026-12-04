import 'fake-indexeddb/auto';
import { describe, expect, it } from 'vitest';
import edital from '../../data/edital.json';
import guides from '../../data/guides.json';
import { readSSE, tutorSystemPrompt } from '../services/ai';
import { guideItems } from '../pages/Study';
import type { StudyTask } from '../domain/types';

const G = (guides as { guides: Record<string, { readings: { url: string; locator: string }[]; videos: { id: string; minutes: number }[]; tip: string }> }).guides;

describe('roteiros por tópico', () => {
  it('todo tópico do edital tem roteiro com dica', () => {
    for (const t of edital.topics.filter((x) => !x.parentId)) {
      expect(G[t.id], t.id).toBeTruthy();
      expect(G[t.id].tip.length).toBeGreaterThan(10);
    }
  });
  it('leituras apontam só para fontes oficiais e vídeos têm ID válido', () => {
    for (const [id, g] of Object.entries(G)) {
      for (const r of g.readings) expect(r.url, id).toMatch(/^https:\/\/(www\.planalto\.gov\.br|leis\.alesc\.sc\.gov\.br|anexos-r2\.selecao\.net\.br)\//);
      for (const v of g.videos) {
        expect(v.id, id).toMatch(/^[A-Za-z0-9_-]{11}$/);
        expect(v.minutes).toBeGreaterThan(0);
      }
    }
  });
  it('tópicos de lei têm leitura oficial; a maioria tem vídeo', () => {
    for (const id of ['ce-12', 'ce-13', 'ce-14', 'ce-16', 'ce-23', 'lea-01', 'lea-02', 'lea-03', 'lea-04', 'lea-05']) expect(G[id].readings.length, id).toBeGreaterThan(0);
    const withVideo = Object.values(G).filter((g) => g.videos.length > 0).length;
    expect(withVideo).toBeGreaterThanOrEqual(60);
  });
  it('sessão de estudo vira passos: vídeos, leituras, prática e resumo', () => {
    const task = { id: 't', topicId: 'ce-16', type: 'estudo' } as StudyTask;
    const kinds = guideItems(task).map((i) => i.kind);
    expect(kinds).toContain('leitura');
    expect(kinds).toContain('pratica');
    expect(kinds[kinds.length - 1]).toBe('resumo');
    expect(guideItems({ ...task, type: 'revisao' })).toHaveLength(0);
  });
});

describe('partes e cobertura com os roteiros reais', () => {
  it('divide a carga e ainda cobre o edital até a etapa 3', async () => {
    const { topicParts, guideSlice } = await import('../services/guides');
    const { buildPlan } = await import('../domain/planner');
    const { settings, subjects, topics } = await import('./fixtures');
    expect(topicParts('ce-01')).toBe(3);
    const all = [0, 1, 2].flatMap((k) => guideSlice('ce-01', k + 1, 3).videos.map((v) => v.id));
    expect(new Set(all).size).toBe(G['ce-01'].videos.length);
    const ts = topics();
    let n = 0;
    const o = buildPlan({ settings: settings(), subjects, topics: ts, priorities: new Map(), fromDate: '2026-12-04', usedMinutes: {}, covered: new Set(), diagnosticsDone: new Set(), organizationDone: false, planId: 'p', now: 'n', newId: () => `t${n++}`,
      equivalents: (await import('../services/guides')).equivalentsMap(),
      topicParts: Object.fromEntries(ts.filter((t) => !t.parentId).map((t) => [t.id, topicParts(t.id)])) });
    console.log('tópicos sem espaço na cobertura:', o.uncovered.map((t) => t.id).join(', ') || 'nenhum');
    expect(o.uncovered.length).toBe(0);
  });
});

describe('IA integrada', () => {
  it('lê eventos SSE mesmo quebrados entre pedaços', async () => {
    const enc = new TextEncoder();
    const chunks = ['data: {"a":1}\n\nda', 'ta: {"a":2}\n', '\ndata: [DONE]\n'];
    const body = new ReadableStream<Uint8Array>({ start(c) { chunks.forEach((x) => c.enqueue(enc.encode(x))); c.close(); } });
    const got: string[] = [];
    for await (const d of readSSE(body)) got.push(d);
    expect(got).toEqual(['{"a":1}', '{"a":2}', '[DONE]']);
  });
  it('prompt do tutor leva só o tópico e o material, sem dados pessoais', () => {
    const p = tutorSystemPrompt({ subject: 'CE', topicTitle: 'LAI', officialText: 'texto oficial', locator: 'Anexo V, p. 61' });
    expect(p).toContain('LAI');
    expect(p).toContain('texto oficial');
    expect(p).not.toMatch(/Gisele|Prisional|CPF/);
  });
});

describe('conteúdo pronto por tópico', () => {
  it('todo tópico tem teoria e pelo menos 4 questões com 5 alternativas e 4 distratores explicados', async () => {
    const seed = (await import('../../data/seed-content.json')).default as { materials: { topicId: string; kind: string; body: string }[]; questions: { topicIds: string[]; options: string[]; distractors: string[]; correctOption: number }[] };
    for (const t of edital.topics.filter((x) => !x.parentId)) {
      const teoria = seed.materials.filter((m) => m.topicId === t.id && m.kind === 'teoria');
      expect(teoria.length, t.id).toBeGreaterThan(0);
      expect(teoria[0].body.length, t.id).toBeGreaterThan(400);
      const qs = seed.questions.filter((q) => q.topicIds.includes(t.id));
      expect(qs.length, t.id).toBeGreaterThanOrEqual(4);
    }
    for (const q of seed.questions) {
      expect(q.options).toHaveLength(5);
      expect(q.distractors).toHaveLength(4);
      expect(q.correctOption).toBeGreaterThanOrEqual(0);
      expect(q.correctOption).toBeLessThanOrEqual(4);
    }
    const dist = [0, 1, 2, 3, 4].map((i) => seed.questions.filter((q) => q.correctOption === i).length / seed.questions.length);
    dist.forEach((d) => expect(d).toBeGreaterThan(0.12));
  });
  it('roteiro de estudo começa pela teoria', () => {
    const items = guideItems({ id: 't', topicId: 'ce-16', type: 'estudo' } as StudyTask);
    expect(items[0].kind).toBe('teoria');
  });
});
