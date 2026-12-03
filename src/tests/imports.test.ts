import { describe, expect, it } from 'vitest';
import { parseAI } from '../schemas/ai';
import { csvToQuestions, parseCSV, toCSV } from '../schemas/csv';
import { questionHash } from '../domain/dedupe';

const topics = new Set(['ce-16']);
const good = { stem: 'Qual o prazo de recurso na Lei 9.784?', options: ['5 dias', '10 dias', '15 dias', '20 dias', '30 dias'], correctOption: 1, explanation: 'Art. 59 da lei.', distractors: ['a errada', 'b errada', 'c errada', 'd errada'], sourceRefs: [{ url: 'https://www.planalto.gov.br/x', locator: 'art. 59' }], origin: 'ai_original', validation: 'pending' };

describe('importação de IA', () => {
  it('aceita JSON conforme contrato', () => {
    const r = parseAI('questions', JSON.stringify({ topicId: 'ce-16', questions: [good] }), topics);
    expect(r.ok).toBe(true);
  });
  it('rejeita alternativas faltando, repetidas, gabarito fora de 0–4 e origem incorreta', () => {
    const bad = [
      { ...good, options: good.options.slice(0, 4) },
      { ...good, options: ['a', 'a', 'b', 'c', 'd'] },
      { ...good, correctOption: 5 },
      { ...good, origin: 'real' },
      { ...good, validation: 'validated' },
      { ...good, sourceRefs: [{ url: 'http://inseguro', locator: 'x' }] },
    ];
    for (const q of bad) expect(parseAI('questions', JSON.stringify({ topicId: 'ce-16', questions: [q] }), topics).ok).toBe(false);
  });
  it('rejeita JSON inválido e tópico desconhecido; tolera cerca com aviso', () => {
    expect(parseAI('questions', '{oops', topics).errors[0]).toMatch(/JSON inválido/);
    expect(parseAI('questions', JSON.stringify({ topicId: 'zz', questions: [good] }), topics).ok).toBe(false);
    const r = parseAI('questions', '```json\n' + JSON.stringify({ topicId: 'ce-16', questions: [good] }) + '\n```', topics);
    expect(r.ok).toBe(true);
    expect(r.warnings.length).toBeGreaterThan(0);
  });
  it('flashcards e teoria têm schemas próprios', () => {
    expect(parseAI('flashcards', JSON.stringify({ topicId: 'ce-16', flashcards: [{ front: 'Prazo?', back: '10 dias', sourceRefs: [] }] }), topics).ok).toBe(true);
    expect(parseAI('theory', JSON.stringify({ topicId: 'ce-16', materials: [{ kind: 'teoria', title: 'T', body: 'x', sourceRefs: [], validation: 'rascunho' }] }), topics).ok).toBe(false);
  });
});

describe('CSV e duplicatas', () => {
  it('lê aspas, ponto e vírgula e valida linhas', () => {
    expect(parseCSV('a;b\n"x;y";"z ""q"""')).toEqual([['a', 'b'], ['x;y', 'z "q"']]);
    const head = 'topicId,enunciado,A,B,C,D,E,gabarito,explicacao,origem,fonteUrl';
    const csv = `${head}\nce-16,Qual o prazo de recurso?,5,10,15,20,30,B,Art. 59,usuario,\nce-16,Questão real sem fonte aqui,1,2,3,4,5,A,x,real,\nxx,Tópico inexistente aqui,1,2,3,4,5,A,x,usuario,`;
    const r = csvToQuestions(csv, topics);
    expect(r.rows).toHaveLength(1);
    expect(r.rows[0].correctOption).toBe(1);
    expect(r.errors).toHaveLength(2);
  });
  it('round-trip de CSV exportado', () => {
    expect(parseCSV(toCSV([['a', 'b;c'], ['1', 'x"y']]))).toEqual([['a', 'b;c'], ['1', 'x"y']]);
  });
  it('duplicata ignora acentos, caixa e ordem das alternativas', () => {
    expect(questionHash('Qual é o prazo?', ['a', 'b', 'c', 'd', 'e'])).toBe(questionHash('qual e o PRAZO', ['e', 'd', 'c', 'b', 'a']));
  });
});
