import { useState } from 'react';
import { Badge, Card, Empty, Loading, Notice, Tabs, ValBadge } from '../components/ui';
import { fmtDate } from '../domain/dates';
import type { Confidence, ErrorReason, Question, Review, Topic } from '../domain/types';
import { useLive, useToday } from '../hooks';
import { answerQuestion, classifyError, completeReview, gradeFlashcard } from '../storage/actions';
import { db } from '../storage/db';
import { QuestionView, REASONS } from './Questions';

export default function ReviewPage() {
  const [tab, setTab] = useState<'fila' | 'flash' | 'erros'>('fila');
  const today = useToday();
  const reviews = useLive(() => db.reviews.where('status').equals('pending').toArray());
  const cards = useLive(() => db.flashcards.toArray());
  const errors = useLive(() => db.errors.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const settings = useLive(() => db.settings.get('main'));
  if (!reviews || !cards || !errors || !topics || !settings) return <Loading />;
  const due = reviews.filter((r) => r.dueDate <= today).sort((a, b) => a.dueDate.localeCompare(b.dueDate));
  const dueCards = cards.filter((c) => c.dueDate <= today && c.dueDate < settings.examDate);
  const upcoming = reviews.filter((r) => r.dueDate > today).length;
  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Revisão e caderno de erros</h1>
          <p className="muted">Intervalos {settings.reviewIntervals.join(', ')} dias após estudo/acerto; erro reinicia no intervalo curto. Vencidas aparecem primeiro. {upcoming} revisão(ões) futura(s) agendada(s).</p>
        </div>
      </div>
      <Tabs value={tab} onChange={setTab} items={[['fila', `Fila de hoje (${due.length})`], ['flash', `Flashcards (${dueCards.length})`], ['erros', `Caderno de erros (${errors.length})`]]} />
      {tab === 'fila' && (due.length === 0 ? <Empty title="Nenhuma revisão para hoje">Revisões aparecem depois de concluir sessões de estudo e ao errar questões.</Empty> : <ReviewItem key={due[0].id} r={due[0]} today={today} topics={topics} left={due.length} />)}
      {tab === 'flash' && <Flashcards cards={dueCards} topics={topics} today={today} />}
      {tab === 'erros' && <ErrorBook topics={topics} />}
    </div>
  );
}

function ReviewItem({ r, today, topics, left }: { r: Review; today: string; topics: Topic[]; left: number }) {
  const q = useLive(async () => (r.questionId ? db.questions.get(r.questionId) : undefined), [r.questionId]);
  const [sel, setSel] = useState<number | null>(null);
  const [revealed, setRevealed] = useState(false);
  const topic = topics.find((t) => t.id === r.topicId);
  const overdue = r.dueDate < today;
  const header = <>{overdue && <Badge tone="bad">vencida desde {fmtDate(r.dueDate)}</Badge>} <Badge>{r.reason === 'erro' ? 'após erro' : r.reason === 'acerto' ? 'após acerto' : 'após estudo'}</Badge> <span className="muted small">{left} na fila</span></>;
  if (r.questionId) {
    if (!q) return <Notice tone="warn">Questão removida. <button className="link" onClick={() => db.reviews.delete(r.id)}>Descartar revisão</button></Notice>;
    return (
      <Card title={<>Refaça a questão {header}</>}>
        <QuestionView q={q as Question} selected={sel} onSelect={setSel} revealed={revealed} topics={topics} />
        <div className="row gap" style={{ marginTop: 10 }}>
          {!revealed ? <button className="primary" disabled={sel === null} onClick={async () => { setRevealed(true); }}>Conferir</button>
            : <button className="primary" onClick={() => answerQuestion(db, { questionId: q.id, selected: sel, confidence: null, seconds: 0, mode: 'revisao' }, today)}>Registrar e próxima</button>}
        </div>
      </Card>
    );
  }
  return (
    <Card title={<>Revisar tópico {header}</>}>
      <h3>{topic?.title ?? r.topicId}</h3>
      {topic && <div className="official">{topic.officialText}</div>}
      <p className="small">Tente explicar o tópico de memória (em voz alta ou no papel) antes de abrir o material. Depois confira em <a href={`#/biblioteca/${r.topicId}`}>Biblioteca</a> ou resolva <a href={`#/questoes/${r.topicId}`}>questões</a>.</p>
      <div className="row gap">
        <button onClick={() => completeReview(db, r.id, false, today)}>Tive dificuldade (volta para amanhã)</button>
        <button className="primary" onClick={() => completeReview(db, r.id, true, today)}>Lembrei bem (próximo intervalo)</button>
      </div>
    </Card>
  );
}

