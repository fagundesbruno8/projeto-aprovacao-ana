// Backup JSON completo com versão de schema, validação e integridade referencial.
import { z } from 'zod';
import { toCSV } from '../schemas/csv';
import { type AppDB, SCHEMA_VERSION, TABLES, type TableName, nowISO } from './db';
import { EDITAL_VERSION } from './seed';

export const APP_ID = 'projeto-aprovacao-ana';

const row = z.object({ id: z.string().min(1) }).passthrough();
const metaRow = z.object({ key: z.string().min(1), value: z.unknown() }).passthrough();

export const BackupSchema = z.object({
  app: z.literal(APP_ID),
  schemaVersion: z.number().int().min(1).max(SCHEMA_VERSION),
  exportedAt: z.string(),
  editalVersion: z.string(),
  tables: z.object(Object.fromEntries(TABLES.map((t) => [t, t === 'chats' ? z.array(row).default([]) : z.array(t === 'meta' ? metaRow : row)])) as unknown as Record<TableName, z.ZodArray<z.ZodTypeAny>>),
});
export type Backup = z.infer<typeof BackupSchema>;

export async function exportBackup(db: AppDB): Promise<Backup> {
  const tables = {} as Record<TableName, unknown[]>;
  for (const t of TABLES) tables[t] = await db.table(t).toArray();
  return { app: APP_ID, schemaVersion: SCHEMA_VERSION, exportedAt: nowISO(), editalVersion: EDITAL_VERSION, tables } as Backup;
}

export interface BackupPreview {
  ok: boolean;
  errors: string[];
  warnings: string[];
  counts: Record<string, number>;
  data?: Backup;
}

/** Valida estrutura e referências antes de qualquer gravação. */
export function previewBackup(raw: string): BackupPreview {
  let obj: unknown;
  try {
    obj = JSON.parse(raw);
  } catch (e) {
    return { ok: false, errors: [`Arquivo não é JSON válido: ${(e as Error).message}`], warnings: [], counts: {} };
  }
  const r = BackupSchema.safeParse(obj);
  if (!r.success)
    return { ok: false, errors: r.error.issues.slice(0, 15).map((i) => `${i.path.join('.')}: ${i.message}`), warnings: [], counts: {} };
  const b = r.data;
  const T = b.tables as unknown as Record<TableName, Record<string, unknown>[]>;
  const ids = (t: TableName) => new Set(T[t].map((x) => x.id as string));
  const errors: string[] = [];
  const warnings: string[] = [];
  const subj = ids('subjects');
  const top = ids('topics');
  const q = ids('questions');
  const tasks = ids('tasks');
  const check = (t: TableName, field: string, target: Set<string>, nullable = false) => {
    for (const x of T[t]) {
      const v = x[field];
      const vals = Array.isArray(v) ? v : [v];
      for (const val of vals) {
        if ((val === null || val === undefined) && nullable) continue;
        if (!target.has(val as string)) {
          errors.push(`${t}.${field} referencia "${String(val)}" inexistente (registro ${String(x.id)})`);
          if (errors.length > 20) return;
        }
      }
    }
  };
  check('topics', 'subjectId', subj);
  check('topics', 'parentId', top, true);
  check('tasks', 'topicId', top, true);
  check('sessions', 'taskId', tasks);
  check('materials', 'topicId', top);
  check('questions', 'topicIds', top);
  check('attempts', 'questionId', q);
  check('reviews', 'topicId', top, true);
  check('reviews', 'questionId', q, true);
  check('errors', 'questionId', q);
  check('flashcards', 'topicId', top);
  for (const t of TABLES) {
    if (t === 'meta') continue;
    const s = ids(t);
    if (s.size !== T[t].length) errors.push(`${t}: IDs duplicados`);
  }
  if (!T.settings.some((s) => s.id === 'main')) errors.push('settings: configuração principal ausente');
  if (b.editalVersion !== EDITAL_VERSION) warnings.push(`Backup feito com edital "${b.editalVersion}"; o app usa "${EDITAL_VERSION}". Os tópicos serão atualizados para a versão atual após restaurar.`);
  const counts = Object.fromEntries(TABLES.map((t) => [t, T[t].length]));
  return { ok: errors.length === 0, errors, warnings, counts, data: b };
}

/** Substitui todo o banco pelo conteúdo do backup (em transação única). */
export async function restoreBackup(db: AppDB, b: Backup) {
  await db.transaction('rw', TABLES.map((t) => db.table(t)), async () => {
    for (const t of TABLES) {
      await db.table(t).clear();
      await db.table(t).bulkPut((b.tables as Record<string, unknown[]>)[t]);
    }
  });
}

export async function wipeAll(db: AppDB) {
  await db.transaction('rw', TABLES.map((t) => db.table(t)), async () => {
    for (const t of TABLES) await db.table(t).clear();
  });
}

export async function performanceCSV(db: AppDB): Promise<string> {
  const [attempts, questions, topics, subjects] = await Promise.all([db.attempts.toArray(), db.questions.toArray(), db.topics.toArray(), db.subjects.toArray()]);
  const qById = new Map(questions.map((q) => [q.id, q]));
  const tById = new Map(topics.map((t) => [t.id, t]));
  const sById = new Map(subjects.map((s) => [s.id, s]));
  const rows: (string | number | null)[][] = [['data_hora', 'modo', 'disciplina', 'topico', 'questao_id', 'origem', 'validacao', 'anulada', 'marcada', 'gabarito', 'correta', 'confianca', 'segundos']];
  for (const a of attempts.sort((x, y) => x.at.localeCompare(y.at))) {
    const q = qById.get(a.questionId);
    rows.push([
      a.at, a.mode, q ? sById.get(q.subjectId)?.name ?? q.subjectId : '', q?.topicIds.map((t) => tById.get(t)?.title ?? t).join(' | ') ?? '',
      a.questionId, q?.origin ?? '', q?.validation ?? '', q?.annulled ? 'sim' : 'não',
      a.selected === null ? '' : 'ABCDE'[a.selected], q ? 'ABCDE'[q.correctOption] : '', a.correct ? 'sim' : 'não', a.confidence ?? '', a.seconds,
    ]);
  }
  return toCSV(rows);
}
