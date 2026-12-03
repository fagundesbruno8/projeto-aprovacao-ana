import { describe, expect, it } from 'vitest';
import { buildMock } from '../domain/mockBuilder';
import { evaluateMastery } from '../domain/mastery';
import { scoreMock, type OfficialRules } from '../domain/scoring';
import { accuracySplit } from '../domain/stats';
import edital from '../../data/edital.json';
import { question } from './fixtures';
import type { Attempt, Question } from '../domain/types';

const rules: OfficialRules = { validated: true, blocks: edital.official.matrix.blocks as OfficialRules['blocks'], minimums: edital.official.minimums as OfficialRules['minimums'] };

function officialPool(): Question[] {
  const qs: Question[] = [];
  for (const b of rules.blocks) for (let i = 0; i < b.questions + 4; i++) qs.push(question({ subjectId: b.subjectId, topicIds: [`${b.subjectId}-01`] }));
  return qs;
}

describe('matriz e pesos oficiais', () => {
  it('60 questões: 6/6/6/6/36 e mínimos de 50% em CG e CE', () => {
    expect(rules.blocks.reduce((a, b) => a + b.questions, 0)).toBe(60);
    expect(Object.fromEntries(rules.blocks.map((b) => [b.subjectId, b.questions]))).toEqual({ lp: 6, rlm: 6, nap: 6, lea: 6, ce: 36 });
    expect(rules.minimums.map((m) => m.minRatio)).toEqual([0.5, 0.5]);
  });
});

describe('correção de simulado', () => {
  const pool = officialPool();
  const plan = buildMock(pool, rules.blocks, { scale: 1, recentIds: new Set(), allowUnvalidated: false, editalValidated: true, seed: 7 });
  const qById = new Map(pool.map((q) => [q.id, q]));
  it('monta simulado oficial quando há estoque validado', () => {
    expect(plan.kind).toBe('oficial');
    expect(plan.questionIds).toHaveLength(60);
  });
  it('gabarito, anuladas como corretas e mínimos eliminatórios', () => {
    const answers: Record<string, number | null> = {};
    const ids = plan.questionIds;
    // CG: acerta 8 de 18 (abaixo de 9); CE: acerta todas
    let cg = 0;
    for (const id of ids) {
      const q = qById.get(id)!;
      if (['lp', 'rlm', 'nap'].includes(q.subjectId)) answers[id] = cg++ < 8 ? 0 : 1;
      else answers[id] = 0;
    }
    let r = scoreMock({ questionIds: ids, answers, kind: 'oficial' }, qById, rules);
    expect(r.officialCriteriaApplied).toBe(true);
    expect(r.minimums!.find((m) => m.module === 'CG')).toMatchObject({ required: 9, got: 8, passed: false });
    expect(r.minimums!.find((m) => m.module === 'CE')).toMatchObject({ required: 21, got: 42, passed: true });
    // anular uma questão de CG errada → conta como correta para todos (item 17.7)
    const wrongCG = ids.find((id) => ['lp', 'rlm', 'nap'].includes(qById.get(id)!.subjectId) && answers[id] === 1)!;
    const q2 = new Map(qById);
    q2.set(wrongCG, { ...qById.get(wrongCG)!, annulled: true });
    r = scoreMock({ questionIds: ids, answers, kind: 'oficial' }, q2, rules);
    expect(r.minimums!.find((m) => m.module === 'CG')!.passed).toBe(true);
    expect(r.points).toBe(51);
  });
  it('parcial não aplica critérios oficiais', () => {
    const p = buildMock(pool, rules.blocks, { scale: 0.5, recentIds: new Set(), allowUnvalidated: false, editalValidated: true, seed: 1 });
    expect(p.kind).toBe('parcial');
    const r = scoreMock({ questionIds: p.questionIds, answers: {}, kind: p.kind }, qById, rules);
    expect(r.minimums).toBeNull();
    expect(r.blocks.every((b) => b.blank === b.total)).toBe(true);
  });
  it('questões não validadas tornam o simulado parcial', () => {
    const pend = pool.map((q) => ({ ...q, validation: 'pending' as const }));
    const p = buildMock(pend, rules.blocks, { scale: 1, recentIds: new Set(), allowUnvalidated: true, editalValidated: true, seed: 1 });
    expect(p.kind).toBe('parcial');
    expect(p.usedUnvalidated).toBe(true);
    expect(buildMock(pend, rules.blocks, { scale: 1, recentIds: new Set(), allowUnvalidated: false, editalValidated: true }).questionIds).toHaveLength(0);
  });
  it('evita repetir questões recentes quando há estoque', () => {
    const recent = new Set(plan.questionIds);
    const p = buildMock(pool, [{ subjectId: 'lp', questions: 4, module: 'CG' }], { scale: 1, recentIds: recent, allowUnvalidated: false, editalValidated: true, seed: 3 });
    expect(p.questionIds.filter((id) => recent.has(id)).length).toBe(0);
  });
});

describe('métricas e domínio', () => {
  it('separa questões validadas, não validadas e anuladas', () => {
    const a = question({ validation: 'validated' });
    const b = question({ validation: 'pending' });
    const c = question({ validation: 'validated', annulled: true });
    const qById = new Map([a, b, c].map((q) => [q.id, q]));
    const at = (q: Question, correct: boolean, selected: number | null = 0): Attempt => ({ id: Math.random() + '', questionId: q.id, selected, correct, confidence: null, seconds: 1, mode: 'treino', at: '2026-12-10T00:00:00Z' });
    const r = accuracySplit([at(a, true), at(a, false, 1), at(a, false, null), at(b, true), at(c, false)], qById);
    expect(r.valid).toMatchObject({ correct: 1, answered: 2, unanswered: 1, ratio: 0.5 });
    expect(r.unvalidated).toMatchObject({ correct: 1, answered: 1 });
  });
  it('domínio exige 10 questões distintas, 80%, revisão recente e 2 dias', () => {
    const qs = Array.from({ length: 10 }, () => question({ topicIds: ['ce-16'] }));
    const qById = new Map(qs.map((q) => [q.id, q]));
    const atts: Attempt[] = qs.map((q, i) => ({ id: `a${i}`, questionId: q.id, selected: 0, correct: i < 8, confidence: null, seconds: 5, mode: 'treino', at: '2026-12-20T10:00:00Z' }));
    const cfg = { minQuestions: 10, minAccuracy: 0.8, recentReviewDays: 14 };
    const base = evaluateMastery('ce-16', '2026-12-21', cfg, atts, qById, [], []);
    expect(base.mastered).toBe(false);
    expect(base.accuracy).toBe(0.8);
    const reviews = [{ id: 'r', topicId: 'ce-16', questionId: null, dueDate: '2026-12-20', interval: 1, step: 0, reason: 'estudo' as const, status: 'done' as const, createdAt: '', doneAt: '2026-12-20T12:00:00Z' }];
    const tasks = ['2026-12-15', '2026-12-18'].map((d, i) => ({ id: `t${i}`, topicId: 'ce-16', subjectId: 'ce', date: d, type: 'estudo' as const, title: '', objective: '', criterion: '', plannedMinutes: 50, actualMinutes: 50, status: 'done' as const, phase: 2 as const, planId: '', createdAt: '', updatedAt: '' }));
    expect(evaluateMastery('ce-16', '2026-12-21', cfg, atts, qById, reviews, tasks).mastered).toBe(true);
    expect(evaluateMastery('ce-16', '2026-12-21', cfg, atts.slice(0, 5), qById, reviews, tasks).insufficientSample).toBe(true);
  });
});
