import { useEffect, useMemo, useState } from 'react';
import { Badge, Card, ConfirmButton, Empty, Loading, Notice, ORIGIN_LABEL, Tabs, ValBadge } from '../components/ui';
import { questionHash } from '../domain/dedupe';
import type { Attempt, Confidence, ErrorReason, Question, QuestionValidation, Subject, Topic } from '../domain/types';
import { useLive } from '../hooks';
import { type NewQuestion, answerQuestion, classifyError, deleteQuestion, importQuestions, setQuestionFlags } from '../storage/actions';
import { db } from '../storage/db';
import { parseAI } from '../schemas/ai';
import { QUESTION_CSV_HEADER, csvToQuestions } from '../schemas/csv';

export const LETTERS = 'ABCDE';
export const REASONS: [ErrorReason, string][] = [['conteudo', 'Conteúdo'], ['interpretacao', 'Interpretação'], ['distracao', 'Distração'], ['chute', 'Chute'], ['tempo', 'Tempo']];

interface Filters { subject: string; topic: string; origin: string; validation: string; difficulty: string; year: string; only: '' | 'nunca' | 'erradas' }

export default function Questions({ route }: { route: string }) {
  const arg = route.split('/')[1] ?? '';
  const [tab, setTab] = useState<'resolver' | 'banco' | 'importar'>('resolver');
  const [f, setF] = useState<Filters>({ subject: arg.startsWith('s:') ? arg.slice(2) : '', topic: arg && !arg.startsWith('s:') ? arg : '', origin: '', validation: '', difficulty: '', year: '', only: '' });
  useEffect(() => setF((x) => ({ ...x, subject: arg.startsWith('s:') ? arg.slice(2) : x.subject, topic: arg && !arg.startsWith('s:') ? arg : '' })), [arg]);
  const subjects = useLive(() => db.subjects.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const questions = useLive(() => db.questions.toArray());
  const attempts = useLive(() => db.attempts.toArray());
  if (!subjects || !topics || !questions || !attempts) return <Loading />;

  const lastByQ = new Map<string, Attempt>();
  for (const a of attempts) { const p = lastByQ.get(a.questionId); if (!p || p.at < a.at) lastByQ.set(a.questionId, a); }
  const filtered = questions.filter((q) =>
    (!f.subject || q.subjectId === f.subject) && (!f.topic || q.topicIds.includes(f.topic)) && (!f.origin || q.origin === f.origin) &&
    (!f.validation || q.validation === f.validation) && (!f.difficulty || String(q.difficulty) === f.difficulty) && (!f.year || String(q.year) === f.year) &&
    (f.only !== 'nunca' || !lastByQ.has(q.id)) && (f.only !== 'erradas' || (lastByQ.has(q.id) && !lastByQ.get(q.id)!.correct)) && q.validation !== 'rejected');
  const years = [...new Set(questions.map((q) => q.year).filter(Boolean))].sort();
  const pendingCount = questions.filter((q) => q.validation !== 'validated').length;

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Banco de questões</h1>
          <p className="muted">{questions.length} questões · {questions.filter((q) => q.validation === 'validated').length} validadas. Questões reais só com fonte rastreável; inéditas de IA ficam pendentes até sua revisão.</p>
        </div>
      </div>
      {pendingCount > 0 && <Notice tone="warn">{pendingCount} questão(ões) não validadas: o desempenho nelas aparece separado e não entra na métrica principal nem em simulado oficial.</Notice>}
      <Tabs value={tab} onChange={setTab} items={[['resolver', 'Resolver'], ['banco', 'Gerenciar'], ['importar', 'Importar JSON/CSV']]} />
      {tab !== 'importar' && (
        <div className="row gap">
          <select aria-label="Disciplina" value={f.subject} onChange={(e) => setF({ ...f, subject: e.target.value, topic: '' })}><option value="">Todas as disciplinas</option>{subjects.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}</select>
          <select aria-label="Tópico" value={f.topic} onChange={(e) => setF({ ...f, topic: e.target.value })} style={{ maxWidth: 280 }}><option value="">Todos os tópicos</option>{topics.filter((t) => !f.subject || t.subjectId === f.subject).map((t) => <option key={t.id} value={t.id}>{t.title}</option>)}</select>
          <select aria-label="Origem" value={f.origin} onChange={(e) => setF({ ...f, origin: e.target.value })}><option value="">Toda origem</option>{Object.entries(ORIGIN_LABEL).filter(([k]) => k !== 'oficial').map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select>
          <select aria-label="Status" value={f.validation} onChange={(e) => setF({ ...f, validation: e.target.value })}><option value="">Todo status</option><option value="validated">Validadas</option><option value="reviewed">Revisadas</option><option value="pending">Não validadas</option></select>
          <select aria-label="Dificuldade" value={f.difficulty} onChange={(e) => setF({ ...f, difficulty: e.target.value })}><option value="">Toda dificuldade</option><option value="1">Fácil</option><option value="2">Média</option><option value="3">Difícil</option></select>
          {years.length > 0 && <select aria-label="Ano" value={f.year} onChange={(e) => setF({ ...f, year: e.target.value })}><option value="">Todo ano</option>{years.map((y) => <option key={y!} value={String(y)}>{y}</option>)}</select>}
          <select aria-label="Situação" value={f.only} onChange={(e) => setF({ ...f, only: e.target.value as Filters['only'] })}><option value="">Todas</option><option value="nunca">Nunca respondidas</option><option value="erradas">Erradas na última vez</option></select>
          <span className="muted small">{filtered.length} questão(ões)</span>
        </div>
      )}
      {tab === 'resolver' && <Solver pool={filtered} topics={topics} subjects={subjects} />}
      {tab === 'banco' && <Manage list={filtered} topics={topics} subjects={subjects} lastByQ={lastByQ} />}
      {tab === 'importar' && <Importer topics={topics} />}
    </div>
  );
}

export function QuestionView({ q, selected, onSelect, revealed, topics }: { q: Question; selected: number | null; onSelect?: (i: number) => void; revealed: boolean; topics: Topic[] }) {
  const wrongIdx = [0, 1, 2, 3, 4].filter((i) => i !== q.correctOption);
  return (
    <div className="stack">
      <div className="row gap small">
        <ValBadge v={q.validation} /><Badge>{ORIGIN_LABEL[q.origin]}</Badge>
        {q.annulled && <Badge tone="bad">anulada</Badge>}
        {q.difficulty && <Badge>{['fácil', 'média', 'difícil'][q.difficulty - 1]}</Badge>}
        {q.year && <Badge>{q.board ?? ''} {q.year}</Badge>}
        <span className="muted">{q.topicIds.map((t) => topics.find((x) => x.id === t)?.title ?? t).join(' · ')}</span>
      </div>
      <div className="plain"><b>{q.stem}</b></div>
      <div role="radiogroup" aria-label="Alternativas">
        {q.options.map((o, i) => {
          const cls = revealed ? (i === q.correctOption ? 'right' : i === selected ? 'wrong' : '') : i === selected ? 'sel' : '';
          return (
            <button key={i} role="radio" aria-checked={selected === i} className={`opt ${cls}`} disabled={revealed || !onSelect} onClick={() => onSelect?.(i)}>
              <span className="l">{LETTERS[i]}</span><span>{o}</span>
            </button>
          );
        })}
      </div>
      {revealed && (
        <div className="stack">
          <Notice tone={selected === q.correctOption ? 'ok' : selected === null ? 'warn' : 'bad'}>
            {selected === null ? 'Em branco.' : selected === q.correctOption ? 'Correta!' : `Errada — gabarito: ${LETTERS[q.correctOption]}.`}
            {q.annulled && ' (Questão anulada: conta como correta para todos.)'}
          </Notice>
          <div><b>Justificativa:</b> <span className="plain">{q.explanation}</span></div>
          {q.distractors.length > 0 && (
            <div className="small"><b>Por que as outras estão erradas:</b>
              <ul>{q.distractors.map((d, i) => <li key={i}><b>{LETTERS[wrongIdx[i]] ?? '?'}</b>: {d}</li>)}</ul>
            </div>
          )}
          {q.sourceRefs.length ? (
            <p className="small muted">Referências: {q.sourceRefs.map((r, i) => <span key={i}><a href={r.url} target="_blank" rel="noreferrer">{r.locator || r.url}</a>{i < q.sourceRefs.length - 1 ? '; ' : ''}</span>)}</p>
          ) : <Badge tone="warn">sem referência verificável</Badge>}
        </div>
      )}
    </div>
  );
}

export function Solver({ pool, topics }: { pool: Question[]; topics: Topic[]; subjects: Subject[] }) {
  const [idx, setIdx] = useState(0);
  const [sel, setSel] = useState<number | null>(null);
  const [conf, setConf] = useState<Confidence | ''>('');
  const [revealed, setRevealed] = useState(false);
  const [started, setStarted] = useState(Date.now());
  const [errId, setErrId] = useState<string | null>(null);
  const [reason, setReason] = useState<ErrorReason | ''>('');
  const [note, setNote] = useState('');
  const order = useMemo(() => [...pool].sort(() => 0.5 - Math.random()).map((q) => q.id), [pool.length]); // eslint-disable-line react-hooks/exhaustive-deps
  const q = pool.find((x) => x.id === order[idx % Math.max(1, order.length)]);
  if (!pool.length) return <Empty title="Nenhuma questão com esses filtros">Gere questões inéditas no <a href="#/professor">Professor IA</a> ou importe questões autorizadas em “Importar”.</Empty>;
  if (!q) return <Loading />;
  const next = () => { setIdx(idx + 1); setSel(null); setConf(''); setRevealed(false); setStarted(Date.now()); setErrId(null); setReason(''); setNote(''); };
  return (
    <Card title={`Questão ${(idx % order.length) + 1} de ${order.length}`}>
      <QuestionView q={q} selected={sel} onSelect={setSel} revealed={revealed} topics={topics} />
      {!revealed ? (
        <div className="row gap" style={{ marginTop: 12 }}>
          <label className="row gap small">Confiança
            <select value={conf} onChange={(e) => setConf(e.target.value as Confidence)}><option value="">—</option><option value="baixa">baixa</option><option value="media">média</option><option value="alta">alta</option></select>
          </label>
          <button className="primary" disabled={sel === null} onClick={async () => {
            const a = await answerQuestion(db, { questionId: q.id, selected: sel, confidence: conf || null, seconds: (Date.now() - started) / 1000, mode: 'treino' });
            setRevealed(true);
            if (!a.correct) setErrId((await db.errors.where('attemptId').equals(a.id).first())?.id ?? null);
          }}>Responder</button>
          <button onClick={next}>Pular</button>
        </div>
      ) : (
        <div className="stack" style={{ marginTop: 12 }}>
          {errId && (
            <div className="card">
              <b>Caderno de erros</b> <span className="muted small">— a questão entrou na fila de revisão para amanhã.</span>
              <div className="row gap" style={{ marginTop: 8 }}>
                <select aria-label="Motivo do erro" value={reason} onChange={(e) => setReason(e.target.value as ErrorReason)}><option value="">Motivo do erro…</option>{REASONS.map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select>
                <input aria-label="Nota" placeholder="O que eu não posso esquecer…" value={note} onChange={(e) => setNote(e.target.value)} style={{ flex: 1, minWidth: 200 }} />
                <button onClick={() => classifyError(db, errId, { reason: reason || null, note, confidence: conf || null })}>Salvar no caderno</button>
              </div>
            </div>
          )}
          <div className="row gap"><button className="primary" onClick={next}>Próxima</button></div>
        </div>
      )}
    </Card>
  );
}

function Manage({ list, topics, lastByQ }: { list: Question[]; topics: Topic[]; subjects: Subject[]; lastByQ: Map<string, Attempt> }) {
  const [open, setOpen] = useState<string | null>(null);
  if (!list.length) return <Empty title="Nenhuma questão com esses filtros" />;
  return (
    <Card>
      <div className="table-wrap"><table>
        <thead><tr><th>Enunciado</th><th>Origem</th><th>Status</th><th>Última</th><th>Ações</th></tr></thead>
        <tbody>{list.map((q) => (
          <tr key={q.id}>
            <td style={{ maxWidth: 480 }}>
              <button className="link" onClick={() => setOpen(open === q.id ? null : q.id)}>{q.stem.slice(0, 140)}{q.stem.length > 140 ? '…' : ''}</button>
              {open === q.id && <div className="card" style={{ marginTop: 8 }}><QuestionView q={q} selected={lastByQ.get(q.id)?.selected ?? null} revealed topics={topics} /></div>}
            </td>
            <td><Badge>{ORIGIN_LABEL[q.origin]}</Badge></td>
            <td>
              <select aria-label="Status de validação" value={q.validation} onChange={(e) => setQuestionFlags(db, q.id, { validation: e.target.value as QuestionValidation })}>
                <option value="pending">Não validada</option><option value="reviewed">Revisada</option><option value="validated">Validada</option><option value="rejected">Rejeitada</option>
              </select>
              {q.annulled && <div><Badge tone="bad">anulada</Badge></div>}
            </td>
            <td>{lastByQ.has(q.id) ? (lastByQ.get(q.id)!.correct ? <Badge tone="ok">acerto</Badge> : <Badge tone="bad">erro</Badge>) : <span className="muted">—</span>}</td>
            <td>
              <div className="row gap">
                <button className="small" onClick={() => setQuestionFlags(db, q.id, { annulled: !q.annulled })}>{q.annulled ? 'Desanular' : 'Anular'}</button>
                <ConfirmButton className="small danger" label="Excluir" message="Excluir a questão e todo o histórico de respostas dela?" onConfirm={() => deleteQuestion(db, q.id)} />
              </div>
            </td>
          </tr>
        ))}</tbody>
      </table></div>
      <p className="muted small">Valide uma questão inédita só depois de conferir gabarito e referência na fonte oficial — validação estrutural não é revisão factual.</p>
    </Card>
  );
}

function Importer({ topics }: { topics: Topic[] }) {
  const [mode, setMode] = useState<'json' | 'csv'>('json');
  const [raw, setRaw] = useState('');
  const [preview, setPreview] = useState<{ items: NewQuestion[]; errors: string[]; warnings: string[]; dupes: number } | null>(null);
  const [done, setDone] = useState<string | null>(null);
  const ids = new Set(topics.map((t) => t.id));
  const analyze = async () => {
    setDone(null);
    const existing = new Set((await db.questions.toArray()).map((q) => q.hash));
    let items: NewQuestion[] = [];
    let errors: string[] = [];
    let warnings: string[] = [];
    if (mode === 'json') {
      const r = parseAI('questions', raw, ids);
      errors = r.errors; warnings = r.warnings;
      if (r.ok) {
        const subj = topics.find((t) => t.id === r.data!.topicId)!.subjectId;
        items = r.data!.questions.map((q) => ({ topicIds: [r.data!.topicId], subjectId: subj, stem: q.stem, options: q.options, correctOption: q.correctOption, explanation: q.explanation, distractors: q.distractors, origin: 'ai_original', sourceRefs: q.sourceRefs, validation: 'pending', annulled: false, difficulty: q.difficulty ?? null, year: null, board: null }));
      }
    } else {
      const r = csvToQuestions(raw, ids);
      errors = r.errors;
      items = r.rows.map((x) => ({ topicIds: [x.topicId], subjectId: topics.find((t) => t.id === x.topicId)!.subjectId, stem: x.stem, options: x.options, correctOption: x.correctOption, explanation: x.explanation, distractors: [], origin: x.origin, sourceRefs: x.sourceUrl ? [{ url: x.sourceUrl, locator: x.sourceLocator }] : [], validation: 'pending', annulled: false, difficulty: x.difficulty, year: x.year, board: x.board }));
    }
    const dupes = items.filter((i) => existing.has(questionHash(i.stem, i.options))).length;
    setPreview({ items, errors, warnings, dupes });
  };
  return (
    <div className="grid two">
      <Card title="Colar ou carregar arquivo">
        <Tabs value={mode} onChange={(m) => { setMode(m); setPreview(null); }} items={[['json', 'JSON (contrato do Professor IA)'], ['csv', 'CSV']]} />
        {mode === 'csv' && <p className="small muted">Colunas: {QUESTION_CSV_HEADER.join(', ')}. Gabarito A–E. Origem: real, adaptada, ai_original ou usuario. Questão “real” exige fonteUrl https e permissão de uso.</p>}
        <input type="file" accept={mode === 'json' ? '.json,application/json' : '.csv,text/csv'} onChange={async (e) => { const file = e.target.files?.[0]; if (file) setRaw(await file.text()); }} aria-label="Arquivo" />
        <textarea value={raw} onChange={(e) => setRaw(e.target.value)} placeholder={mode === 'json' ? 'Cole aqui o JSON retornado pela IA' : 'Cole aqui o CSV'} style={{ marginTop: 8 }} />
        <div className="row gap end" style={{ marginTop: 8 }}><button className="primary" disabled={!raw.trim()} onClick={analyze}>Validar e pré-visualizar</button></div>
      </Card>
      <Card title="Pré-visualização">
        {!preview ? <p className="muted">Nada é salvo antes de você confirmar.</p> : (
          <div className="stack">
            {preview.errors.map((e) => <Notice key={e} tone="bad">{e}</Notice>)}
            {preview.warnings.map((w) => <Notice key={w} tone="warn">{w}</Notice>)}
            <p><b>{preview.items.length}</b> questão(ões) válida(s){preview.dupes ? `, ${preview.dupes} duplicada(s) serão ignoradas` : ''}. Entram como <ValBadge v="pending" />.</p>
            <ol className="small">{preview.items.slice(0, 30).map((q, i) => <li key={i}>{q.stem.slice(0, 120)} <span className="muted">(gabarito {LETTERS[q.correctOption]})</span></li>)}</ol>
            <div className="row gap end">
              <button onClick={() => setPreview(null)}>Rejeitar</button>
              <button className="primary" disabled={!preview.items.length} onClick={async () => {
                const r = await importQuestions(db, preview.items, mode);
                setDone(`${r.added} importadas, ${r.dupes.length} duplicadas ignoradas.`); setPreview(null); setRaw('');
              }}>Importar {preview.items.length}</button>
            </div>
          </div>
        )}
        {done && <Notice tone="ok">{done}</Notice>}
      </Card>
    </div>
  );
}
