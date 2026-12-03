import edital from '../../data/edital.json';
import seedContent from '../../data/seed-content.json';
import { questionHash } from '../domain/dedupe';
import type { ChecklistItem, Flashcard, Material, Question, Settings, Source, Subject, Topic } from '../domain/types';
import { type AppDB, nowISO } from './db';

export const EDITAL = edital;
export const EDITAL_VERSION: string = edital.editalVersion;
export const SEED_VERSION = `${edital.editalVersion}#content-${seedContent.version}`;

export function defaultSettings(): Settings {
  return {
    id: 'main',
    onboarded: false,
    examDate: edital.official.exam.date,
    startDate: '2026-12-04',
    weekdayMinutes: [180, 120, 120, 120, 120, 120, 180],
    blockedDates: [],
    goalPct: 90,
    sessionMin: 25,
    sessionMax: 50,
    breakMinutes: 0,
    distribution: { ce: 60, lea: 15, lp: 10, rlm: 7.5, nap: 7.5 },
    theme: 'auto',
    masteryMinQuestions: 10,
    masteryMinAccuracy: 0.8,
    masteryRecentReviewDays: 14,
    reviewIntervals: [1, 3, 7, 14, 30],
    selfAssessment: {},
    manualPriority: {},
  };
}

export function defaultChecklist(): ChecklistItem[] {
  const e = 'Edital 001/2026';
  const items: Omit<ChecklistItem, 'done' | 'note' | 'order'>[] = [
    { id: 'insc', label: 'Fazer a inscrição para Analista Administrativo — Florianópolis/São José', category: 'inscricao', dueDate: '2026-12-14', ref: `${e}, Anexo I (inscrições 13/11 a 14/12/2026)` },
    { id: 'pag', label: 'Pagar a taxa de inscrição', category: 'inscricao', dueDate: '2026-12-15', ref: `${e}, Anexo I` },
    { id: 'comp', label: 'Guardar comprovante de inscrição e de pagamento (arquivo fora do app)', category: 'inscricao', dueDate: '2026-12-15', ref: `${e}, item 3` },
    { id: 'defer', label: 'Conferir a inscrição deferida', category: 'inscricao', dueDate: '2027-01-20', ref: `${e}, Anexo I` },
    { id: 'homol', label: 'Conferir homologação das inscrições', category: 'inscricao', dueDate: '2027-02-03', ref: `${e}, Anexo I` },
    { id: 'local', label: 'Consultar local e sala da prova na Área do Candidato', category: 'prova', dueDate: '2027-02-04', ref: `${e}, item 7.6` },
    { id: 'rota', label: 'Planejar trajeto: portões abrem 13h15 e fecham 14h00 (chegar 30 min antes)', category: 'prova', dueDate: '2027-02-13', ref: `${e}, itens 7.7 e 7.7.1` },
    { id: 'doc', label: 'Separar documento de identidade original com foto (conferir regras do item 9)', category: 'prova', dueDate: '2027-02-13', ref: `${e}, item 9` },
    { id: 'caneta', label: 'Separar caneta esferográfica de tinta preta em material transparente (conferir item 8)', category: 'prova', dueDate: '2027-02-13', ref: `${e}, item 8` },
    { id: 'gab', label: 'Conferir gabarito preliminar e avaliar recursos (16 e 17/02)', category: 'pos_prova', dueDate: '2027-02-16', ref: `${e}, Anexo I` },
    { id: 'tit-dip', label: 'Diploma de graduação (Gestão Pública) — requisito de investidura', category: 'titulos', dueDate: null, ref: `${e}, Anexo II / Errata 01` },
    { id: 'tit-pos', label: 'Certificado da pós em RH (≥ 360 h) + histórico, se o nome não evidenciar a área', category: 'titulos', dueDate: '2027-02-24', ref: `${e}, itens 14.2, 14.3.1 e 14.3.1.1` },
    { id: 'tit-exp', label: 'Comprovação de experiência (servidora pública): termo de posse ou documento oficial + declaração com período, escolaridade exigida e atividades', category: 'titulos', dueDate: '2027-02-24', ref: `${e}, item 14.3.2.2 (Errata 01)` },
    { id: 'tit-env', label: 'Enviar títulos na Área do Candidato (18/02 08h a 24/02 23h59)', category: 'titulos', dueDate: '2027-02-24', ref: `${e}, item 14.2` },
  ];
  return items.map((x, i) => ({ ...x, done: false, note: '', order: i }));
}

type SeedQuestion = Omit<Question, 'id' | 'hash' | 'createdAt' | 'annulled' | 'year' | 'board' | 'validation' | 'difficulty'> & {
  id: string;
  difficulty?: 1 | 2 | 3;
};

export async function seedIfNeeded(db: AppDB): Promise<'seeded' | 'updated' | 'ok'> {
  const meta = await db.meta.get('seed');
  if (meta?.value === SEED_VERSION) return 'ok';
  const now = nowISO();
  await db.transaction('rw', [db.sources, db.subjects, db.topics, db.settings, db.checklist, db.materials, db.questions, db.flashcards, db.meta, db.audit], async () => {
    await db.sources.bulkPut(edital.sources as Source[]);
    await db.subjects.bulkPut(edital.subjects as Subject[]);
    const existing = new Map((await db.topics.toArray()).map((t) => [t.id, t]));
    const topics: Topic[] = edital.topics.map((t) => ({
      id: t.id,
      subjectId: t.subjectId,
      parentId: t.parentId,
      order: t.order,
      title: t.title,
      officialText: t.officialText,
      sourceId: t.sourceId,
      page: t.page,
      locator: t.locator,
      validation: t.status as Topic['validation'],
      status: existing.get(t.id)?.status ?? 'a_estudar',
      updatedAt: existing.get(t.id)?.updatedAt ?? now,
    }));
    await db.topics.bulkPut(topics);
    if (!(await db.settings.get('main'))) await db.settings.put(defaultSettings());
    if ((await db.checklist.count()) === 0) await db.checklist.bulkPut(defaultChecklist());
    // Conteúdo inicial: só insere o que ainda não existe (não sobrescreve edições da usuária)
    const mats = seedContent.materials as Omit<Material, 'createdAt' | 'updatedAt'>[];
    for (const m of mats) if (!(await db.materials.get(m.id))) await db.materials.put({ ...m, createdAt: now, updatedAt: now });
    for (const q of seedContent.questions as SeedQuestion[]) {
      if (await db.questions.get(q.id)) continue;
      await db.questions.put({
        ...q,
        validation: 'pending',
        annulled: false,
        difficulty: q.difficulty ?? null,
        year: null,
        board: null,
        hash: questionHash(q.stem, q.options),
        createdAt: now,
      });
    }
    for (const f of seedContent.flashcards as Omit<Flashcard, 'step' | 'dueDate' | 'lapses' | 'createdAt'>[]) {
      if (!(await db.flashcards.get(f.id))) await db.flashcards.put({ ...f, step: -1, dueDate: '2026-12-04', lapses: 0, createdAt: now });
    }
    await db.meta.put({ key: 'seed', value: SEED_VERSION });
    await db.audit.put({ id: `seed-${now}`, at: now, entity: 'sistema', entityId: 'seed', action: meta ? 'atualização de base' : 'carga inicial', detail: SEED_VERSION });
  });
  return meta ? 'updated' : 'seeded';
}
