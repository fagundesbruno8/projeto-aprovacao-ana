import { describe, expect, it } from 'vitest';
import { totals, dayBudget } from '../domain/availability';
import { addDays, diffDays, todayInTZ, weekday } from '../domain/dates';
import { buildPlan, normalizeDistribution, phaseOf, selectForReplan, splitSessions } from '../domain/planner';
import { nextReview } from '../domain/spaced';
import * as T from '../domain/timer';
import { priority } from '../domain/priority';
import { settings, subjects, topics } from './fixtures';
import type { StudyTask } from '../domain/types';

let seq = 0;
const plan = (s = settings(), extra: Partial<Parameters<typeof buildPlan>[0]> = {}) =>
  buildPlan({ settings: s, subjects, topics: topics(), priorities: new Map(), fromDate: s.startDate, usedMinutes: {}, covered: new Set(), diagnosticsDone: new Set(), organizationDone: false, planId: 'p', now: 'n', newId: () => `t${seq++}`, ...extra });

describe('datas e fuso', () => {
  it('usa o calendário de America/Sao_Paulo, não o UTC', () => {
    expect(todayInTZ(new Date('2026-12-04T02:30:00Z'))).toBe('2026-12-03');
    expect(todayInTZ(new Date('2026-12-04T03:30:00Z'))).toBe('2026-12-04');
  });
  it('contagem regressiva em dias de calendário', () => {
    expect(diffDays('2026-12-04', '2027-02-14')).toBe(72);
    expect(addDays('2026-12-31', 1)).toBe('2027-01-01');
    expect(weekday('2026-12-04')).toBe(5); // sexta
  });
});

describe('disponibilidade 120/180', () => {
  it('04/12/2026 a 13/02/2027: 72 dias e 165 h brutas', () => {
    const t = totals(settings());
    expect(t.days).toBe(72);
    expect(t.grossMinutes).toBe(165 * 60);
  });
  it('dia da prova e dias bloqueados têm orçamento zero', () => {
    const s = settings({ blockedDates: ['2026-12-25'] });
    expect(dayBudget('2027-02-14', s)).toBe(0);
    expect(dayBudget('2026-12-25', s)).toBe(0);
    expect(dayBudget('2026-12-26', s)).toBe(180);
    expect(totals(s).grossMinutes).toBe(165 * 60 - 120);
  });
});

describe('arredondamento e distribuição', () => {
  it('sessões entre 25 e 50 min sem exceder o total', () => {
    for (let m = 0; m <= 300; m++) {
      const parts = splitSessions(m, 25, 50);
      expect(parts.reduce((a, b) => a + b, 0)).toBeLessThanOrEqual(m);
      parts.forEach((p) => expect(p).toBeLessThanOrEqual(50));
      if (m >= 25) parts.forEach((p) => expect(p).toBeGreaterThanOrEqual(25));
    }
    expect(splitSessions(95, 25, 50)).toEqual([50, 45]);
  });
  it('normaliza a distribuição 60/15/10/7,5/7,5', () => {
    const d = normalizeDistribution({ ce: 60, lea: 15, lp: 10, rlm: 7.5, nap: 7.5 }, ['lp', 'rlm', 'nap', 'lea', 'ce']);
    expect(Object.values(d).reduce((a, b) => a + b, 0)).toBeCloseTo(1);
    expect(d.ce).toBeCloseTo(0.6);
  });
});

describe('planejador', () => {
  const out = plan();
  it('nunca excede o orçamento diário e não agenda no dia da prova', () => {
    for (const d of out.days) expect(d.planned).toBeLessThanOrEqual(d.budget);
    expect(out.tasks.some((t) => t.date >= '2027-02-14')).toBe(false);
  });
  it('etapas conforme o calendário do plano', () => {
    const s = settings();
    expect(phaseOf('2026-12-06', s)).toBe(1);
    expect(phaseOf('2026-12-07', s)).toBe(2);
    expect(phaseOf('2027-01-17', s)).toBe(2);
    expect(phaseOf('2027-01-18', s)).toBe(3);
    expect(phaseOf('2027-02-01', s)).toBe(4);
  });
  it('dia 1 já tem estudo de conteúdo (sem questões validadas não há diagnóstico)', () => {
    const d1 = out.tasks.filter((t) => t.date === '2026-12-04');
    expect(d1.some((t) => t.type === 'estudo')).toBe(true);
    expect(out.tasks.some((t) => t.type === 'diagnostico' || t.type === 'organizacao')).toBe(false);
  });
  it('com questões validadas, faz diagnóstico de cada disciplina na etapa 1', () => {
    const o = plan(settings(), { validatedBySubject: { lp: 6, rlm: 6, nap: 6, lea: 6, ce: 36 } });
    const diag = o.tasks.filter((t) => t.type === 'diagnostico');
    expect(new Set(diag.map((t) => t.subjectId)).size).toBe(5);
    diag.forEach((t) => expect(t.phase).toBe(1));
  });
  it('todas as disciplinas aparecem em cada semana completa da etapa 2', () => {
    for (let w = '2026-12-07'; w <= '2027-01-11'; w = addDays(w, 7)) {
      const end = addDays(w, 6);
      const subj = new Set(out.tasks.filter((t) => t.date >= w && t.date <= end && t.subjectId && (t.type === 'estudo' || t.type === 'questoes')).map((t) => t.subjectId));
      expect(subj.size, `semana ${w}`).toBe(5);
    }
  });
  it('simulados semanais na etapa 3 e véspera com carga reduzida', () => {
    expect(out.tasks.filter((t) => t.type === 'simulado' && t.phase === 3).length).toBeGreaterThanOrEqual(2);
    const eve = out.tasks.filter((t) => t.date === '2027-02-13');
    expect(eve.reduce((a, t) => a + t.plannedMinutes, 0)).toBeLessThanOrEqual(90);
    expect(eve.every((t) => t.type === 'revisao')).toBe(true);
  });
  it('dias bloqueados ficam sem tarefas', () => {
    const o = plan(settings({ blockedDates: ['2026-12-24', '2026-12-25', '2026-12-31', '2027-01-01'] }));
    expect(o.tasks.filter((t) => ['2026-12-24', '2026-12-25', '2026-12-31', '2027-01-01'].includes(t.date))).toHaveLength(0);
  });
  it('evidencia tópicos que não cabem quando o tempo é curto', () => {
    const o = plan(settings({ weekdayMinutes: [30, 30, 30, 30, 30, 30, 30] }));
    expect(o.uncovered.length).toBeGreaterThan(0);
  });
  it('tópico grande vira sessões em partes, em ordem', () => {
    const o = plan(settings(), { topicParts: { 'ce-01': 3 } });
    const parts = o.tasks.filter((t) => t.topicId === 'ce-01' && t.type === 'estudo');
    expect(parts.map((t) => t.part)).toEqual([1, 2, 3]);
    expect(parts[0].title).toContain('parte 1/3');
    expect(parts[0].date <= parts[2].date).toBe(true);
  });
  it('cada sessão tem objetivo e critério de conclusão', () => {
    out.tasks.forEach((t) => {
      expect(t.objective.length).toBeGreaterThan(10);
      expect(t.criterion.length).toBeGreaterThan(10);
    });
  });
});

