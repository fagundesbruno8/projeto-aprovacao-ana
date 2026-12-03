// Contratos de importação de conteúdo gerado externamente (ChatGPT/Claude).
// Respostas são tratadas como DADOS: validadas, exibidas em texto puro e salvas como pendentes.
import { z } from 'zod';
import { normalizeText } from '../domain/dedupe';

const text = (min = 1, max = 4000) => z.string().trim().min(min).max(max);

export const SourceRefSchema = z.object({
  url: z.string().trim().url().refine((u) => u.startsWith('https://'), 'URL precisa começar com https://'),
  locator: text(1, 200),
});

export const AIQuestionSchema = z
  .object({
    stem: text(10, 4000),
    options: z.array(text(1, 1000)).length(5, 'São exigidas exatamente 5 alternativas'),
    correctOption: z.number().int().min(0).max(4),
    explanation: text(10, 6000),
    distractors: z.array(text(3, 2000)).length(4, 'Explique os 4 distratores'),
    sourceRefs: z.array(SourceRefSchema).max(10),
    origin: z.literal('ai_original'),
    validation: z.literal('pending'),
    difficulty: z.union([z.literal(1), z.literal(2), z.literal(3)]).optional(),
  })
  .superRefine((q, ctx) => {
    const norm = q.options.map(normalizeText);
    if (new Set(norm).size !== norm.length) ctx.addIssue({ code: 'custom', path: ['options'], message: 'Alternativas repetidas' });
  });

export const AIQuestionsPayload = z.object({
  topicId: text(1, 40),
  questions: z.array(AIQuestionSchema).min(1).max(50),
});

export const AITheoryPayload = z.object({
  topicId: text(1, 40),
  materials: z
    .array(
      z.object({
        kind: z.enum(['teoria', 'resumo', 'exemplo', 'mapa']),
        title: text(3, 200),
        body: text(20, 30000),
        sourceRefs: z.array(SourceRefSchema).max(20),
        validation: z.literal('rascunho'),
      }),
    )
    .min(1)
    .max(10),
});

export const AIFlashcardsPayload = z.object({
  topicId: text(1, 40),
  flashcards: z
    .array(z.object({ front: text(3, 600), back: text(1, 1500), sourceRefs: z.array(SourceRefSchema).max(5) }))
    .min(1)
    .max(60),
});

export const AIReviewPayload = z.object({
  topicId: text(1, 40),
  feedback: text(10, 10000),
  gaps: z.array(text(3, 500)).max(20),
  sourceRefs: z.array(SourceRefSchema).max(10),
});

export type AIKind = 'questions' | 'theory' | 'flashcards' | 'review';
export const PAYLOADS = { questions: AIQuestionsPayload, theory: AITheoryPayload, flashcards: AIFlashcardsPayload, review: AIReviewPayload };

export interface ParseResult<T> {
  ok: boolean;
  data?: T;
  errors: string[];
  warnings: string[];
}

/** Lê JSON colado; tolera cercas ```json com aviso, nunca executa nada. */
export function parseAI<K extends AIKind>(kind: K, raw: string, knownTopicIds: Set<string>): ParseResult<z.infer<(typeof PAYLOADS)[K]>> {
  const warnings: string[] = [];
  let s = raw.trim();
  const fence = s.match(/^```(?:json)?\s*([\s\S]*?)\s*```$/i);
  if (fence) {
    s = fence[1];
    warnings.push('A resposta veio dentro de bloco ```json — o bloco foi removido. Peça JSON puro da próxima vez.');
  }
  let obj: unknown;
  try {
    obj = JSON.parse(s);
  } catch (e) {
    return { ok: false, errors: [`JSON inválido: ${(e as Error).message}`], warnings };
  }
  const r = PAYLOADS[kind].safeParse(obj);
  if (!r.success) {
    return { ok: false, errors: r.error.issues.map((i) => `${i.path.join('.') || '(raiz)'}: ${i.message}`), warnings };
  }
  const data = r.data as { topicId: string; questions?: { sourceRefs: unknown[] }[] };
  if (!knownTopicIds.has(data.topicId)) return { ok: false, errors: [`topicId desconhecido: ${data.topicId}`], warnings };
  if (/<\s*\/?\s*(script|iframe|img|svg|object)/i.test(s)) warnings.push('Há marcação HTML no conteúdo; ela será exibida como texto, nunca executada.');
  if (data.questions?.some((q) => q.sourceRefs.length === 0)) warnings.push('Há questões sem fonte — ficarão marcadas como pendência de referência.');
  return { ok: true, data: r.data as z.infer<(typeof PAYLOADS)[K]>, errors: [], warnings };
}
