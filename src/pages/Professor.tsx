import { useMemo, useState } from 'react';
import TutorChat from '../components/TutorChat';
import { Badge, Card, Loading, Notice, Tabs } from '../components/ui';
import { complete, explainError, hasKey, loadAIConfig } from '../services/ai';
import { useLive } from '../hooks';
import { type AIKind, parseAI } from '../schemas/ai';
import { SCHEMAS, TEMPLATES } from '../services/prompts';
import { audit, importQuestions } from '../storage/actions';
import { db, nowISO, uid } from '../storage/db';

type Item = { label: string; include: boolean; payload: unknown };

export default function Professor({ route }: { route: string }) {
  const [topicId, setTopicId] = useState(route.split('/')[1] ?? '');
  const [tplId, setTplId] = useState('questoes');
  const [extra, setExtra] = useState('');
  const [copied, setCopied] = useState(false);
  const [raw, setRaw] = useState('');
  const [result, setResult] = useState<{ kind: AIKind; topicId: string; items: Item[]; errors: string[]; warnings: string[] } | null>(null);
  const [saved, setSaved] = useState<string | null>(null);
  const [tab, setTab] = useState<'chat' | 'gerar'>('chat');
  const [gen, setGen] = useState<{ busy: boolean; err: string | null }>({ busy: false, err: null });
  const ai = loadAIConfig();
  const subjects = useLive(() => db.subjects.toArray());
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const sources = useLive(() => db.sources.toArray());
  const tpl = TEMPLATES.find((t) => t.id === tplId)!;
  const topic = topics?.find((t) => t.id === topicId);
  const prompt = useMemo(() => {
    if (!topic || !subjects || !sources) return '';
    const src = sources.find((s) => s.id === topic.sourceId);
    return tpl.build({ topicId: topic.id, topicTitle: topic.title, subjectName: subjects.find((s) => s.id === topic.subjectId)!.name, officialText: topic.officialText, sourceTitle: src?.title ?? topic.sourceId, sourceUrl: src?.url ?? '', locator: topic.locator, extra });
  }, [topic, subjects, sources, tpl, extra]);
  if (!subjects || !topics || !sources) return <Loading />;

  const validate = () => {
    setSaved(null);
    const r = parseAI(tpl.returns, raw, new Set(topics.map((t) => t.id)));
    if (!r.ok) return setResult({ kind: tpl.returns, topicId, items: [], errors: r.errors, warnings: r.warnings });
    const d = r.data as Record<string, unknown> & { topicId: string };
    let items: Item[] = [];
    if (tpl.returns === 'questions') items = (d.questions as { stem: string }[]).map((q) => ({ label: q.stem, include: true, payload: q }));
    if (tpl.returns === 'theory') items = (d.materials as { kind: string; title: string }[]).map((m) => ({ label: `[${m.kind}] ${m.title}`, include: true, payload: m }));
    if (tpl.returns === 'flashcards') items = (d.flashcards as { front: string; back: string }[]).map((f) => ({ label: `${f.front} → ${f.back}`, include: true, payload: f }));
    if (tpl.returns === 'review') items = [{ label: String(d.feedback).slice(0, 200), include: true, payload: d }];
    const warnings = [...r.warnings];
    if (d.topicId !== topicId) warnings.push(`A resposta é do tópico ${d.topicId}, diferente do selecionado; será salva em ${d.topicId}.`);
    setResult({ kind: tpl.returns, topicId: d.topicId, items, errors: [], warnings });
  };

  const save = async () => {
    if (!result) return;
    const chosen = result.items.filter((i) => i.include).map((i) => i.payload as Record<string, unknown>);
    const tp = topics.find((t) => t.id === result.topicId)!;
    const now = nowISO();
    let msg = '';
    if (result.kind === 'questions') {
      const r = await importQuestions(db, chosen.map((q) => ({
        topicIds: [tp.id], subjectId: tp.subjectId, stem: q.stem as string, options: q.options as string[], correctOption: q.correctOption as number,
        explanation: q.explanation as string, distractors: q.distractors as string[], origin: 'ai_original', sourceRefs: q.sourceRefs as { url: string; locator: string }[],
        validation: 'pending', annulled: false, difficulty: (q.difficulty as 1 | 2 | 3) ?? null, year: null, board: null,
      })), 'professor-ia');
      msg = `${r.added} questões salvas como não validadas${r.dupes.length ? `; ${r.dupes.length} duplicadas ignoradas` : ''}.`;
    } else if (result.kind === 'theory') {
      for (const m of chosen) await db.materials.put({ id: uid(), topicId: tp.id, kind: m.kind as 'teoria', title: m.title as string, body: m.body as string, sourceRefs: m.sourceRefs as [], validation: 'rascunho', origin: 'ai_original', createdAt: now, updatedAt: now });
      msg = `${chosen.length} material(is) salvos como rascunho na Biblioteca.`;
    } else if (result.kind === 'flashcards') {
      for (const f of chosen) await db.flashcards.put({ id: uid(), topicId: tp.id, front: f.front as string, back: f.back as string, sourceRefs: f.sourceRefs as [], validation: 'rascunho', origin: 'ai_original', step: -1, dueDate: now.slice(0, 10), lapses: 0, createdAt: now });
      msg = `${chosen.length} flashcards salvos como rascunho.`;
    } else {
      const d = chosen[0];
      await db.materials.put({ id: uid(), topicId: tp.id, kind: 'nota', title: `Feedback da IA (${new Date().toLocaleDateString('pt-BR')})`, body: `${d.feedback}\n\nLacunas:\n${(d.gaps as string[]).map((g) => '• ' + g).join('\n')}`, sourceRefs: d.sourceRefs as [], validation: 'rascunho', origin: 'ai_original', createdAt: now, updatedAt: now });
      msg = 'Feedback salvo como nota (rascunho) na Biblioteca.';
    }
    await audit(db, 'professor', tp.id, 'importação IA', msg);
    setSaved(msg); setResult(null); setRaw('');
  };

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Professor IA</h1>
          <p className="muted">Converse com a IA sobre qualquer tópico ou gere questões, teoria e flashcards que entram direto no app (sempre como rascunho, para você revisar).</p>
        </div>
      </div>
      <Tabs value={tab} onChange={setTab} items={[['chat', 'Conversar'], ['gerar', 'Gerar questões, teoria e flashcards']]} />
      {tab === 'chat' && (
        <Card>
          <label className="field" style={{ maxWidth: 520, marginBottom: 10 }}>Assunto da conversa
            <select value={topicId} onChange={(e) => setTopicId(e.target.value)}>
              <option value="">Geral (sem tópico específico)</option>
              {subjects.map((s) => <optgroup key={s.id} label={s.name}>{topics.filter((t) => t.subjectId === s.id).sort((a, b) => a.order - b.order).map((t) => <option key={t.id} value={t.id}>{t.title}</option>)}</optgroup>)}
            </select></label>
          <TutorChat key={topicId} topicId={topicId || null} />
        </Card>
      )}
      {tab === 'gerar' && <div className="grid two">
        <Card title="1. Montar o prompt">
          <div className="fields">
            <label className="field">Tópico
              <select value={topicId} onChange={(e) => setTopicId(e.target.value)}>
                <option value="">— escolha —</option>
                {subjects.map((s) => <optgroup key={s.id} label={s.name}>{topics.filter((t) => t.subjectId === s.id).sort((a, b) => a.order - b.order).map((t) => <option key={t.id} value={t.id}>{t.title}</option>)}</optgroup>)}
              </select></label>
            <label className="field">Tipo
              <select value={tplId} onChange={(e) => { setTplId(e.target.value); setResult(null); }}>{TEMPLATES.map((t) => <option key={t.id} value={t.id}>{t.label}</option>)}</select></label>
          </div>
          <p className="muted small">{tpl.description}</p>
          {tpl.needsExtra && <label className="field">{tpl.needsExtra}<textarea value={extra} onChange={(e) => setExtra(e.target.value)} style={{ minHeight: 80, fontFamily: 'inherit' }} /></label>}
          {topic ? (
            <>
              <textarea readOnly value={prompt} style={{ minHeight: 260 }} aria-label="Prompt gerado" />
              <div className="row gap end">
                <button className="primary" onClick={async () => { await navigator.clipboard.writeText(prompt); setCopied(true); setTimeout(() => setCopied(false), 2000); }}>{copied ? 'Copiado!' : 'Copiar prompt'}</button>
              </div>
            </>
          ) : <Notice tone="info">Escolha um tópico do edital.</Notice>}
          {topic && hasKey(ai) && (
            <div className="stack" style={{ marginTop: 10 }}>
              <button className="primary" disabled={gen.busy} onClick={async () => {
                setGen({ busy: true, err: null }); setSaved(null); setResult(null);
                try { setRaw(await complete(ai, prompt)); } catch (e) { setGen({ busy: false, err: explainError(e) }); return; }
                setGen({ busy: false, err: null });
              }}>{gen.busy ? 'Gerando… (pode levar até 1 minuto)' : 'Gerar direto com a IA integrada'}</button>
              {gen.err && <Notice tone="bad">{gen.err}</Notice>}
              {raw && !gen.busy && !result && <Notice tone="ok">Resposta recebida no quadro ao lado. Clique em “Validar e pré-visualizar”.</Notice>}
            </div>
          )}
        </Card>
        <Card title="2. Importar a resposta">
          <details className="small"><summary>Formato JSON exigido</summary><pre className="plain small">{SCHEMAS[tpl.returns]}</pre></details>
          <textarea value={raw} onChange={(e) => setRaw(e.target.value)} placeholder="Cole aqui somente o JSON retornado. Você pode editá-lo antes de validar." style={{ minHeight: 200 }} aria-label="Resposta da IA" />
          <div className="row gap end"><button className="primary" disabled={!raw.trim()} onClick={validate}>Validar e pré-visualizar</button></div>
          {result && (
            <div className="stack" style={{ marginTop: 10 }}>
              {result.errors.map((e) => <Notice key={e} tone="bad">{e}</Notice>)}
              {result.warnings.map((w) => <Notice key={w} tone="warn">{w}</Notice>)}
              {result.items.length > 0 && (
                <>
                  <Notice tone="info">Estrutura válida — isso <b>não</b> garante que o conteúdo esteja correto. Tudo entra como <Badge tone="warn">rascunho/não validado</Badge>.</Notice>
                  {result.items.map((it, i) => (
                    <label key={i} className="row gap small" style={{ alignItems: 'flex-start' }}>
                      <input type="checkbox" checked={it.include} onChange={() => setResult({ ...result, items: result.items.map((x, j) => (j === i ? { ...x, include: !x.include } : x)) })} />
                      <span>{it.label}</span>
                    </label>
                  ))}
                  <div className="row gap end">
                    <button onClick={() => setResult(null)}>Rejeitar tudo</button>
                    <button className="primary" disabled={!result.items.some((i) => i.include)} onClick={save}>Salvar selecionados ({result.items.filter((i) => i.include).length})</button>
                  </div>
                </>
              )}
            </div>
          )}
          {saved && <Notice tone="ok">{saved}</Notice>}
        </Card>
      </div>}
    </div>
  );
}
