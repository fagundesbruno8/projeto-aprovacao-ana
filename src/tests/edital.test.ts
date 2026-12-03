import { describe, expect, it } from 'vitest';
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import edital from '../../data/edital.json';
import seed from '../../data/seed-content.json';

const root = resolve(__dirname, '../..');
const norm = (s: string) => s.replace(/\s+/g, ' ').trim();

describe('rastreabilidade do edital', () => {
  it('fontes salvas com hash conferido', () => {
    for (const s of edital.sources) {
      // lista de isenções (dados de terceiros) não é distribuída no repositório público
      if ((s as { distributed?: boolean }).distributed === false && !existsSync(resolve(root, s.file))) continue;
      const p = resolve(root, s.file);
      expect(existsSync(p), s.file).toBe(true);
      expect('sha256:' + createHash('sha256').update(readFileSync(p)).digest('hex')).toBe(s.hash);
    }
  });
  it('todo tópico tem fonte, página e texto literal presente no edital', () => {
    const src = norm(readFileSync(resolve(root, 'sources/2026-11-04_edital-001-2026_consolidado-errata.txt'), 'utf8').replace(/^.*(UNIVERSIDADE REGIONAL DE BLUMENAU|Documento assinado|^\s*\d{3}\s*$).*$/gm, ''));
    for (const t of edital.topics) {
      expect(t.sourceId).toBeTruthy();
      expect(String(t.page)).toMatch(/^\d{2}(-\d{2})?$/);
      // primeiras 40 letras do texto oficial devem existir literalmente no PDF extraído
      expect(src.includes(norm(t.officialText).slice(0, 40)), t.id).toBe(true);
    }
  });
  it('conteúdo inicial aponta para tópicos existentes e nasce como rascunho/pendente', () => {
    const ids = new Set(edital.topics.map((t) => t.id));
    for (const m of seed.materials) {
      expect(ids.has(m.topicId), m.id).toBe(true);
      expect(m.validation).toBe('rascunho');
    }
    for (const q of seed.questions) {
      q.topicIds.forEach((t) => expect(ids.has(t), q.id).toBe(true));
      expect(q.origin).toBe('ai_original');
      expect(q.options).toHaveLength(5);
      expect(new Set(q.options).size).toBe(5);
    }
    for (const f of seed.flashcards) expect(ids.has(f.topicId), f.id).toBe(true);
  });
});
