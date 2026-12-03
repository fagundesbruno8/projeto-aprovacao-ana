// CSV simples (RFC 4180: aspas duplas, vírgula ou ponto e vírgula).

export function parseCSV(input: string): string[][] {
  const s = input.replace(/^﻿/, '');
  const firstLine = s.split(/\r?\n/, 1)[0] ?? '';
  const sep = (firstLine.match(/;/g)?.length ?? 0) > (firstLine.match(/,/g)?.length ?? 0) ? ';' : ',';
  const rows: string[][] = [];
  let row: string[] = [];
  let cell = '';
  let q = false;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (q) {
      if (c === '"' && s[i + 1] === '"') {
        cell += '"';
        i++;
      } else if (c === '"') q = false;
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === sep) {
      row.push(cell);
      cell = '';
    } else if (c === '\n' || c === '\r') {
      if (c === '\r' && s[i + 1] === '\n') i++;
      row.push(cell);
      if (row.some((x) => x.trim() !== '')) rows.push(row);
      row = [];
      cell = '';
    } else cell += c;
  }
  row.push(cell);
  if (row.some((x) => x.trim() !== '')) rows.push(row);
  return rows;
}

export function toCSV(rows: (string | number | null | undefined)[][]): string {
  const esc = (v: string | number | null | undefined) => {
    const t = v === null || v === undefined ? '' : String(v);
    return /[",;\n\r]/.test(t) ? `"${t.replace(/"/g, '""')}"` : t;
  };
  return '﻿' + rows.map((r) => r.map(esc).join(';')).join('\r\n');
}

export const QUESTION_CSV_HEADER = ['topicId', 'enunciado', 'A', 'B', 'C', 'D', 'E', 'gabarito', 'explicacao', 'origem', 'fonteUrl', 'fonteLocal', 'ano', 'banca', 'dificuldade'];

export interface CSVQuestionRow {
  line: number;
  topicId: string;
  stem: string;
  options: string[];
  correctOption: number;
  explanation: string;
  origin: 'real' | 'adaptada' | 'ai_original' | 'usuario';
  sourceUrl: string;
  sourceLocator: string;
  year: number | null;
  board: string | null;
  difficulty: 1 | 2 | 3 | null;
}

export function csvToQuestions(input: string, knownTopicIds: Set<string>) {
  const rows = parseCSV(input);
  const errors: string[] = [];
  const out: CSVQuestionRow[] = [];
  if (!rows.length) return { rows: out, errors: ['Arquivo vazio'] };
  const header = rows[0].map((h) => h.trim());
  const idx = (k: string) => header.indexOf(k);
  const missing = QUESTION_CSV_HEADER.slice(0, 9).filter((k) => idx(k) < 0);
  if (missing.length) return { rows: out, errors: [`Colunas ausentes: ${missing.join(', ')}`] };
  rows.slice(1).forEach((r, i) => {
    const line = i + 2;
    const g = (k: string) => (idx(k) >= 0 ? (r[idx(k)] ?? '').trim() : '');
    const options = ['A', 'B', 'C', 'D', 'E'].map(g);
    const letter = g('gabarito').toUpperCase();
    const correct = 'ABCDE'.indexOf(letter);
    const origin = (g('origem') || 'usuario') as CSVQuestionRow['origin'];
    const errs: string[] = [];
    if (!knownTopicIds.has(g('topicId'))) errs.push(`topicId "${g('topicId')}" desconhecido`);
    if (g('enunciado').length < 10) errs.push('enunciado curto/vazio');
    if (options.some((o) => !o)) errs.push('alternativa vazia');
    if (new Set(options.map((o) => o.toLowerCase())).size !== 5) errs.push('alternativas repetidas');
    if (correct < 0 || letter.length !== 1) errs.push('gabarito deve ser A–E');
    if (!['real', 'adaptada', 'ai_original', 'usuario'].includes(origin)) errs.push('origem inválida');
    if (origin === 'real' && !/^https:\/\//.test(g('fonteUrl'))) errs.push('questão real exige fonteUrl https rastreável');
    const d = Number(g('dificuldade'));
    if (errs.length) errors.push(`Linha ${line}: ${errs.join('; ')}`);
    else
      out.push({
        line,
        topicId: g('topicId'),
        stem: g('enunciado'),
        options,
        correctOption: correct,
        explanation: g('explicacao'),
        origin,
        sourceUrl: g('fonteUrl'),
        sourceLocator: g('fonteLocal'),
        year: g('ano') ? Number(g('ano')) || null : null,
        board: g('banca') || null,
        difficulty: d === 1 || d === 2 || d === 3 ? d : null,
      });
  });
  return { rows: out, errors };
}
