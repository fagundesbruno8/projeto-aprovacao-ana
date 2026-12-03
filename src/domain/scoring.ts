import type { MatrixBlock, Mock, MockResult, Module, Question } from './types';

export interface OfficialRules {
  validated: boolean;
  blocks: MatrixBlock[];
  minimums: { module: Module; label: string; subjectIds: string[]; minRatio: number }[];
}

export function isCorrect(q: Question, selected: number | null): boolean {
  return selected !== null && selected === q.correctOption;
}

/** Matriz do simulado confere com a matriz oficial (mesmas disciplinas e quantidades). */
export function matchesOfficialMatrix(qs: Question[], rules: OfficialRules): boolean {
  if (!rules.validated) return false;
  const count = new Map<string, number>();
  for (const q of qs) count.set(q.subjectId, (count.get(q.subjectId) ?? 0) + 1);
  const total = rules.blocks.reduce((s, b) => s + b.questions, 0);
  return qs.length === total && rules.blocks.every((b) => count.get(b.subjectId) === b.questions);
}

/**
 * Corrige o simulado. Anulada = correta para todos (item 17.7 do edital).
 * Critérios eliminatórios só são aplicados quando o simulado é 'oficial' (matriz completa,
 * edital validado e todas as questões validadas).
 */
export function scoreMock(mock: Pick<Mock, 'questionIds' | 'answers' | 'kind'>, qById: Map<string, Question>, rules: OfficialRules): MockResult {
  const per = new Map<string, MockResult['blocks'][number]>();
  let unvalidated = 0;
  for (const id of mock.questionIds) {
    const q = qById.get(id);
    if (!q) continue;
    if (q.validation !== 'validated') unvalidated++;
    const b = per.get(q.subjectId) ?? { subjectId: q.subjectId, total: 0, answered: 0, correct: 0, annulled: 0, blank: 0 };
    b.total++;
    const sel = mock.answers[id] ?? null;
    if (sel === null) b.blank++;
    else b.answered++;
    if (q.annulled) {
      b.annulled++;
      b.correct++;
    } else if (isCorrect(q, sel)) b.correct++;
    per.set(q.subjectId, b);
  }
  const order = rules.blocks.map((b) => b.subjectId);
  const blocks = [...per.values()].sort((a, b) => order.indexOf(a.subjectId) - order.indexOf(b.subjectId));
  const total = blocks.reduce((s, b) => s + b.total, 0);
  const correct = blocks.reduce((s, b) => s + b.correct, 0);
  const answered = blocks.reduce((s, b) => s + b.answered, 0);
  const qs = mock.questionIds.map((id) => qById.get(id)).filter(Boolean) as Question[];
  const apply = mock.kind === 'oficial' && unvalidated === 0 && matchesOfficialMatrix(qs, rules);
  const minimums = apply
    ? rules.minimums.map((m) => {
        const bs = blocks.filter((b) => m.subjectIds.includes(b.subjectId));
        const tot = bs.reduce((s, b) => s + b.total, 0);
        const got = bs.reduce((s, b) => s + b.correct, 0);
        const required = Math.ceil(tot * m.minRatio);
        return { module: m.module, label: m.label, required, got, total: tot, passed: got >= required };
      })
    : null;
  return { blocks, total, correct, answered, points: correct * 1.0, minimums, officialCriteriaApplied: apply, unvalidatedCount: unvalidated };
}
