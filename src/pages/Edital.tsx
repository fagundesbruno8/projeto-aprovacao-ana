import { useState } from 'react';
import { Badge, Card, Loading, Modal, Notice, Tabs, ValBadge } from '../components/ui';
import { fmtDate } from '../domain/dates';
import type { KanbanStatus, Topic } from '../domain/types';
import { useLive, useToday } from '../hooks';
import { STATUS_LABEL, STATUS_ORDER, computePriorities, masteryFor, saveSettings, setTopicStatus } from '../storage/actions';
import { db } from '../storage/db';
import { EDITAL } from '../storage/seed';

export default function Edital() {
  const [tab, setTab] = useState<'kanban' | 'arvore' | 'validacao'>('kanban');
  const [q, setQ] = useState('');
  const [subj, setSubj] = useState('');
  const [open, setOpen] = useState<Topic | null>(null);
  const subjects = useLive(() => db.subjects.toArray());
  const topics = useLive(() => db.topics.toArray());
  const sources = useLive(() => db.sources.toArray());
  if (!subjects || !topics || !sources) return <Loading />;

  const norm = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const match = (t: Topic) => (!subj || t.subjectId === subj) && (!q || norm(t.title + ' ' + t.officialText).includes(norm(q)));
  const sIdx = (id: string) => subjects.findIndex((s) => s.id === id);
  const roots = topics.filter((t) => !t.parentId).sort((a, b) => sIdx(a.subjectId) - sIdx(b.subjectId) || a.order - b.order);
  const visible = roots.filter((t) => match(t) || topics.some((c) => c.parentId === t.id && match(c)));

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Edital verticalizado</h1>
          <p className="muted">{EDITAL.editalVersion} · conferido em {fmtDate(EDITAL.checkedAt)} · {roots.length} tópicos e {topics.length - roots.length} subtópicos, todos com página do Anexo V.</p>
        </div>
      </div>
      <Tabs value={tab} onChange={setTab} items={[['kanban', 'Kanban'], ['arvore', 'Árvore do edital'], ['validacao', 'Validação e fontes']]} />
      {tab !== 'validacao' && (
        <div className="row gap">
          <input type="search" placeholder="Buscar no texto oficial…" value={q} onChange={(e) => setQ(e.target.value)} aria-label="Buscar tópicos" style={{ minWidth: 260 }} />
          <select value={subj} onChange={(e) => setSubj(e.target.value)} aria-label="Filtrar disciplina">
            <option value="">Todas as disciplinas</option>
            {subjects.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
          </select>
          <span className="muted small">{visible.length} tópico(s)</span>
        </div>
      )}
      {tab === 'kanban' && <Kanban topics={visible} subjects={subjects} onOpen={setOpen} />}
      {tab === 'arvore' && (
        <Card>
          <div className="tree">
            {subjects.map((s) => {
              const ts = visible.filter((t) => t.subjectId === s.id);
              if (!ts.length) return null;
              return (
                <details key={s.id} open={!!q || !!subj}>
                  <summary><b>{s.name}</b> <span className="muted small">· {s.officialQuestions} questões · {ts.length} tópicos</span></summary>
                  <div style={{ paddingLeft: 16 }}>
                    {ts.map((t) => (
                      <details key={t.id} open={!!q}>
                        <summary>{t.title} <Badge>{STATUS_LABEL[t.status]}</Badge> <span className="muted small">{t.locator}</span></summary>
                        <div className="official" style={{ margin: '6px 0' }}>{t.officialText}</div>
                        <ul className="small">
                          {topics.filter((c) => c.parentId === t.id).map((c) => <li key={c.id}>{c.officialText}</li>)}
                        </ul>
                        <button className="small" onClick={() => setOpen(t)}>Detalhes, vínculos e histórico</button>
                      </details>
                    ))}
                  </div>
                </details>
              );
            })}
          </div>
        </Card>
      )}
      {tab === 'validacao' && <Validation sources={sources} />}
      {open && <TopicModal topic={open} onClose={() => setOpen(null)} />}
    </div>
  );
}

