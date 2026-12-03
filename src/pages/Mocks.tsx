import { useEffect, useState } from 'react';
import { Badge, Card, ConfirmButton, Empty, Loading, Modal, Notice } from '../components/ui';
import { fmtDate } from '../domain/dates';
import { buildMock } from '../domain/mockBuilder';
import { fmtClock } from '../domain/timer';
import type { Mock, Question, Subject, Topic } from '../domain/types';
import { useLive, useNow } from '../hooks';
import { createMock, officialRules, saveMockState, submitMock } from '../storage/actions';
import { db } from '../storage/db';
import { LETTERS, QuestionView } from './Questions';

export default function Mocks() {
  const [openId, setOpenId] = useState<string | null>(null);
  const mocks = useLive(() => db.mocks.orderBy('startedAt').reverse().toArray());
  const subjects = useLive(() => db.subjects.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const questions = useLive(() => db.questions.toArray());
  if (!mocks || !subjects || !questions || !topics) return <Loading />;
  const current = mocks.find((m) => m.id === openId);
  if (current) return <Runner mock={current} subjects={subjects} topics={topics} onExit={() => setOpenId(null)} />;
  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Simulados</h1>
          <p className="muted">“Matriz oficial” só quando houver 60 questões validadas na proporção do edital (6/6/6/6/36). Fora disso o simulado é identificado como parcial e os critérios eliminatórios não são aplicados.</p>
        </div>
      </div>
      <NewMock questions={questions} subjects={subjects} mocks={mocks} onCreated={setOpenId} />
      <Card title="Histórico">
        {mocks.length === 0 ? <Empty title="Nenhum simulado ainda" /> : (
          <div className="table-wrap"><table>
            <thead><tr><th>Início</th><th>Simulado</th><th>Modo</th><th>Tipo</th><th>Resultado</th><th /></tr></thead>
            <tbody>{mocks.map((m) => (
              <tr key={m.id}>
                <td>{fmtDate(m.startedAt.slice(0, 10))}</td><td>{m.title}</td><td>{m.mode}</td>
                <td><Badge tone={m.kind === 'oficial' ? 'ok' : 'warn'}>{m.kind === 'oficial' ? 'matriz oficial' : 'parcial'}</Badge></td>
                <td>{m.result ? `${m.result.correct}/${m.result.total}` : <Badge tone="info">em andamento</Badge>}</td>
                <td><button className="small" onClick={() => setOpenId(m.id)}>{m.result ? 'Ver correção' : 'Continuar'}</button></td>
              </tr>
            ))}</tbody>
          </table></div>
        )}
      </Card>
    </div>
  );
}

