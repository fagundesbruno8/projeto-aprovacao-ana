import { useState } from 'react';
import Video from '../components/Video';
import { guideFor } from '../services/guides';
import { Badge, Card, ConfirmButton, Empty, Loading, MindMap, Modal, Notice, ORIGIN_LABEL, PlainText, ValBadge } from '../components/ui';
import type { ContentValidation, Material, MaterialKind, SourceRef } from '../domain/types';
import { useLive } from '../hooks';
import { audit } from '../storage/actions';
import { db, nowISO, uid } from '../storage/db';

const KIND: Record<MaterialKind, string> = { teoria: 'Teoria', resumo: 'Resumo', exemplo: 'Exemplo do serviço público', mapa: 'Mapa mental', link: 'Link oficial', nota: 'Nota pessoal' };
const NEXT: Record<ContentValidation, ContentValidation> = { rascunho: 'revisado', revisado: 'validado', validado: 'rascunho' };

export default function Library({ route }: { route: string }) {
  const topicId = route.split('/')[1] ?? '';
  const subjects = useLive(() => db.subjects.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const counts = useLive(async () => {
    const m = new Map<string, number>();
    for (const x of await db.materials.toArray()) m.set(x.topicId, (m.get(x.topicId) ?? 0) + 1);
    return m;
  });
  if (!subjects || !topics || !counts) return <Loading />;
  const topic = topics.find((t) => t.id === topicId);

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Biblioteca</h1>
          <p className="muted">Material por tópico do edital. Conteúdo gerado por IA nasce como <b>rascunho</b> e só deve ser tratado como confiável depois que você revisar e validar.</p>
        </div>
        <label className="field">Tópico
          <select value={topicId} onChange={(e) => (window.location.hash = `/biblioteca/${e.target.value}`)} style={{ minWidth: 320 }}>
            <option value="">— escolha um tópico —</option>
            {subjects.map((s) => (
              <optgroup key={s.id} label={s.name}>
                {topics.filter((t) => t.subjectId === s.id).sort((a, b) => a.order - b.order).map((t) => (
                  <option key={t.id} value={t.id}>{t.title}{counts.get(t.id) ? ` (${counts.get(t.id)})` : ''}</option>
                ))}
              </optgroup>
            ))}
          </select>
        </label>
      </div>
      {!topic ? (
        <Card title="Tópicos com material">
          <ul>
            {topics.filter((t) => counts.get(t.id)).map((t) => <li key={t.id}><a href={`#/biblioteca/${t.id}`}>{t.title}</a> <span className="muted small">({counts.get(t.id)})</span></li>)}
          </ul>
          <p className="muted small">{topics.filter((t) => !counts.get(t.id)).length} de {topics.length} tópicos ainda sem material — use o Professor IA para gerar e depois revise.</p>
        </Card>
      ) : <TopicLibrary topicId={topic.id} />}
    </div>
  );
}