function Kanban({ topics, subjects, onOpen }: { topics: Topic[]; subjects: { id: string; name: string }[]; onOpen: (t: Topic) => void }) {
  const [over, setOver] = useState<KanbanStatus | null>(null);
  const move = (id: string, status: KanbanStatus) => setTopicStatus(db, id, status);
  const short = (id: string) => subjects.find((s) => s.id === id)?.name.split(' ')[0] ?? id;
  return (
    <>
      <p className="muted small">Arraste os cartões ou, pelo teclado, foque um cartão e use ← → para mudar de coluna (Enter abre detalhes).</p>
      <div className="kanban">
        {STATUS_ORDER.map((st) => {
          const items = topics.filter((t) => t.status === st);
          return (
            <section key={st} className={`col ${over === st ? 'drop' : ''}`} aria-label={STATUS_LABEL[st]}
              onDragOver={(e) => { e.preventDefault(); setOver(st); }} onDragLeave={() => setOver(null)}
              onDrop={(e) => { e.preventDefault(); setOver(null); const id = e.dataTransfer.getData('text/plain'); if (id) move(id, st); }}>
              <h3><span>{STATUS_LABEL[st]}</span><span className="muted">{items.length}</span></h3>
              {items.map((t) => (
                <div key={t.id} className="kcard" tabIndex={0} draggable role="button"
                  aria-label={`${t.title}, ${STATUS_LABEL[st]}. Setas para mover.`}
                  onDragStart={(e) => e.dataTransfer.setData('text/plain', t.id)}
                  onClick={() => onOpen(t)}
                  onKeyDown={(e) => {
                    const i = STATUS_ORDER.indexOf(st);
                    if (e.key === 'ArrowRight' && i < 4) { e.preventDefault(); move(t.id, STATUS_ORDER[i + 1]); }
                    if (e.key === 'ArrowLeft' && i > 0) { e.preventDefault(); move(t.id, STATUS_ORDER[i - 1]); }
                    if (e.key === 'Enter') onOpen(t);
                  }}>
                  <div className="muted small">{short(t.subjectId)} · p. {t.page}</div>
                  {t.title}
                </div>
              ))}
            </section>
          );
        })}
      </div>
    </>
  );
}

function TopicModal({ topic, onClose }: { topic: Topic; onClose: () => void }) {
  const today = useToday();
  const t = useLive(() => db.topics.get(topic.id), [topic.id]) ?? topic;
  const subs = useLive(() => db.topics.where('parentId').equals(topic.id).toArray(), [topic.id]);
  const hist = useLive(() => db.audit.where('entity').equals('topic').filter((a) => a.entityId === topic.id).toArray(), [topic.id]);
  const links = useLive(async () => ({
    tasks: (await db.tasks.where('topicId').equals(topic.id).toArray()).length,
    mats: await db.materials.where('topicId').equals(topic.id).count(),
    qs: await db.questions.where('topicIds').equals(topic.id).count(),
  }), [topic.id]);
  const mastery = useLive(() => masteryFor(db, topic.id, today), [topic.id, today]);
  const prio = useLive(async () => (await computePriorities(db, today)).get(topic.id), [topic.id, today]);
  const settings = useLive(() => db.settings.get('main'));
  const boost = settings?.manualPriority[topic.id] ?? 0;
  return (
    <Modal open title={t.title} onClose={onClose}>
      <div className="stack">
        <div className="row gap"><ValBadge v={t.validation} /><Badge>{t.locator}</Badge><Badge tone="info">{STATUS_LABEL[t.status]}</Badge></div>
        <div className="official">{t.officialText}</div>
        {subs && subs.length > 0 && <ul className="small">{subs.map((s) => <li key={s.id}>{s.officialText}</li>)}</ul>}
        <label className="field">Coluna
          <select value={t.status} onChange={(e) => setTopicStatus(db, t.id, e.target.value as KanbanStatus)}>
            {STATUS_ORDER.map((s) => <option key={s} value={s}>{STATUS_LABEL[s]}</option>)}
          </select>
        </label>
        {mastery && (
          <Notice tone={mastery.mastered ? 'ok' : 'info'}>
            {mastery.mastered ? 'Domínio comprovado pelos critérios configurados.' : <>Para comprovar domínio falta: {mastery.missing.join('; ')}.</>}
            {mastery.insufficientSample && <> <Badge tone="warn">amostra insuficiente ({mastery.distinctValid} questões válidas)</Badge></>}
          </Notice>
        )}
        {prio && <p className="small"><b>Prioridade {prio.score.toFixed(2)}</b> — {prio.reason}</p>}
        <label className="field">Ajuste manual de prioridade
          <select value={boost} onChange={async (e) => settings && saveSettings(db, { manualPriority: { ...settings.manualPriority, [t.id]: Number(e.target.value) } })}>
            <option value={-0.3}>Baixar</option><option value={0}>Automática</option><option value={0.3}>Aumentar</option><option value={0.6}>Urgente</option>
          </select>
          <small className="muted">Vale no próximo replanejamento.</small>
        </label>
        {links && (
          <div className="row gap small">
            <a href={`#/biblioteca/${t.id}`}>Material ({links.mats})</a> · <a href={`#/questoes/${t.id}`}>Questões ({links.qs})</a> · <span>Tarefas na agenda: {links.tasks}</span> · <a href={`#/professor/${t.id}`}>Gerar prompt</a>
          </div>
        )}
        <h3>Histórico de mudanças</h3>
        {!hist?.length ? <p className="muted small">Sem mudanças registradas.</p> : (
          <ul className="small">{hist.sort((a, b) => b.at.localeCompare(a.at)).map((h) => <li key={h.id}>{new Date(h.at).toLocaleString('pt-BR')} — {h.detail}</li>)}</ul>
        )}
      </div>
    </Modal>
  );
}