function NewMock({ questions, subjects, mocks, onCreated }: { questions: Question[]; subjects: Subject[]; mocks: Mock[]; onCreated: (id: string) => void }) {
  const rules = officialRules();
  const [scale, setScale] = useState(1);
  const [mode, setMode] = useState<'prova' | 'treino'>('prova');
  const [allowUnval, setAllowUnval] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const cutoff = new Date(Date.now() - 14 * 86400000).toISOString();
  const recent = new Set(mocks.filter((m) => m.startedAt >= cutoff).flatMap((m) => m.questionIds));
  const plan = buildMock(questions, rules.blocks, { scale, recentIds: recent, allowUnvalidated: allowUnval, editalValidated: rules.validated });
  const duration = Math.max(10, Math.round(240 * (plan.questionIds.length / 60)));
  const stock = (sid: string) => {
    const qs = questions.filter((q) => q.subjectId === sid && !q.annulled && q.validation !== 'rejected');
    return [qs.filter((q) => q.validation === 'validated').length, qs.length];
  };
  return (
    <Card title="Novo simulado">
      <div className="table-wrap"><table>
        <thead><tr><th>Bloco</th><th>Oficial</th><th>Neste simulado</th><th>Estoque validado / total</th></tr></thead>
        <tbody>{rules.blocks.map((b) => {
          const sh = plan.shortages.find((s) => s.subjectId === b.subjectId);
          const [v, t] = stock(b.subjectId);
          return <tr key={b.subjectId}><td>{subjects.find((s) => s.id === b.subjectId)?.name}</td><td>{b.questions}</td><td>{sh ? <Badge tone="warn">{sh.got} de {sh.wanted}</Badge> : Math.round(b.questions * scale)}</td><td>{v} / {t}</td></tr>;
        })}</tbody>
      </table></div>
      <div className="row gap" style={{ marginTop: 10 }}>
        <label className="field">Tamanho<select value={scale} onChange={(e) => setScale(Number(e.target.value))}><option value={1}>Completo (60)</option><option value={0.5}>Metade (~30)</option><option value={0.25}>Curto (~15)</option></select></label>
        <label className="field">Modo<select value={mode} onChange={(e) => setMode(e.target.value as 'prova' | 'treino')}><option value="prova">Prova (cronômetro regressivo, correção só no fim)</option><option value="treino">Treino (sem limite de tempo)</option></select></label>
        <label className="row gap small"><input type="checkbox" checked={allowUnval} onChange={(e) => setAllowUnval(e.target.checked)} /> Incluir questões não validadas (simulado fica parcial)</label>
      </div>
      <p className="small">
        Resultado: <Badge tone={plan.kind === 'oficial' ? 'ok' : 'warn'}>{plan.kind === 'oficial' ? 'matriz oficial FURB/IMA' : 'simulado parcial'}</Badge> · {plan.questionIds.length} questões · {duration} min
        {plan.kind !== 'oficial' && <span className="muted"> — {plan.shortages.length ? 'faltam questões em alguns blocos' : plan.usedUnvalidated ? 'contém questões não validadas' : scale < 1 ? 'tamanho reduzido' : ''}</span>}
      </p>
      {err && <Notice tone="bad">{err}</Notice>}
      <div className="row gap end">
        <button className="primary" disabled={!plan.questionIds.length} onClick={async () => {
          try {
            const m = await createMock(db, { title: plan.kind === 'oficial' ? 'Simulado — matriz oficial' : `Simulado parcial (${plan.questionIds.length} q.)`, mode, kind: plan.kind, questionIds: plan.questionIds, durationMinutes: duration });
            onCreated(m.id);
          } catch (e) { setErr((e as Error).message); }
        }}>Iniciar simulado</button>
      </div>
      {!plan.questionIds.length && <Notice tone="info">Sem estoque suficiente. Valide questões no banco ou marque “incluir não validadas” para um treino parcial.</Notice>}
    </Card>
  );
}

