import Dexie, { type Table } from 'dexie';
import type {
  Attempt, AuditLog, Chat, ChecklistItem, ErrorNote, Flashcard, Material, Mock, Question, Review, Session, Settings, Source,
  StudyTask, Subject, Topic,
} from '../domain/types';

export interface Meta {
  key: string;
  value: unknown;
}

export const SCHEMA_VERSION = 2;

export const TABLES = [
  'sources', 'subjects', 'topics', 'tasks', 'sessions', 'materials', 'questions', 'attempts', 'reviews', 'errors',
  'flashcards', 'mocks', 'settings', 'audit', 'checklist', 'meta', 'chats',
] as const;
export type TableName = (typeof TABLES)[number];

export class AppDB extends Dexie {
  sources!: Table<Source, string>;
  subjects!: Table<Subject, string>;
  topics!: Table<Topic, string>;
  tasks!: Table<StudyTask, string>;
  sessions!: Table<Session, string>;
  materials!: Table<Material, string>;
  questions!: Table<Question, string>;
  attempts!: Table<Attempt, string>;
  reviews!: Table<Review, string>;
  errors!: Table<ErrorNote, string>;
  flashcards!: Table<Flashcard, string>;
  mocks!: Table<Mock, string>;
  settings!: Table<Settings, string>;
  audit!: Table<AuditLog, string>;
  checklist!: Table<ChecklistItem, string>;
  meta!: Table<Meta, string>;
  chats!: Table<Chat, string>;

  constructor(name = 'projeto-aprovacao-ana') {
    super(name);
    this.version(1).stores({
      sources: 'id',
      subjects: 'id',
      topics: 'id, subjectId, parentId, status',
      tasks: 'id, date, topicId, status, type',
      sessions: 'id, taskId',
      materials: 'id, topicId, kind',
      questions: 'id, subjectId, *topicIds, hash, origin, validation',
      attempts: 'id, questionId, at, mockId',
      reviews: 'id, dueDate, status, topicId, questionId',
      errors: 'id, questionId, attemptId',
      flashcards: 'id, topicId, dueDate',
      mocks: 'id, startedAt',
      settings: 'id',
      audit: 'id, at, entity',
      checklist: 'id, category, order',
      meta: 'key',
    });
    this.version(2).stores({ chats: 'id, topicId, updatedAt' });
  }

  table_(name: TableName): Table<{ id?: string; key?: string }, string> {
    return this.table(name);
  }
}

export const db = new AppDB();

export const uid = (): string =>
  typeof crypto !== 'undefined' && 'randomUUID' in crypto
    ? crypto.randomUUID()
    : `id-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 10)}`;

export const nowISO = () => new Date().toISOString();