function Validation({ sources }: { sources: { id: string; title: string; url: string; version: string; publishedAt: string; checkedAt: string; hash: string; status: string; file?: string }[] }) {
  const o = EDITAL.official;
  return (
    <div className="stack">
      <Notice tone="ok">
        Edital <b>validado</b>: matriz, mínimos e conteúdo do Analista Administrativo conferidos no edital consolidado, na Errata n.º 01 e na resposta às impugnações (a mais recente prevalece).
      </Notice>
      <Card title="Pontos confirmados">
        <ul className="small">
          <li>Cargo: {o.cargo} · {o.grupoOcupacional} · {o.lotacao} · {o.vagas} · subsídio R$ {o.subsidio.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} ({o.refs.vagas}).</li>
          <li>Requisito: {o.requisito} — graduação em Gestão Pública atende.</li>
          <li>Prova: {fmtDate(o.exam.date)}, {o.exam.durationMinutes / 60} h (portões {o.exam.opens}–{o.exam.gatesClose}; prova {o.exam.starts}–{o.exam.ends}) — {o.exam.ref}.</li>
          <li>Matriz: 60 questões, 5 alternativas, 1 ponto cada — LP 6, RLM 6, NAP 6, Legislação Ambiental 6, Específicos 36 ({o.matrix.ref}).</li>
          <li>Eliminatório: mínimo de 50% em Conhecimentos Gerais (LP+RLM+NAP = 9 de 18) e 50% em Conhecimentos Específicos (LEA+CE = 21 de 42) — item 7.3.1.</li>
          <li>{o.annulledRule}</li>
          <li>Nota final: {o.finalScore}. Títulos: até {o.titles.max} pontos ({o.titles.ref}).</li>
          <li>Desempate: {o.tieBreak.join(' → ')}.</li>
        </ul>
        <h3>Observações</h3>
        <ul className="small">{EDITAL.validation.notes.map((n) => <li key={n}>{n}</li>)}</ul>
      </Card>
      <Card title="Fontes salvas (pasta sources/)">
        <div className="table-wrap"><table>
          <thead><tr><th>Documento</th><th>Publicação</th><th>Conferido</th><th>SHA-256</th><th>Status</th></tr></thead>
          <tbody>{sources.map((s) => (
            <tr key={s.id}>
              <td><a href={s.url} target="_blank" rel="noreferrer">{s.title}</a><div className="muted small">{s.file}</div></td>
              <td>{fmtDate(s.publishedAt)}</td><td>{fmtDate(s.checkedAt)}</td>
              <td><code className="small">{s.hash.slice(7, 19)}…</code></td><td><ValBadge v={s.status as 'validated'} /></td>
            </tr>
          ))}</tbody>
        </table></div>
        <p className="muted small">Novas erratas: baixe o PDF em concursos.furb.br, salve em sources/ e rode <code>npm run edital</code> (veja o README). Até lá, o app continua usando a versão acima.</p>
      </Card>
    </div>
  );
}
