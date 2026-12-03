// Modelo de dados do Projeto Aprovação — Ana. IDs estáveis (string) e timestamps ISO.

export type ISODate = string; // AAAA-MM-DD (data de calendário local, America/Sao_Paulo)
export type ISODateTime = string; // ISO 8601 completo

export type Validation = 'validated' | 'pending' | 'conflict';

export interface Source {
  id: string;
  url: string;
  title: string;
  version: string;
  publishedAt: ISODate;
  checkedAt: ISODate;
  hash: string;
  status: Validation;
  file?: string;
  pages?: number;
}

export type Module = 'CG' | 'CE';

export interface Subject {
  id: string;
  name: string;
  module: Module;
  officialQuestions: number;
  officialWeight: number;
}

export type KanbanStatus = 'a_estudar' | 'em_estudo' | 'estudado' | 'em_revisao' | 'dominado';

export interface Topic {
  id: string;
  subjectId: string;
  parentId: string | null;
  order: number;
  title: string;
  officialText: string;
  sourceId: string;
  page: string | number;
  locator: string;
  /** situação editorial do item no edital */
  validation: Validation;
  /** coluna do Kanban de estudo */
  status: KanbanStatus;
  updatedAt: ISODateTime;
}

export type TaskType =
  | 'organizacao'
  | 'diagnostico'
  | 'estudo'
  | 'questoes'
  | 'revisao'
  | 'erros'
  | 'simulado'
  | 'manual';

export type TaskStatus = 'planned' | 'in_progress' | 'done' | 'skipped' | 'missed';

export interface StudyTask {
  id: string;
  topicId: string | null;
  subjectId: string | null;
  date: ISODate;
  type: TaskType;
  title: string;
  objective: string;
  criterion: string;
  plannedMinutes: number;
  actualMinutes: number;
  status: TaskStatus;
  phase: 1 | 2 | 3 | 4;
  reason?: string;
  /** itens do roteiro já feitos (vídeo, leitura, prática...) */
  checklist?: Record<string, boolean>;
  /** tópicos grandes são estudados em partes (1..parts) */
  part?: number;
  parts?: number;
  planId: string;
  manual?: boolean;
  createdAt: ISODateTime;
  updatedAt: ISODateTime;
}

export interface Session {
  id: string;
  taskId: string;
  start: ISODateTime;
  end: ISODateTime | null;
  activeSeconds: number;
  running: boolean;
  lastResumedAt: ISODateTime | null;
}

export type MaterialKind = 'teoria' | 'resumo' | 'exemplo' | 'mapa' | 'link' | 'nota';
export type ContentValidation = 'rascunho' | 'revisado' | 'validado';
export interface SourceRef {
  url: string;
  locator: string;
}

export interface Material {
  id: string;
  topicId: string;
  kind: MaterialKind;
  title: string;
  body: string;
  sourceRefs: SourceRef[];
  validation: ContentValidation;
  origin: 'ai_original' | 'usuario' | 'oficial';
  createdAt: ISODateTime;
  updatedAt: ISODateTime;
}

export type QuestionOrigin = 'real' | 'adaptada' | 'ai_original' | 'usuario';
export type QuestionValidation = 'pending' | 'reviewed' | 'validated' | 'rejected';

export interface Question {
  id: string;
  topicIds: string[];
  subjectId: string;
  stem: string;
  options: string[];
  correctOption: number;
  explanation: string;
  distractors: string[];
  origin: QuestionOrigin;
  sourceRefs: SourceRef[];
  validation: QuestionValidation;
  annulled: boolean;
  difficulty: 1 | 2 | 3 | null;
  year: number | null;
  board: string | null;
  hash: string;
  createdAt: ISODateTime;
}

export type Confidence = 'baixa' | 'media' | 'alta';

export interface Attempt {
  id: string;
  questionId: string;
  selected: number | null;
  correct: boolean;
  confidence: Confidence | null;
  seconds: number;
  mode: 'treino' | 'simulado' | 'diagnostico' | 'revisao';
  mockId?: string;
  at: ISODateTime;
}

export interface Review {
  id: string;
  topicId: string | null;
  questionId: string | null;
  dueDate: ISODate;
  interval: number;
  step: number;
  reason: 'estudo' | 'acerto' | 'erro';
  status: 'pending' | 'done';
  createdAt: ISODateTime;
  doneAt: ISODateTime | null;
}

export type ErrorReason = 'conteudo' | 'interpretacao' | 'distracao' | 'chute' | 'tempo';

export interface ErrorNote {
  id: string;
  questionId: string;
  attemptId: string;
  reason: ErrorReason | null;
  confidence: Confidence | null;
  note: string;
  createdAt: ISODateTime;
}

export interface Flashcard {
  id: string;
  topicId: string;
  front: string;
  back: string;
  sourceRefs: SourceRef[];
  validation: ContentValidation;
  origin: 'ai_original' | 'usuario';
  step: number;
  dueDate: ISODate;
  lapses: number;
  createdAt: ISODateTime;
}

export interface MatrixBlock {
  subjectId: string;
  questions: number;
  module: Module;
}

export interface MockResultBlock {
  subjectId: string;
  total: number;
  answered: number;
  correct: number;
  annulled: number;
  blank: number;
}

export interface MockResult {
  blocks: MockResultBlock[];
  total: number;
  correct: number;
  answered: number;
  points: number;
  minimums: { module: Module; label: string; required: number; got: number; total: number; passed: boolean }[] | null;
  officialCriteriaApplied: boolean;
  unvalidatedCount: number;
}

export interface Mock {
  id: string;
  title: string;
  mode: 'treino' | 'prova';
  kind: 'oficial' | 'parcial';
  questionIds: string[];
  matrixSnapshot: MatrixBlock[];
  editalVersion: string;
  answers: Record<string, number | null>;
  doubts: string[];
  current: number;
  startedAt: ISODateTime;
  durationMinutes: number;
  deadline: ISODateTime | null;
  submittedAt: ISODateTime | null;
  result: MockResult | null;
}

export interface Settings {
  id: 'main';
  onboarded: boolean;
  examDate: ISODate;
  startDate: ISODate;
  /** índice 0 = domingo ... 6 = sábado */
  weekdayMinutes: number[];
  blockedDates: ISODate[];
  goalPct: number;
  sessionMin: number;
  sessionMax: number;
  breakMinutes: number;
  distribution: Record<string, number>;
  theme: 'auto' | 'light' | 'dark';
  masteryMinQuestions: number;
  masteryMinAccuracy: number;
  masteryRecentReviewDays: number;
  reviewIntervals: number[];
  selfAssessment: Record<string, number | null>;
  manualPriority: Record<string, number>;
}

export interface AuditLog {
  id: string;
  at: ISODateTime;
  entity: string;
  entityId: string;
  action: string;
  detail: string;
}

export interface ChecklistItem {
  id: string;
  label: string;
  category: 'inscricao' | 'prova' | 'titulos' | 'pos_prova';
  dueDate: ISODate | null;
  ref: string;
  done: boolean;
  note: string;
  order: number;
}

export interface Chat {
  id: string;
  topicId: string | null;
  title: string;
  provider: 'claude' | 'openai';
  model: string;
  messages: { role: 'user' | 'assistant'; content: string; at: ISODateTime }[];
  createdAt: ISODateTime;
  updatedAt: ISODateTime;
}