function Runner({ mock, subjects, topics, onExit }: { mock: Mock; subjects: Subject[]; topics: Topic[]; onExit: () => void }) {
  const qs = useLive(async () => (await db.questions.bulkGet(mock.questionIds)).filter(Boolean) as Question[], [mock.id]);
  const now = useNow(1000);
  const [confirm, setConfirm] = useState(false);
  const finished = !!mock.submittedAt;
  const remaining = mock.deadline ? (new Date(mock.deadline).getTime() - now.getTime()) / 1000 : null;
  useEffect(() => {
    if (!finished && remaining !== null && remaining <= 0) void submitMock(db, mock.id);
  }, [finished, remaining, mock.id]);
  if (!qs) return <Loading />;
  const i = Math.min(mock.current, qs.length - 1);
  const q = qs[i];
  const answers = mock.answers;
  const blanks = qs.filter((x) => answers[x.id] === undefined || answers[x.id] === null).length;
  const go = (n: number) => saveMockState(db, mock.id, { current: Math.max(0, Math.min(qs.length - 1, n)) });

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>{mock.title}</h1>
          <p className="muted">{mock.mode === 'prova' ? 'Modo prova' : 'Modo treino'} · edital {mock.editalVersion} · <Badge tone={mock.kind === 'oficial' ? 'ok' : 'warn'}>{mock.kind === 'oficial' ? 'matriz oficial' : 'parcial'}</Badge></p>
        </div>
        <div className="row gap">
          {!finished && <span className="clock" aria-label="Tempo">{remaining !== null ? `⏳ ${fmtClock(remaining)}` : `⏱ ${fmtClock((now.getTime() - new Date(mock.startedAt).getTime()) / 1000)}`}</span>}
          <button onClick={onExit}>Voltar à lista</button>
          {!finished && <button className="primary" onClick={() => setConfirm(true)}>Entregar</button>}
        </div>
      </div>
      {finished && mock.result && <Result mock={mock} subjects={subjects} />}
      <div className="grid two">
        <Card title={`Questão ${i + 1} de ${qs.length}`}>
          <QuestionView q={q} selected={answers[q.id] ?? null} revealed={finished} topics={topics}
            onSelect={finished ? undefined : (v) => saveMockState(db, mock.id, { answers: { ...answers, [q.id]: answers[q.id] === v ? null : v } })} />
          <div className="row gap" style={{ marginTop: 12 }}>
            <button disabled={i === 0} onClick={() => go(i - 1)}>← Anterior</button>
            {!finished && <button onClick={() => saveMockState(db, mock.id, { doubts: mock.doubts.includes(q.id) ? mock.doubts.filter((d) => d !== q.id) : [...mock.doubts, q.id] })}>{mock.doubts.includes(q.id) ? 'Remover dúvida' : 'Marcar dúvida'}</button>}
            <button disabled={i === qs.length - 1} onClick={() => go(i + 1)}>Próxima →</button>
          </div>
        </Card>
        <Card title="Navegação">
          <div className="qnav">
            {qs.map((x, n) => {
              const a = answers[x.id];
              const cls = [a !== undefined && a !== null && 'ans', mock.doubts.includes(x.id) && 'dbt', n === i && 'cur'].filter(Boolean).join(' ');
              const mark = finished ? (x.annulled || a === x.correctOption ? '✓' : '✗') : a !== undefined && a !== null ? LETTERS[a] : '';
              return <button key={x.id} className={`small ${cls}`} onClick={() => go(n)} aria-label={`Questão ${n + 1}`}>{n + 1}{mark && <sup>{mark}</sup>}</button>;
            })}
          </div>
          <p className="muted small">Preenchido = respondida · borda amarela = dúvida. As respostas são salvas a cada clique; você pode fechar e voltar.</p>
          {!finished && <p className="small">{qs.length - blanks} respondidas · {blanks} em branco · {mock.doubts.length} dúvidas</p>}
        </Card>
      </div>
      <Modal open={confirm} title="Entregar simulado?" onClose={() => setConfirm(false)} footer={<><button onClick={() => setConfirm(false)}>Continuar resolvendo</button><button className="primary" onClick={async () => { await submitMock(db, mock.id); setConfirm(false); }}>Entregar e corrigir</button></>}>
        <p>{blanks} questão(ões) em branco e {mock.doubts.length} marcada(s) com dúvida. Depois de entregar não é possível alterar respostas.</p>
      </Modal>
      {finished && <ConfirmButton className="small danger" label="Excluir este simulado" message="Excluir o simulado? As respostas registradas continuam no histórico de questões." onConfirm={async () => { await db.mocks.delete(mock.id); onExit(); }} />}
    </div>
  );
}

function Result({ mock, subjects }: { mock: Mock; subjects: Subject[] }) {
  const r = mock.result!;
  const name = (id: string) => subjects.find((s) => s.id === id)?.name ?? id;
  return (
    <Card title={`Resultado: ${r.correct} de ${r.total} (${r.total ? Math.round((r.correct / r.total) * 100) : 0}%) · ${r.points.toFixed(2).replace('.', ',')} pontos`}>
      <div className="table-wrap"><table>
        <thead><tr><th>Bloco</th><th>Questões</th><th>Respondidas</th><th>Acertos</th><th>Em branco</th><th>Anuladas</th></tr></thead>
        <tbody>{r.blocks.map((b) => <tr key={b.subjectId}><td>{name(b.subjectId)}</td><td>{b.total}</td><td>{b.answered}</td><td>{b.correct}</td><td>{b.blank}</td><td>{b.annulled}</td></tr>)}</tbody>
      </table></div>
      {r.officialCriteriaApplied && r.minimums ? (
        <div className="stack" style={{ marginTop: 10 }}>
          {r.minimums.map((m) => <Notice key={m.module} tone={m.passed ? 'ok' : 'bad'}>{m.label}: {m.got} de {m.total} — mínimo {m.required} (50%, item 7.3.1) → {m.passed ? 'atingido' : 'NÃO atingido (eliminaria)'}</Notice>)}
          <p className="muted small">Anuladas contam como corretas (item 17.7). Isto não prevê nota de corte nem aprovação.</p>
        </div>
      ) : (
        <Notice tone="warn">Critérios eliminatórios oficiais não aplicados: simulado parcial{r.unvalidatedCount ? ` com ${r.unvalidatedCount} questão(ões) não validada(s)` : ''}. Use como treino.</Notice>
      )}
    </Card>
  );
}
