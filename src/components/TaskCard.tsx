import { useState } from 'react';
import { addDays, fmtDate, fmtMinutes } from '../domain/dates';
import { PHASE_LABEL } from '../domain/planner';
import { elapsed, fmtClock } from '../domain/timer';
import type { StudyTask } from '../domain/types';
import { useLive, useNow } from '../hooks';
import { completeTask, pauseTask, rescheduleTask, startTask } from '../storage/actions';
import { db } from '../storage/db';
import { Badge, Modal, Notice } from './ui';

export const TYPE_LABEL: Record<StudyTask['type'], string> = {
  organizacao: 'Organização', diagnostico: 'Diagnóstico', estudo: 'Estudo', questoes: 'Questões', revisao: 'Revisão',
  erros: 'Caderno de erros', simulado: 'Simulado', manual: 'Registro manual',
};
const STATUS: Record<StudyTask['status'], [string, 'ok' | 'warn' | 'bad' | 'info' | 'neutral']> = {
  planned: ['planejada', 'neutral'], in_progress: ['em andamento', 'info'], done: ['concluída', 'ok'], skipped: ['encerrada sem critério', 'warn'], missed: ['atrasada (histórico)', 'bad'],
};

function linkFor(t: StudyTask): [string, string] | null {
  if (t.type === 'estudo' && t.topicId) return [`#/biblioteca/${t.topicId}`, 'Abrir material do tópico'];
  if ((t.type === 'questoes' || t.type === 'diagnostico') && (t.topicId || t.subjectId)) return [`#/questoes/${t.topicId ?? 's:' + t.subjectId}`, 'Abrir questões'];
  if (t.type === 'erros' || t.type === 'revisao') return ['#/revisao', 'Abrir revisão'];
  if (t.type === 'simulado') return ['#/simulados', 'Abrir simulados'];
  if (t.type === 'organizacao') return ['#/documentos', 'Abrir documentação'];
  return null;
}

export default function TaskCard({ task, compact = false }: { task: StudyTask; compact?: boolean }) {
  const sessions = useLive(() => db.sessions.where('taskId').equals(task.id).toArray(), [task.id]);
  const topic = useLive(async () => (task.topicId ? db.topics.get(task.topicId) : undefined), [task.topicId]);
  const settings = useLive(() => db.settings.get('main'));
  const now = useNow(1000);
  const [closing, setClosing] = useState(false);
  const [moving, setMoving] = useState(false);
  const [minutes, setMinutes] = useState<number | ''>('');
  const [date, setDate] = useState(addDays(task.date, 1));
  const [warn, setWarn] = useState<string | null>(null);
  const [err, setErr] = useState<string | null>(null);

  const secs = (sessions ?? []).reduce((a, s) => a + elapsed(s, now), 0);
  const running = (sessions ?? []).some((s) => s.running);
  const closed = task.status === 'done' || task.status === 'skipped' || task.status === 'missed';
  const link = linkFor(task);

  const finish = async (criterionMet: boolean) => {
    await completeTask(db, task.id, { criterionMet, manualMinutes: minutes === '' ? undefined : Number(minutes) });
    setClosing(false);
  };

  return (
    <article className={`task ${task.status}`} aria-label={task.title}>
      <div className="task-h">
        <div>
          <div className="row gap">
            <Badge tone="info">{TYPE_LABEL[task.type]}</Badge>
            <Badge tone={STATUS[task.status][1]}>{STATUS[task.status][0]}</Badge>
            {task.manual && <Badge>ajuste manual</Badge>}
          </div>
          <strong>{task.title}</strong>
          {!compact && topic && <div className="muted small">{topic.locator} · edital</div>}
        </div>
        <div style={{ textAlign: 'right' }}>
          <div className="clock" aria-live="off">{running || secs > 0 ? fmtClock(secs) : fmtMinutes(task.plannedMinutes)}</div>
          <small className="muted">{closed ? `${task.actualMinutes} de ${task.plannedMinutes} min` : `planejado ${task.plannedMinutes} min`}</small>
        </div>
      </div>
      {!compact && (
        <>
          <div className="small"><b>Objetivo:</b> {task.objective}</div>
          <div className="small"><b>Concluída quando:</b> {task.criterion}</div>
          {task.reason && <div className="small muted"><b>Por que agora:</b> {task.reason}</div>}
          <div className="small muted">{PHASE_LABEL[task.phase]}</div>
        </>
      )}
      {!closed && (
        <div className="row gap">
          {running ? <button onClick={() => pauseTask(db, task.id)}>Pausar</button> : <button className="primary" onClick={() => startTask(db, task.id)}>{secs ? 'Retomar' : 'Iniciar'}</button>}
          <button onClick={() => { setMinutes(''); setClosing(true); }}>Concluir</button>
          <button onClick={() => { setWarn(null); setErr(null); setMoving(true); }}>Reagendar</button>
          {link && <a className="small" href={link[0]}>{link[1]} →</a>}
        </div>
      )}
      {closed && link && <a className="small" href={link[0]}>{link[1]} →</a>}

      <Modal open={closing} title="Concluir sessão" onClose={() => setClosing(false)} footer={
        <>
          <button onClick={() => setClosing(false)}>Voltar</button>
          <button onClick={() => finish(false)}>Encerrar sem cumprir</button>
          <button className="primary" onClick={() => finish(true)}>Critério cumprido</button>
        </>
      }>
        <p><b>Critério:</b> {task.criterion}</p>
        <p className="muted small">Cronômetro: {fmtClock(secs)}. Ler não equivale a dominar — o tópico só vira “Dominado” pelos critérios de desempenho.</p>
        <label className="field">Minutos reais (deixe vazio para usar o cronômetro)
          <input type="number" min={0} max={600} value={minutes} onChange={(e) => setMinutes(e.target.value === '' ? '' : Number(e.target.value))} />
        </label>
      </Modal>

      <Modal open={moving} title="Reagendar tarefa" onClose={() => setMoving(false)} footer={
        <>
          <button onClick={() => setMoving(false)}>{warn ? 'Fechar' : 'Cancelar'}</button>
          {!warn && <button className="primary" onClick={async () => {
            try { setWarn((await rescheduleTask(db, task.id, date)) ?? 'Reagendada.'); } catch (e) { setErr((e as Error).message); }
          }}>Reagendar</button>}
        </>
      }>
        <label className="field">Nova data<input type="date" value={date} max={settings ? addDays(settings.examDate, -1) : undefined} onChange={(e) => setDate(e.target.value)} /></label>
        <p className="muted small">Hoje a tarefa está em {fmtDate(task.date, true)}.</p>
        {warn && <Notice tone={warn === 'Reagendada.' ? 'ok' : 'warn'}>{warn}</Notice>}
        {err && <Notice tone="bad">{err}</Notice>}
      </Modal>
    </article>
  );
}
