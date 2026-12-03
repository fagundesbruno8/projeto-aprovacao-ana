import { TYPE_LABEL } from '../components/TaskCard';
import { GuideChecklist, guideItems } from './Study';
import type { StudyTask } from '../domain/types';
import { Badge, Card, Empty, Loading, Progress } from '../components/ui';
import { addDays, diffDays, fmtDate, fmtMinutes } from '../domain/dates';
import { evaluateMastery } from '../domain/mastery';
import { PHASE_LABEL, phaseOf } from '../domain/planner';
import { accuracySplit, pct } from '../domain/stats';
import { useLive, useToday } from '../hooks';
import { db } from '../storage/db';
import { EDITAL } from '../storage/seed';

export default function Dashboard() {
  const today = useToday();
  const data = useLive(async () => {
    const [settings, tasks, topics, subjects, reviews, flashcards, attempts, questions, mocks] = await Promise.all([
      db.settings.get('main'), db.tasks.toArray(), db.topics.toArray(), db.subjects.toArray(), db.reviews.toArray(),
      db.flashcards.toArray(), db.attempts.toArray(), db.questions.toArray(), db.mocks.toArray(),
    ]);
    return { settings: settings!, tasks, topics, subjects, reviews, flashcards, attempts, questions, mocks };
  }, [today]);
  if (!data) return <Loading />;
  const { settings, tasks, topics, subjects, reviews, flashcards, attempts, questions, mocks } = data;

  const daysLeft = diffDays(today, settings.examDate);
  const todayTasks = tasks.filter((t) => t.date === today).sort((a, b) => a.createdAt.localeCompare(b.createdAt));
  const plannedToday = todayTasks.reduce((a, t) => a + t.plannedMinutes, 0);
  const doneToday = todayTasks.reduce((a, t) => a + t.actualMinutes, 0);
  const dueReviews = reviews.filter((r) => r.status === 'pending' && r.dueDate <= today);
  const overdueReviews = dueReviews.filter((r) => r.dueDate < today);
  const dueCards = flashcards.filter((f) => f.dueDate <= today && f.dueDate < settings.examDate);
  const roots = topics.filter((t) => !t.parentId && t.validation === 'validated');
  const covered = roots.filter((t) => ['estudado', 'em_revisao', 'dominado'].includes(t.status)).length;
  const markedDominated = roots.filter((t) => t.status === 'dominado').length;
  const qById = new Map(questions.map((q) => [q.id, q]));
  const cfg = { minQuestions: settings.masteryMinQuestions, minAccuracy: settings.masteryMinAccuracy, recentReviewDays: settings.masteryRecentReviewDays };
  const proven = roots.filter((t) => evaluateMastery(t.id, today, cfg, attempts, qById, reviews, tasks).mastered).length;
  const weekAgo = addDays(today, -6);
  const past = tasks.filter((t) => t.date <= today);
  const week = past.filter((t) => t.date >= weekAgo);
  const sum = (ts: typeof tasks, k: 'plannedMinutes' | 'actualMinutes') => ts.reduce((a, t) => a + t[k], 0);
  const finishedMocks = mocks.filter((m) => m.result).sort((a, b) => a.startedAt.localeCompare(b.startedAt));
  const nextEvents = EDITAL.official.timeline.filter((e) => e.date >= today).slice(0, 3);
  const phase = today < settings.startDate ? null : today >= settings.examDate ? null : phaseOf(today, settings);

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>{daysLeft > 0 ? `Faltam ${daysLeft} dias` : daysLeft === 0 ? 'Hoje é a prova' : 'Prova realizada'}</h1>
          <p className="muted">
            Prova em {fmtDate(settings.examDate, true)} · {phase ? PHASE_LABEL[phase] : today < settings.startDate ? `plano começa em ${fmtDate(settings.startDate)}` : 'período de estudo encerrado'}
          </p>
        </div>
      </div>

      <div className="grid two">
        <Card title="O que estudo hoje" actions={<a href="#/agenda">Agenda completa →</a>}>
          <p className="muted small">
            {todayTasks.length ? <>Planejado: <b>{fmtMinutes(plannedToday)}</b> · feito: <b>{fmtMinutes(doneToday)}</b></> : null}
          </p>
          <div className="stack">
            {todayTasks.length === 0 && (
              <Empty title="Nenhuma tarefa para hoje">
                {settings.blockedDates.includes(today) ? 'Dia bloqueado para descanso.' : today < settings.startDate ? 'O plano ainda não começou.' : <>Dia sem orçamento ou plano não gerado. <a href="#/agenda">Gerar/replanejar</a>.</>}
              </Empty>
            )}
            {todayTasks.map((t, i) => <DayTask key={t.id} task={t} n={i + 1} />)}
          </div>
        </Card>

        <div className="stack">
          <Card title="O que revisar" actions={<a href="#/revisao">Abrir revisão →</a>}>
            <div className="grid three">
              <div><div className="kpi">{dueReviews.length}</div><div className="kpi-label">revisões para hoje{overdueReviews.length ? ` (${overdueReviews.length} vencidas)` : ''}</div></div>
              <div><div className="kpi">{dueCards.length}</div><div className="kpi-label">flashcards no dia</div></div>
            </div>
          </Card>
          <Card title="Próximas datas do edital">
            {nextEvents.map((e) => (
              <div key={e.date + e.event} className="row between gap small">
                <span>{e.event}</span><Badge tone={diffDays(today, e.date) <= 7 ? 'warn' : 'neutral'}>{fmtDate(e.date)}</Badge>
              </div>
            ))}
          </Card>
        </div>
      </div>

      <Card title="Como estou evoluindo">
        <div className="grid three">
          <div>
            <div className="kpi">{covered}/{roots.length}</div>
            <div className="kpi-label">tópicos do edital estudados (cobertura)</div>
            <Progress value={covered} max={roots.length} label="Cobertura do edital" />
          </div>
          <div>
            <div className="kpi">{proven}</div>
            <div className="kpi-label">tópicos com domínio comprovado pelos critérios · {markedDominated} marcados manualmente no Kanban</div>
          </div>
          <div>
            <div className="kpi">{fmtMinutes(sum(week, 'actualMinutes'))}</div>
            <div className="kpi-label">estudados nos últimos 7 dias, de {fmtMinutes(sum(week, 'plannedMinutes'))} planejados · total {fmtMinutes(sum(past, 'actualMinutes'))}</div>
          </div>
        </div>
        <h3>Acertos por disciplina</h3>
        <div className="table-wrap">
          <table>
            <thead><tr><th>Disciplina</th><th>Questões validadas</th><th>Não validadas (à parte)</th><th>Meta</th></tr></thead>
            <tbody>
              {subjects.map((s) => {
                const a = accuracySplit(attempts, qById, (q) => q.subjectId === s.id);
                return (
                  <tr key={s.id}>
                    <td>{s.name}</td>
                    <td>{a.valid.answered ? <><b>{pct(a.valid.ratio)}</b> <span className="muted">({a.valid.correct}/{a.valid.answered}{a.valid.unanswered ? `, ${a.valid.unanswered} em branco` : ''})</span>{a.valid.answered < 10 && <> <Badge tone="warn">amostra insuficiente</Badge></>}</> : <span className="muted">sem respostas</span>}</td>
                    <td>{a.unvalidated.answered ? <span className="muted">{pct(a.unvalidated.ratio)} ({a.unvalidated.correct}/{a.unvalidated.answered})</span> : <span className="muted">—</span>}</td>
                    <td className="muted">{settings.goalPct}%</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
        <p className="muted small">A métrica principal usa só questões validadas e não anuladas. Questões inéditas de IA ficam à parte até você validá-las.</p>
        <h3>Simulados</h3>
        {finishedMocks.length === 0 ? <p className="muted small">Nenhum simulado entregue ainda.</p> : (
          <div className="table-wrap"><table>
            <thead><tr><th>Data</th><th>Simulado</th><th>Tipo</th><th>Acertos</th></tr></thead>
            <tbody>{finishedMocks.slice(-6).map((m) => (
              <tr key={m.id}><td>{fmtDate(m.startedAt.slice(0, 10))}</td><td>{m.title}</td><td><Badge tone={m.kind === 'oficial' ? 'ok' : 'warn'}>{m.kind === 'oficial' ? 'matriz oficial' : 'parcial'}</Badge></td><td>{m.result!.correct}/{m.result!.total} ({pct(m.result!.total ? m.result!.correct / m.result!.total : null)})</td></tr>
            ))}</tbody>
          </table></div>
        )}
      </Card>
    </div>
  );
}

function DayTask({ task, n }: { task: StudyTask; n: number }) {
  const items = guideItems(task);
  const done = items.filter((i) => task.checklist?.[i.key]).length;
  const closed = task.status === 'done' || task.status === 'skipped' || task.status === 'missed';
  return (
    <article className={`task ${task.status}`}>
      <div className="task-h">
        <div>
          <div className="row gap"><Badge tone="info">{n}. {TYPE_LABEL[task.type]}</Badge>{closed && <Badge tone={task.status === 'done' ? 'ok' : 'warn'}>{task.status === 'done' ? 'concluída' : 'encerrada'}</Badge>}</div>
          <strong>{task.title}</strong>
        </div>
        <div style={{ textAlign: 'right' }}>
          <b>{fmtMinutes(task.plannedMinutes)}</b>
          {items.length > 0 && <div className="small muted">{done}/{items.length} passos</div>}
        </div>
      </div>
      {items.length > 0 ? <GuideChecklist task={task} /> : <div className="small">{task.objective}</div>}
      {task.type === 'simulado' ? <a className="btn primary" href="#/simulados">Fazer o simulado →</a>
        : <a className={`btn ${closed ? '' : 'primary'}`} href={`#/estudar/${task.id}`}>{closed ? 'Rever roteiro' : task.status === 'in_progress' ? 'Continuar →' : 'Começar →'}</a>}
    </article>
  );
}