describe('replanejamento', () => {
  const mk = (p: Partial<StudyTask>): StudyTask => ({ id: 'x', topicId: null, subjectId: null, date: '2026-12-10', type: 'estudo', title: '', objective: '', criterion: '', plannedMinutes: 50, actualMinutes: 0, status: 'planned', phase: 2, planId: 'p', createdAt: '', updatedAt: '', ...p });
  it('preserva feitas, marca atrasadas e substitui só futuras automáticas', () => {
    const tasks = [
      mk({ id: 'feita', date: '2026-12-08', status: 'done', actualMinutes: 40 }),
      mk({ id: 'atrasada', date: '2026-12-09' }),
      mk({ id: 'hoje-feita', date: '2026-12-10', status: 'done', actualMinutes: 50 }),
      mk({ id: 'futura', date: '2026-12-11' }),
      mk({ id: 'manual', date: '2026-12-12', manual: true }),
    ];
    const r = selectForReplan(tasks, '2026-12-10');
    expect(r.toMiss).toEqual(['atrasada']);
    expect(r.toDelete).toEqual(['futura']);
    expect(r.usedMinutes).toEqual({ '2026-12-10': 50, '2026-12-12': 50 });
    const o = plan(settings(), { fromDate: '2026-12-10', usedMinutes: r.usedMinutes });
    const day10 = o.days.find((d) => d.date === '2026-12-10')!;
    expect(day10.planned).toBeLessThanOrEqual(day10.budget);
    expect(o.tasks.some((t) => t.date < '2026-12-10')).toBe(false);
  });
});

describe('revisão espaçada', () => {
  it('1, 3, 7, 14, 30 dias e erro reinicia', () => {
    const exam = '2027-02-14';
    expect(nextReview(null, true, '2026-12-10', exam).dueDate).toBe('2026-12-11');
    expect(nextReview(0, true, '2026-12-10', exam).dueDate).toBe('2026-12-13');
    expect(nextReview(1, true, '2026-12-10', exam).dueDate).toBe('2026-12-17');
    expect(nextReview(3, true, '2026-12-10', exam).dueDate).toBe('2027-01-09');
    expect(nextReview(3, false, '2026-12-10', exam)).toMatchObject({ step: 0, dueDate: '2026-12-11' });
  });
  it('ajusta à véspera da prova e não agenda depois', () => {
    expect(nextReview(3, true, '2027-02-01', '2027-02-14').dueDate).toBe('2027-02-13');
    expect(nextReview(0, true, '2027-02-13', '2027-02-14').dueDate).toBeNull();
  });
});

describe('cronômetro', () => {
  it('continua contando após recarregar (estado serializado)', () => {
    const t0 = new Date('2026-12-10T10:00:00Z');
    let t = T.start(T.newTimer(), t0);
    t = T.pause(t, new Date('2026-12-10T10:10:00Z'));
    t = T.start(t, new Date('2026-12-10T10:20:00Z'));
    const reloaded = JSON.parse(JSON.stringify(t));
    expect(T.elapsed(reloaded, new Date('2026-12-10T10:25:00Z'))).toBe(900);
    expect(T.fmtClock(900)).toBe('15:00');
  });
});

describe('prioridade', () => {
  it('sem dados usa valor neutro e explica o motivo', () => {
    const p = priority('ce-16', 1, { accuracy: null, answered: 0, overdueReviews: 0, status: 'a_estudar' });
    expect(p.components.gap).toBe(0.5);
    expect(p.score).toBeCloseTo(0.4 + 0.175 + 0 + 0.1);
    expect(p.reason).toContain('neutro');
  });
  it('amostra pequena não vira lacuna medida', () => {
    const p = priority('x', 0.5, { accuracy: 1, answered: 2, overdueReviews: 3, status: 'estudado' });
    expect(p.components.gap).toBe(0.5);
    expect(p.components.review).toBe(1);
  });
});
