import { useState } from 'react';
import { Badge, Card, Loading, Notice } from '../components/ui';
import { diffDays, fmtDate } from '../domain/dates';
import type { ChecklistItem } from '../domain/types';
import { useLive, useToday } from '../hooks';
import { audit } from '../storage/actions';
import { db, uid } from '../storage/db';
import { EDITAL } from '../storage/seed';

const CAT: Record<ChecklistItem['category'], string> = { inscricao: 'Inscrição', prova: 'Dia da prova', titulos: 'Prova de títulos', pos_prova: 'Depois da prova' };

export default function Docs() {
  const today = useToday();
  const items = useLive(() => db.checklist.orderBy('order').toArray());
  const [label, setLabel] = useState('');
  if (!items) return <Loading />;
  const t = EDITAL.official.titles;
  const toggle = async (i: ChecklistItem) => {
    await db.checklist.update(i.id, { done: !i.done });
    await audit(db, 'checklist', i.id, i.done ? 'reaberto' : 'concluído', i.label);
  };
  const pending = items.filter((i) => !i.done && i.dueDate && i.dueDate < today);
  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Documentação e títulos</h1>
          <p className="muted">Datas tiradas do edital (Anexo I e itens citados). Não guarde CPF nem cópias de documentos aqui — o app registra só se cada item está pronto.</p>
        </div>
      </div>
      {pending.length > 0 && <Notice tone="bad">Pendência(s) com data vencida: {pending.map((p) => p.label).join('; ')}.</Notice>}
      <div className="grid two">
        {(Object.keys(CAT) as ChecklistItem['category'][]).map((c) => (
          <Card key={c} title={CAT[c]}>
            {items.filter((i) => i.category === c).map((i) => {
              const d = i.dueDate ? diffDays(today, i.dueDate) : null;
              return (
                <div key={i.id} className="row gap" style={{ alignItems: 'flex-start', padding: '6px 0', borderBottom: '1px solid var(--line)' }}>
                  <input type="checkbox" checked={i.done} onChange={() => toggle(i)} aria-label={i.label} id={`ck-${i.id}`} style={{ marginTop: 4 }} />
                  <div style={{ flex: 1 }}>
                    <label htmlFor={`ck-${i.id}`} style={{ textDecoration: i.done ? 'line-through' : undefined }}>{i.label}</label>
                    <div className="muted small">{i.ref}</div>
                    <input className="small" placeholder="Observação (sem dados sensíveis)" defaultValue={i.note} onBlur={(e) => db.checklist.update(i.id, { note: e.target.value })} style={{ width: '100%', marginTop: 4 }} aria-label="Observação" />
                  </div>
                  {i.dueDate && <Badge tone={i.done ? 'ok' : d! < 0 ? 'bad' : d! <= 7 ? 'warn' : 'neutral'}>{fmtDate(i.dueDate)}</Badge>}
                </div>
              );
            })}
            {c === 'inscricao' && (
              <div className="row gap" style={{ marginTop: 8 }}>
                <input placeholder="Novo item" value={label} onChange={(e) => setLabel(e.target.value)} aria-label="Novo item" />
                <button disabled={!label.trim()} onClick={async () => { await db.checklist.put({ id: uid(), label: label.trim(), category: 'inscricao', dueDate: null, ref: 'item próprio', done: false, note: '', order: items.length }); setLabel(''); }}>Adicionar</button>
              </div>
            )}
          </Card>
        ))}
      </div>
      <Card title="Prova de títulos — critérios oficiais (sem pontuação garantida)">
        <div className="table-wrap"><table>
          <thead><tr><th>Título</th><th>Valor</th><th>Máximo</th></tr></thead>
          <tbody>{t.items.map((x) => <tr key={x.title}><td>{x.title}</td><td>{x.value.toLocaleString('pt-BR')}{'per' in x ? ` por ${x.per}` : ''}</td><td>{x.max.toLocaleString('pt-BR')}</td></tr>)}</tbody>
        </table></div>
        <p className="small">Total máximo: {t.max} pontos · envio de {fmtDate(t.submission.from.slice(0, 10))} 08h a {fmtDate(t.submission.to.slice(0, 10))} 23h59 · {t.ref}.</p>
        <p className="small"><b>Áreas pontuáveis (grupo ANA):</b> {t.areasANA}</p>
        <Notice tone="warn">
          <b>{t.condition}</b><br />
          Pontos a confirmar, sem presumir: (1) se a pós em RH é aceita como da área (ex.: Ciências Sociais Aplicadas) e com relação direta às atribuições do Anexo III — se o nome do curso não deixar claro, anexe o histórico (item 14.3.1.1); (2) se o cargo atual exige nível superior e se a declaração descreve atividades de nível superior relacionadas às atribuições do Analista Administrativo. A pontuação só é definida pela banca.
        </Notice>
        <p className="muted small">Se tudo fosse aceito, o teto teórico seria 0,60 (pós) + até 2,40 (experiência, 0,6 por ano completo). Isso é um limite, não uma estimativa.</p>
      </Card>
    </div>
  );
}
