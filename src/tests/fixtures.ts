import { defaultSettings } from '../storage/seed';
import type { Question, Settings, Subject, Topic } from '../domain/types';
import edital from '../../data/edital.json';

export const settings = (p: Partial<Settings> = {}): Settings => ({ ...defaultSettings(), onboarded: true, ...p });
export const subjects = edital.subjects as Subject[];
export const topics = (): Topic[] =>
  edital.topics.map((t) => ({ ...t, validation: 'validated', status: 'a_estudar', updatedAt: '2026-12-01T00:00:00Z' }) as Topic);

let n = 0;
export function question(p: Partial<Question> = {}): Question {
  n++;
  return {
    id: `q${n}`, topicIds: ['ce-16'], subjectId: 'ce', stem: `Enunciado ${n}`, options: ['a', 'b', 'c', 'd', 'e'], correctOption: 0,
    explanation: 'x', distractors: [], origin: 'usuario', sourceRefs: [], validation: 'validated', annulled: false, difficulty: null,
    year: null, board: null, hash: `h${n}`, createdAt: '2026-12-01T00:00:00Z', ...p,
  };
}
