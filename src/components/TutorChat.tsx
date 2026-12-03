import { useEffect, useRef, useState } from 'react';
import type { Chat } from '../domain/types';
import { useLive } from '../hooks';
import { type AIConfig, explainError, hasKey, loadAIConfig, modelLabel, streamChat, tutorSystemPrompt } from '../services/ai';
import { db, nowISO, uid } from '../storage/db';
import Rich from './Rich';
import { Notice } from './ui';

const SUGGESTIONS = [
  'Explique este tópico do zero, como se eu nunca tivesse estudado.',
  'Quais são as pegadinhas que a FURB costuma cobrar aqui?',
  'Me faça 3 questões de múltipla escolha, uma por vez, e só me dê o gabarito depois que eu responder.',
  'Faça um resumo em tópicos para eu revisar em 5 minutos.',
];

/** Conversa com o professor IA dentro do app, com o contexto do tópico. */
export default function TutorChat({ topicId, compact = false }: { topicId: string | null; compact?: boolean }) {
  const [cfg, setCfg] = useState<AIConfig>(loadAIConfig);
  const [chatId, setChatId] = useState<string | null>(null);
  const [input, setInput] = useState('');
  const [streaming, setStreaming] = useState('');
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const abort = useRef<AbortController | null>(null);
  const endRef = useRef<HTMLDivElement>(null);

  const topic = useLive(async () => (topicId ? db.topics.get(topicId) : undefined), [topicId]);
  const subject = useLive(async () => (topic ? db.subjects.get(topic.subjectId) : undefined), [topic?.subjectId]);
  const material = useLive(async () => (topicId ? (await db.materials.where('topicId').equals(topicId).toArray()).map((m) => `# ${m.title}\n${m.body}`).join('\n\n') : ''), [topicId]);
  const chats = useLive(async () => (await db.chats.toArray()).filter((c) => c.topicId === topicId).sort((a, b) => b.updatedAt.localeCompare(a.updatedAt)), [topicId]);
  const chat: Chat | undefined = chats?.find((c) => c.id === chatId) ?? (chatId === null ? chats?.[0] : undefined);

  useEffect(() => {
    const f = () => setCfg(loadAIConfig());
    window.addEventListener('focus', f);
    return () => window.removeEventListener('focus', f);
  }, []);
  useEffect(() => endRef.current?.scrollIntoView({ block: 'nearest' }), [chat?.messages.length, streaming]);

  if (!hasKey(cfg)) {
    return (
      <Notice tone="info">
        Para conversar com a IA aqui dentro, cadastre uma chave de API (Claude ou ChatGPT) em <a href="#/configuracoes">Configurações → IA integrada</a>. Leva 2 minutos e a chave fica só neste computador.
        {' '}Enquanto isso, dá para usar o modo <a href={`#/professor/${topicId ?? ''}`}>copiar e colar</a>.
      </Notice>
    );
  }

  const send = async (text: string) => {
    const msg = text.trim();
    if (!msg || busy) return;
    setErr(null);
    setInput('');
    const now = nowISO();
    let c = chat;
    if (!c) {
      c = { id: uid(), topicId, title: msg.slice(0, 60), provider: cfg.provider, model: modelLabel(cfg), messages: [], createdAt: now, updatedAt: now };
    }
    const messages = [...c.messages, { role: 'user' as const, content: msg, at: now }];
    c = { ...c, messages, updatedAt: now, provider: cfg.provider, model: modelLabel(cfg) };
    await db.chats.put(c);
    setChatId(c.id);
    setBusy(true);
    setStreaming('');
    abort.current = new AbortController();
    const system = tutorSystemPrompt({ subject: subject?.name, topicTitle: topic?.title, officialText: topic?.officialText, locator: topic?.locator, material: material ?? '' });
    let acc = '';
    try {
      // envia as últimas 30 mensagens para manter o custo previsível
      const full = await streamChat(cfg, system, messages.slice(-30).map(({ role, content }) => ({ role, content })), (d) => { acc += d; setStreaming(acc); }, abort.current.signal);
      await db.chats.put({ ...c, messages: [...messages, { role: 'assistant', content: full, at: nowISO() }], updatedAt: nowISO() });
    } catch (e) {
      if (acc) await db.chats.put({ ...c, messages: [...messages, { role: 'assistant', content: acc + '\n\n[interrompida]', at: nowISO() }], updatedAt: nowISO() });
      setErr(explainError(e));
    } finally {
      setBusy(false);
      setStreaming('');
    }
  };

  return (
    <div className={`chat ${compact ? 'compact' : ''}`}>
      <div className="row between gap small muted">
        <span>{cfg.provider === 'claude' ? 'Claude' : 'ChatGPT'} · {modelLabel(cfg)}{topic ? ` · contexto: ${topic.title}` : ''}</span>
        <span className="row gap">
          {chats && chats.length > 1 && (
            <select aria-label="Conversas anteriores" value={chat?.id ?? ''} onChange={(e) => setChatId(e.target.value)}>
              {chats.map((c) => <option key={c.id} value={c.id}>{new Date(c.updatedAt).toLocaleDateString('pt-BR')} — {c.title}</option>)}
            </select>
          )}
          <button className="small" onClick={() => setChatId('new')} disabled={busy}>Nova conversa</button>
        </span>
      </div>
      <div className="chat-log" aria-live="polite">
        {(!chat || chat.messages.length === 0) && !busy && (
          <div className="stack">
            <p className="muted small">Pergunte qualquer coisa sobre {topic ? 'este tópico' : 'a prova'}. Sugestões:</p>
            <div className="pill-list">{SUGGESTIONS.map((s) => <button key={s} className="small" onClick={() => send(s)}>{s}</button>)}</div>
          </div>
        )}
        {chat?.messages.map((m, i) => (
          <div key={i} className={`bubble ${m.role}`}><Rich text={m.content} /></div>
        ))}
        {busy && <div className="bubble assistant">{streaming ? <Rich text={streaming} /> : <span className="muted">Pensando…</span>}</div>}
        <div ref={endRef} />
      </div>
      {err && <Notice tone="bad">{err}</Notice>}
      <div className="chat-input">
        <textarea value={input} onChange={(e) => setInput(e.target.value)} placeholder="Digite sua dúvida… (Enter envia, Shift+Enter quebra linha)" aria-label="Mensagem para o professor IA"
          onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); void send(input); } }} />
        {busy ? <button onClick={() => abort.current?.abort()}>Parar</button> : <button className="primary" disabled={!input.trim()} onClick={() => send(input)}>Enviar</button>}
      </div>
      <p className="muted small">A IA pode errar. Confira prazos e artigos na lei antes de decorar.</p>
    </div>
  );
}
