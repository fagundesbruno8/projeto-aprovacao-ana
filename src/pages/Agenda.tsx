import { useState } from 'react';
import TaskCard from '../components/TaskCard';
import { Badge, Card, Empty, Loading, Modal, Notice } from '../components/ui';
import { dayBudget } from '../domain/availability';
import { addDays, fmtDate, fmtMinutes, weekday } from '../domain/dates';
import type { StudyTask } from '../domain/types';
import { useLive, useToday } from '../hooks';
import { type PlanSummary, generatePlan, logManual, saveSettings } from '../storage/actions';
import { db } from '../storage/db';

const MONTHS = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];

export default function Agenda() {
  const today = useToday();
  const [sel, setSel] = useState(today);
  const [month, setMonth] = useState(today.slice(0, 7));
  const [summary, setSummary] = useState<PlanSummary | null>(null);
  const [busy, setBusy] = useState(false);
  const [manualOpen, setManualOpen] = useState(false);
  const [manual, setManual] = useState({ date: today, minutes: 30, title: '', topicId: '', type: 'estudo' as StudyTask['type'] });
  const [err, setErr] = useState<string | null>(null);
  const settings = useLive(() => db.settings.get('main'));
  const tasks = useLive(() => db.tasks.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const lastPlan = useLive(() => db.meta.get('lastPlan'));
  if (!settings || !tasks || !topics) return <Loading />;

  const byDate = new Map<string, StudyTask[]>();
  for (const t of tasks) byDate.set(t.date, [...(byDate.get(t.date) ?? []), t]);
  const load = (d: string) => (byDate.get(d) ?? []).filter((t) => t.status !== 'missed' && t.status !== 'skipped').reduce((a, t) => a + t.plannedMinutes, 0);

  const first = `${month}-01`;
  const lead = (weekday(first) + 6) % 7;
  const cells: (string | null)[] = Array(lead).fill(null);
  for (let d = first; d.startsWith(month); d = addDays(d, 1)) cells.push(d);
  const shiftMonth = (n: number) => {
    const [y, m] = month.split('-').map(Number);
    const dt = new Date(Date.UTC(y, m - 1 + n, 1));
    setMonth(dt.toISOString().slice(0, 7));
  };

  const dayTasks = (byDate.get(sel) ?? []).sort((a, b) => a.createdAt.localeCompare(b.createdAt));
  const budget = dayBudget(sel, settings);
  const blocked = settings.blockedDates.includes(sel);
  const last14 = tasks.filter((t) => t.date < today && t.date >= addDays(today, -14));
  const deficit = last14.reduce((a, t) => a + t.plannedMinutes - t.actualMinutes, 0);
  const missed = last14.filter((t) => t.status === 'missed' || (t.status === 'planned')).length;
  const uncoveredIds = ((lastPlan?.value as { uncovered?: string[] })?.uncovered ?? []);
  const uncovered = summary?.uncovered ?? topics.filter((t) => uncoveredIds.includes(t.id));

  const replan = async () => {
    setBusy(true);
    try { setSummary(await generatePlan(db, today, 'replanejamento manual')); } finally { setBusy(false); }
  };

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Agenda</h1>
          <p className="muted">Cada dia respeita sua disponibilidade. Replanejar redistribui só de hoje em diante; o que foi feito fica no histórico.</p>
        </div>
        <div className="row gap">
          <button onClick={() => { setManual({ ...manual, date: sel }); setErr(null); setManualOpen(true); }}>Registrar estudo manual</button>
          <button className="primary" disabled={busy} onClick={replan}>{busy ? 'Replanejando…' : 'Replanejar a partir de hoje'}</button>
        </div>
      </div>

      {summary && (
        <Notice tone={summary.uncovered.length ? 'warn' : 'ok'}>
          {summary.created} tarefas planejadas; {summary.missed} atrasadas registradas no histórico; {summary.removed} tarefas futuras substituídas.
          {summary.overBudgetDays.length > 0 && <> Dias acima do orçamento (ajustes manuais): {summary.overBudgetDays.map((d) => fmtDate(d)).join(', ')}.</>}
        </Notice>
      )}
      {uncovered.length > 0 && (
        <Notice tone="warn">
          <b>{uncovered.length} tópico(s) não cabem na primeira cobertura</b> com a disponibilidade atual: {uncovered.slice(0, 8).map((t) => t.title).join('; ')}{uncovered.length > 8 ? '…' : ''}.
          Aumente a disponibilidade, ajuste a distribuição em Configurações ou priorize manualmente no Edital.
        </Notice>
      )}
      {deficit > 60 && <Notice tone="info">Últimos 14 dias: {fmtMinutes(deficit)} abaixo do planejado ({missed} tarefa(s) não feitas). Não acumule — replaneje para redistribuir sem empilhar horas.</Notice>}

      <div className="grid two">
        <Card title={<span style={{ textTransform: 'capitalize' }}>{MONTHS[Number(month.slice(5)) - 1]} {month.slice(0, 4)}</span>} actions={
          <>
            <button className="small" aria-label="Mês anterior" onClick={() => shiftMonth(-1)}>‹</button>
            <button className="small" onClick={() => { setMonth(today.slice(0, 7)); setSel(today); }}>Hoje</button>
            <button className="small" aria-label="Próximo mês" onClick={() => shiftMonth(1)}>›</button>
          </>
        }>
          <div className="cal">
            {['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom'].map((w) => <div key={w} className="wd">{w}</div>)}
            {cells.map((d, i) => {
              if (!d) return <div key={i} />;
              const b = dayBudget(d, settings);
              const l = load(d);
              const cls = ['d', d === sel && 'sel', settings.blockedDates.includes(d) && 'blocked', d === settings.examDate && 'exam', d === today && 'today'].filter(Boolean).join(' ');
              return (
                <button key={d} className={cls} onClick={() => setSel(d)} aria-pressed={d === sel} aria-label={`${fmtDate(d, true)}: ${l} de ${b} minutos`}>
                  <div>{Number(d.slice(8))}</div>
                  {d === settings.examDate ? <small>PROVA</small> : b > 0 || l > 0 ? (
                    <>
                      <small className="muted">{l}/{b}</small>
                      <div className={`bar ${l > b ? 'over' : ''}`}><div style={{ width: `${Math.min(100, b ? (l / b) * 100 : 100)}%` }} /></div>
                    </>
                  ) : null}
                </button>
              );
            })}
          </div>
          <p className="muted small">Números: minutos planejados / disponíveis. Barra vermelha = acima do orçamento.</p>
        </Card>

        <Card title={fmtDate(sel, true)} actions={
          sel < settings.examDate && sel >= today && (
            <button className="small" onClick={async () => {
              const list = blocked ? settings.blockedDates.filter((d) => d !== sel) : [...settings.blockedDates, sel].sort();
              await saveSettings(db, { blockedDates: list });
              setSummary(await generatePlan(db, today, blocked ? 'dia desbloqueado' : 'dia marcado como descanso'));
            }}>{blocked ? 'Desbloquear dia' : 'Marcar como descanso'}</button>
          )
        }>
          <p className="muted small">
            {sel === settings.examDate ? 'Dia da prova — sem estudo obrigatório.' : blocked ? 'Dia bloqueado (descanso).' : `Disponível: ${fmtMinutes(budget)} · planejado: ${fmtMinutes(load(sel))}`}
            {load(sel) > budget && <> <Badge tone="bad">acima do orçamento</Badge></>}
          </p>
          <div className="stack">
            {dayTasks.length === 0 && <Empty title="Sem tarefas neste dia" />}
            {dayTasks.map((t) => <TaskCard key={t.id} task={t} />)}
          </div>
        </Card>
      </div>

      <Modal open={manualOpen} title="Registrar estudo manual" onClose={() => setManualOpen(false)} footer={
        <>
          <button onClick={() => setManualOpen(false)}>Cancelar</button>
          <button className="primary" onClick={async () => {
            try {
              await logManual(db, { ...manual, topicId: manual.topicId || null });
              setManualOpen(false);
            } catch (e) { setErr((e as Error).message); }
          }}>Registrar</button>
        </>
      }>
        <div className="fields">
          <label className="field">Data<input type="date" value={manual.date} max={today} onChange={(e) => setManual({ ...manual, date: e.target.value })} /></label>
          <label className="field">Minutos<input type="number" min={1} max={600} value={manual.minutes} onChange={(e) => setManual({ ...manual, minutes: Number(e.target.value) })} /></label>
          <label className="field">Tipo
            <select value={manual.type} onChange={(e) => setManual({ ...manual, type: e.target.value as StudyTask['type'] })}>
              <option value="estudo">Estudo</option><option value="questoes">Questões</option><option value="revisao">Revisão</option><option value="manual">Outro</option>
            </select></label>
        </div>
        <label className="field">Tópico (opcional)
          <select value={manual.topicId} onChange={(e) => setManual({ ...manual, topicId: e.target.value })}>
            <option value="">— nenhum —</option>
            {topics.map((t) => <option key={t.id} value={t.id}>{t.id} · {t.title}</option>)}
          </select></label>
        <label className="field">Descrição<input value={manual.title} onChange={(e) => setManual({ ...manual, title: e.target.value })} placeholder="Ex.: leitura da Lei 9.784" /></label>
        {err && <Notice tone="bad">{err}</Notice>}
      </Modal>
    </div>
  );
}
