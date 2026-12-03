import { useEffect, useState } from 'react';
import AISettings from '../components/AISettings';
import { Badge, Card, Loading, Notice } from '../components/ui';
import { holidayPresets, totals } from '../domain/availability';
import { WEEKDAY_LONG, fmtDate, fmtMinutes, isValidISODate } from '../domain/dates';
import type { Settings } from '../domain/types';
import { useLive, useToday } from '../hooks';
import { generatePlan, saveSettings } from '../storage/actions';
import { db } from '../storage/db';
import { EDITAL } from '../storage/seed';

export default function SettingsPage({ onboarding = false, onDone }: { onboarding?: boolean; onDone?: () => void }) {
  const stored = useLive(() => db.settings.get('main'));
  const subjects = useLive(() => db.subjects.toArray());
  const today = useToday();
  const [s, setS] = useState<Settings | null>(null);
  const [newBlock, setNewBlock] = useState('');
  const [msg, setMsg] = useState<{ tone: 'ok' | 'bad' | 'warn'; text: string } | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    if (stored && !s) setS(stored);
  }, [stored, s]);
  if (!s || !subjects) return <Loading />;

  const set = <K extends keyof Settings>(k: K, v: Settings[K]) => setS({ ...s, [k]: v });
  const t = totals(s);
  const distSum = subjects.reduce((a, x) => a + (s.distribution[x.id] ?? 0), 0);
  const examYear = Number(s.examDate.slice(0, 4));

  const errors: string[] = [];
  if (!isValidISODate(s.examDate) || !isValidISODate(s.startDate)) errors.push('Datas inválidas.');
  else if (s.examDate <= s.startDate) errors.push('A data da prova deve ser depois do início.');
  if (s.weekdayMinutes.some((m) => m < 0 || m > 600)) errors.push('Minutos por dia devem ficar entre 0 e 600.');
  if (s.sessionMin < 10 || s.sessionMin > s.sessionMax) errors.push('Sessão mínima deve ser ≥ 10 e ≤ máxima.');
  if (distSum <= 0) errors.push('A distribuição precisa ter ao menos uma disciplina com peso.');

  const save = async (replan: boolean) => {
    if (errors.length) return;
    setBusy(true);
    try {
      await saveSettings(db, { ...s, onboarded: true });
      if (onboarding || replan) {
        const r = await generatePlan(db, today, onboarding ? 'plano inicial' : 'replanejamento após mudar configurações');
        setMsg({ tone: r.uncovered.length ? 'warn' : 'ok', text: `Plano gerado: ${r.created} tarefas.${r.uncovered.length ? ` ${r.uncovered.length} tópico(s) não couberam na primeira cobertura — veja a Agenda.` : ''}` });
      } else setMsg({ tone: 'ok', text: 'Configurações salvas.' });
      onDone?.();
    } catch (e) {
      setMsg({ tone: 'bad', text: (e as Error).message });
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>{onboarding ? 'Bem-vinda, Ana — vamos configurar seu plano' : 'Configurações'}</h1>
          <p className="muted">
            Analista Administrativo · IMA/SC · FURB · Edital 001/2026. Tudo pode ser alterado depois; o replanejamento só mexe no futuro.
          </p>
        </div>
      </div>
      {onboarding && (
        <Notice tone="warn">
          <b>Inscrições até 14/12/2026</b> e pagamento até 15/12/2026 (Anexo I do edital). Confira em Documentação depois de configurar.
        </Notice>
      )}

      <Card title="Datas e disponibilidade">
        <div className="fields">
          <label className="field">Início do plano<input type="date" value={s.startDate} onChange={(e) => set('startDate', e.target.value)} /></label>
          <label className="field">Data da prova<input type="date" value={s.examDate} onChange={(e) => set('examDate', e.target.value)} />
            <small className="muted">Edital: {fmtDate(EDITAL.official.exam.date)} (item 7.7)</small></label>
        </div>
        <h3>Minutos por dia da semana</h3>
        <div className="fields">
          {[1, 2, 3, 4, 5, 6, 0].map((d) => (
            <label key={d} className="field">{WEEKDAY_LONG[d]}
              <input type="number" min={0} max={600} step={5} value={s.weekdayMinutes[d]}
                onChange={(e) => { const w = [...s.weekdayMinutes]; w[d] = Number(e.target.value); set('weekdayMinutes', w); }} />
            </label>
          ))}
        </div>
        <p className="muted small">
          Período: {t.days} dias ({t.activeDays} com estudo) · <b>{fmtMinutes(t.grossMinutes)}</b> brutos
          {s.breakMinutes ? <> · {fmtMinutes(t.netMinutes)} líquidos (descontando pausas)</> : null}. O dia da prova nunca recebe estudo.
        </p>
      </Card>

      <Card title="Dias bloqueados">
        <p className="muted small">Nada é bloqueado automaticamente. Use os atalhos só se for o seu caso.</p>
        <div className="row gap">
          {holidayPresets(examYear).filter((p) => p.dates.length).map((p) => (
            <button key={p.label} className="small" onClick={() => set('blockedDates', [...new Set([...s.blockedDates, ...p.dates])].sort())}>+ {p.label}</button>
          ))}
          <input type="date" value={newBlock} onChange={(e) => setNewBlock(e.target.value)} aria-label="Data para bloquear" />
          <button className="small" disabled={!isValidISODate(newBlock)} onClick={() => { set('blockedDates', [...new Set([...s.blockedDates, newBlock])].sort()); setNewBlock(''); }}>Bloquear data</button>
        </div>
        <div className="pill-list" style={{ marginTop: 10 }}>
          {s.blockedDates.length === 0 && <span className="muted small">Nenhum dia bloqueado.</span>}
          {s.blockedDates.map((d) => (
            <span key={d} className="badge">{fmtDate(d, true)} <button className="link" aria-label={`Desbloquear ${fmtDate(d)}`} onClick={() => set('blockedDates', s.blockedDates.filter((x) => x !== d))}>×</button></span>
          ))}
        </div>
      </Card>

      <Card title="Sessões e metas">
        <div className="fields">
          <label className="field">Sessão mínima (min)<input type="number" min={10} max={120} step={5} value={s.sessionMin} onChange={(e) => set('sessionMin', Number(e.target.value))} /></label>
          <label className="field">Sessão máxima (min)<input type="number" min={10} max={180} step={5} value={s.sessionMax} onChange={(e) => set('sessionMax', Number(e.target.value))} /></label>
          <label className="field">Pausa entre sessões (min)<input type="number" min={0} max={30} value={s.breakMinutes} onChange={(e) => set('breakMinutes', Number(e.target.value))} /></label>
          <label className="field">Meta de acertos (%)<input type="number" min={50} max={100} value={s.goalPct} onChange={(e) => set('goalPct', Number(e.target.value))} />
            <small className="muted">Aspiracional — não é garantia nem nota de corte.</small></label>
          <label className="field">Tema
            <select value={s.theme} onChange={(e) => set('theme', e.target.value as Settings['theme'])}>
              <option value="auto">Automático</option><option value="light">Claro</option><option value="dark">Escuro</option>
            </select></label>
        </div>
      </Card>

      <Card title="Distribuição de tempo entre disciplinas">
        <p className="muted small">Padrão do plano: 60% específicas, 15% legislação ambiental, 10% português, 7,5% raciocínio lógico, 7,5% administração pública. Os valores são normalizados (soma atual: {distSum.toLocaleString('pt-BR')}).</p>
        <div className="table-wrap">
          <table>
            <thead><tr><th>Disciplina</th><th>Peso oficial</th><th>% do tempo</th><th>Autoavaliação inicial</th></tr></thead>
            <tbody>
              {subjects.map((x) => (
                <tr key={x.id}>
                  <td>{x.name}</td>
                  <td>{x.officialQuestions} questões ({Math.round(x.officialWeight * 100)}%)</td>
                  <td><input type="number" min={0} max={100} step={0.5} value={s.distribution[x.id] ?? 0} aria-label={`Percentual de ${x.name}`}
                    onChange={(e) => set('distribution', { ...s.distribution, [x.id]: Number(e.target.value) })} style={{ width: 90 }} /></td>
                  <td>
                    <select value={s.selfAssessment[x.id] ?? ''} aria-label={`Autoavaliação de ${x.name}`}
                      onChange={(e) => set('selfAssessment', { ...s.selfAssessment, [x.id]: e.target.value ? Number(e.target.value) : null })}>
                      <option value="">— sem autoavaliação —</option>
                      {[1, 2, 3, 4, 5].map((n) => <option key={n} value={n}>{n} — {['nada', 'pouco', 'razoável', 'bom', 'muito bom'][n - 1]}</option>)}
                    </select>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="muted small"><Badge tone="warn">autoavaliação</Badge> é usada só enquanto não houver questões validadas suficientes; nunca é tratada como desempenho medido.</p>
      </Card>

      <Card title="Critérios de domínio e revisão">
        <div className="fields">
          <label className="field">Mínimo de questões válidas distintas<input type="number" min={3} max={50} value={s.masteryMinQuestions} onChange={(e) => set('masteryMinQuestions', Number(e.target.value))} /></label>
          <label className="field">Acerto mínimo (%)<input type="number" min={50} max={100} value={Math.round(s.masteryMinAccuracy * 100)} onChange={(e) => set('masteryMinAccuracy', Number(e.target.value) / 100)} /></label>
          <label className="field">Revisão recente (dias)<input type="number" min={1} max={60} value={s.masteryRecentReviewDays} onChange={(e) => set('masteryRecentReviewDays', Number(e.target.value))} /></label>
          <label className="field">Intervalos de revisão (dias)
            <input value={s.reviewIntervals.join(', ')} onChange={(e) => {
              const v = e.target.value.split(/[,; ]+/).map(Number).filter((n) => n > 0);
              if (v.length) set('reviewIntervals', v.sort((a, b) => a - b));
            }} /></label>
        </div>
      </Card>

      {!onboarding && <div id="ia"><AISettings /></div>}

      {errors.map((e) => <Notice key={e} tone="bad">{e}</Notice>)}
      {msg && <Notice tone={msg.tone}>{msg.text}</Notice>}
      <div className="row gap end">
        {onboarding ? (
          <button className="primary" disabled={busy || errors.length > 0} onClick={() => save(true)}>Salvar e gerar meu plano</button>
        ) : (
          <>
            <button disabled={busy || errors.length > 0} onClick={() => save(false)}>Salvar</button>
            <button className="primary" disabled={busy || errors.length > 0} onClick={() => save(true)}>Salvar e replanejar o futuro</button>
          </>
        )}
      </div>
    </div>
  );
}