function TopicLibrary({ topicId }: { topicId: string }) {
  const topic = useLive(() => db.topics.get(topicId), [topicId]);
  const source = useLive(async () => (topic ? db.sources.get(topic.sourceId) : undefined), [topic?.sourceId]);
  const mats = useLive(() => db.materials.where('topicId').equals(topicId).toArray(), [topicId]);
  const cards = useLive(() => db.flashcards.where('topicId').equals(topicId).toArray(), [topicId]);
  const [edit, setEdit] = useState<Material | null>(null);
  const [card, setCard] = useState({ front: '', back: '' });
  if (!topic || !mats || !cards) return <Loading />;
  const blank = (): Material => ({ id: uid(), topicId, kind: 'nota', title: '', body: '', sourceRefs: [], validation: 'rascunho', origin: 'usuario', createdAt: nowISO(), updatedAt: nowISO() });

  return (
    <>
      <Card title={topic.title} actions={<><a href={`#/questoes/${topicId}`}>Questões</a><a href={`#/professor/${topicId}`}>Gerar com IA</a><button className="primary" onClick={() => setEdit(blank())}>Novo material</button></>}>
        <div className="official">{topic.officialText}</div>
        <p className="small muted">Fonte oficial: {source ? <a href={source.url} target="_blank" rel="noreferrer">{source.title}</a> : topic.sourceId} · {topic.locator}</p>
      </Card>
      {(() => {
        const g = guideFor(topicId);
        if (!g.videos.length && !g.readings.length) return null;
        return (
          <Card title="Aulas e leituras oficiais">
            {g.readings.length > 0 && <ul className="reading-list">{g.readings.map((r, i) => <li key={i}><a href={r.url} target="_blank" rel="noreferrer"><b>{r.title}</b></a> <span className="muted small">— {r.locator}</span></li>)}</ul>}
            {g.videos.length > 0 && <div className="grid two">{g.videos.map((v) => <Video key={v.id} v={v} />)}</div>}
          </Card>
        );
      })()}
      {mats.length === 0 && (
        <Empty title="Ainda não há material confiável para este tópico">
          Tarefa sugerida: leia o texto oficial e a lei na fonte primária, faça um resumo de memória aqui (Novo material → Nota pessoal) ou <a href={`#/professor/${topicId}`}>gere teoria no Professor IA</a> e revise antes de validar.
        </Empty>
      )}
      {mats.sort((a, b) => Object.keys(KIND).indexOf(a.kind) - Object.keys(KIND).indexOf(b.kind)).map((m) => (
        <Card key={m.id} title={<>{m.title} <Badge tone="info">{KIND[m.kind]}</Badge> <ValBadge v={m.validation} /> <Badge>{ORIGIN_LABEL[m.origin]}</Badge></>}
          actions={<>
            <button className="small" onClick={() => { db.materials.update(m.id, { validation: NEXT[m.validation], updatedAt: nowISO() }); audit(db, 'material', m.id, 'validação', `${m.validation} → ${NEXT[m.validation]}`); }}>Marcar como {NEXT[m.validation]}</button>
            <button className="small" onClick={() => setEdit(m)}>Editar</button>
            <ConfirmButton className="small danger" label="Excluir" message={`Excluir "${m.title}"?`} onConfirm={async () => { await db.materials.delete(m.id); await audit(db, 'material', m.id, 'excluído', m.title); }} />
          </>}>
          {m.validation === 'rascunho' && m.origin === 'ai_original' && <Notice tone="warn">Rascunho gerado por IA — confira na fonte antes de confiar.</Notice>}
          {m.kind === 'mapa' ? <MindMap text={m.body} /> : m.kind === 'link' ? <a href={m.body} target="_blank" rel="noreferrer">{m.body}</a> : <PlainText text={m.body} />}
          {m.sourceRefs.length > 0 ? (
            <p className="small muted">Fontes: {m.sourceRefs.map((r, i) => <span key={i}><a href={r.url} target="_blank" rel="noreferrer">{new URL(r.url).hostname}</a> ({r.locator}){i < m.sourceRefs.length - 1 ? '; ' : ''}</span>)}</p>
          ) : <p className="small"><Badge tone="warn">sem fonte — pendência</Badge></p>}
        </Card>
      ))}
      <Card title={`Flashcards do tópico (${cards.length})`} actions={<a href="#/revisao">Estudar flashcards →</a>}>
        <ul className="small">{cards.map((c) => (
          <li key={c.id}><b>{c.front}</b> — {c.back} <ValBadge v={c.validation} /> <button className="link small" onClick={() => db.flashcards.delete(c.id)} aria-label="Excluir flashcard">excluir</button></li>
        ))}</ul>
        <div className="row gap">
          <input placeholder="Frente (pergunta)" value={card.front} onChange={(e) => setCard({ ...card, front: e.target.value })} aria-label="Frente" />
          <input placeholder="Verso (resposta)" value={card.back} onChange={(e) => setCard({ ...card, back: e.target.value })} aria-label="Verso" />
          <button disabled={!card.front.trim() || !card.back.trim()} onClick={async () => {
            await db.flashcards.put({ id: uid(), topicId, front: card.front.trim(), back: card.back.trim(), sourceRefs: [], validation: 'revisado', origin: 'usuario', step: -1, dueDate: new Date().toISOString().slice(0, 10), lapses: 0, createdAt: nowISO() });
            setCard({ front: '', back: '' });
          }}>Adicionar</button>
        </div>
      </Card>
      {edit && <MaterialEditor material={edit} onClose={() => setEdit(null)} />}
    </>
  );
}

function MaterialEditor({ material, onClose }: { material: Material; onClose: () => void }) {
  const [m, setM] = useState(material);
  const [refs, setRefs] = useState(material.sourceRefs.map((r) => `${r.url} | ${r.locator}`).join('\n'));
  const [err, setErr] = useState<string | null>(null);
  const save = async () => {
    const parsed: SourceRef[] = [];
    for (const line of refs.split('\n').map((l) => l.trim()).filter(Boolean)) {
      const [url, locator = ''] = line.split('|').map((x) => x.trim());
      if (!/^https:\/\/\S+$/.test(url)) return setErr(`Fonte inválida (precisa de https://): ${url}`);
      parsed.push({ url, locator });
    }
    if (!m.title.trim() || !m.body.trim()) return setErr('Título e conteúdo são obrigatórios.');
    await db.materials.put({ ...m, sourceRefs: parsed, updatedAt: nowISO() });
    await audit(db, 'material', m.id, material.title ? 'editado' : 'criado', m.title);
    onClose();
  };
  return (
    <Modal open title={material.title ? 'Editar material' : 'Novo material'} onClose={onClose} footer={<><button onClick={onClose}>Cancelar</button><button className="primary" onClick={save}>Salvar</button></>}>
      <div className="stack">
        <div className="fields">
          <label className="field">Tipo<select value={m.kind} onChange={(e) => setM({ ...m, kind: e.target.value as MaterialKind })}>{Object.entries(KIND).map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select></label>
          <label className="field">Status<select value={m.validation} onChange={(e) => setM({ ...m, validation: e.target.value as ContentValidation })}><option value="rascunho">Rascunho</option><option value="revisado">Revisado</option><option value="validado">Validado</option></select></label>
        </div>
        <label className="field">Título<input value={m.title} onChange={(e) => setM({ ...m, title: e.target.value })} /></label>
        <label className="field">Conteúdo {m.kind === 'mapa' && <small className="muted">(um nó por linha; 2 espaços de recuo por nível)</small>}{m.kind === 'link' && <small className="muted">(cole a URL oficial)</small>}
          <textarea value={m.body} onChange={(e) => setM({ ...m, body: e.target.value })} style={{ minHeight: 220, fontFamily: m.kind === 'mapa' ? undefined : 'inherit' }} /></label>
        <label className="field">Fontes (uma por linha: URL | artigo/página)<textarea value={refs} onChange={(e) => setRefs(e.target.value)} style={{ minHeight: 70 }} /></label>
        {err && <Notice tone="bad">{err}</Notice>}
      </div>
    </Modal>
  );
}