function Flashcards({ cards, topics, today }: { cards: { id: string; topicId: string; front: string; back: string; validation: 'rascunho' | 'revisado' | 'validado'; lapses: number }[]; topics: Topic[]; today: string }) {
  const [flip, setFlip] = useState(false);
  if (!cards.length) return <Empty title="Nenhum flashcard para hoje">Crie cartões na Biblioteca ou importe pelo Professor IA.</Empty>;
  const c = cards[0];
  const grade = async (ok: boolean) => { await gradeFlashcard(db, c.id, ok, today); setFlip(false); };
  return (
    <Card title={<>{topics.find((t) => t.id === c.topicId)?.title} <ValBadge v={c.validation} /> <span className="muted small">{cards.length} restante(s)</span></>}>
      {c.validation === 'rascunho' && <Notice tone="warn">Cartão em rascunho (gerado por IA) — confira a resposta na fonte.</Notice>}
      <button className="flash" style={{ width: '100%' }} onClick={() => setFlip(!flip)} aria-live="polite">{flip ? c.back : c.front}</button>
      <div className="row gap end" style={{ marginTop: 10 }}>
        {!flip ? <button className="primary" onClick={() => setFlip(true)}>Mostrar resposta</button> : <>
          <button onClick={() => grade(false)}>Errei</button>
          <button className="primary" onClick={() => grade(true)}>Acertei</button>
        </>}
      </div>
    </Card>
  );
}

function ErrorBook({ topics }: { topics: Topic[] }) {
  const [reason, setReason] = useState('');
  const data = useLive(async () => {
    const errs = await db.errors.toArray();
    const qs = await db.questions.bulkGet([...new Set(errs.map((e) => e.questionId))]);
    return { errs: errs.sort((a, b) => b.createdAt.localeCompare(a.createdAt)), qById: new Map(qs.filter(Boolean).map((q) => [q!.id, q!])) };
  });
  if (!data) return <Loading />;
  const { errs, qById } = data;
  if (!errs.length) return <Empty title="Caderno vazio">Questões erradas entram aqui automaticamente.</Empty>;
  const counts = REASONS.map(([k, l]) => [l, errs.filter((e) => e.reason === k).length] as const);
  const list = errs.filter((e) => !reason || (reason === 'none' ? !e.reason : e.reason === reason));
  return (
    <div className="stack">
      <Card title="Padrões de erro">
        <div className="row gap">{counts.map(([l, n]) => <Badge key={l} tone={n ? 'info' : 'neutral'}>{l}: {n}</Badge>)}<Badge tone="warn">sem motivo: {errs.filter((e) => !e.reason).length}</Badge></div>
        <label className="field" style={{ maxWidth: 260, marginTop: 8 }}>Filtrar<select value={reason} onChange={(e) => setReason(e.target.value)}><option value="">Todos</option><option value="none">Sem motivo</option>{REASONS.map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select></label>
      </Card>
      {list.map((e) => {
        const q = qById.get(e.questionId);
        return (
          <Card key={e.id} title={<span className="small">{new Date(e.createdAt).toLocaleDateString('pt-BR')} · {q?.topicIds.map((t) => topics.find((x) => x.id === t)?.title).join(', ')}</span>}>
            <p className="plain">{q?.stem ?? '(questão removida)'}</p>
            <div className="row gap">
              <select aria-label="Motivo" value={e.reason ?? ''} onChange={(ev) => classifyError(db, e.id, { reason: (ev.target.value || null) as ErrorReason | null })}><option value="">Motivo…</option>{REASONS.map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select>
              <select aria-label="Confiança" value={e.confidence ?? ''} onChange={(ev) => classifyError(db, e.id, { confidence: (ev.target.value || null) as Confidence | null })}><option value="">Confiança…</option><option value="baixa">baixa</option><option value="media">média</option><option value="alta">alta</option></select>
              <input aria-label="Nota própria" defaultValue={e.note} placeholder="Nota própria" onBlur={(ev) => classifyError(db, e.id, { note: ev.target.value })} style={{ flex: 1, minWidth: 220 }} />
              {q && <a className="small" href={`#/questoes/${q.topicIds[0]}`}>Questões relacionadas →</a>}
            </div>
            {q && <details className="small"><summary>Ver explicação</summary><p className="plain">{q.explanation}</p></details>}
          </Card>
        );
      })}
    </div>
  );
}
