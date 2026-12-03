import { useState } from 'react';
import { type AIConfig, CLAUDE_MODELS, explainError, listModels, loadAIConfig, saveAIConfig } from '../services/ai';
import { Card, Notice } from './ui';

/** Cadastro da chave de API (fica só neste navegador). */
export default function AISettings() {
  const [c, setC] = useState<AIConfig>(loadAIConfig);
  const [models, setModels] = useState<string[]>([]);
  const [msg, setMsg] = useState<{ tone: 'ok' | 'bad' | 'info'; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const key = c.provider === 'claude' ? c.claudeKey : c.openaiKey;
  const set = (p: Partial<AIConfig>) => { const n = { ...c, ...p }; setC(n); saveAIConfig(n); };

  const test = async () => {
    setBusy(true); setMsg(null);
    try {
      const ids = await listModels(c.provider, key);
      setModels(ids);
      if (c.provider === 'openai' && !c.openaiModel && ids[0]) set({ openaiModel: ids[0] });
      setMsg({ tone: 'ok', text: `Chave válida. ${ids.length} modelos disponíveis. Pronto: o chat já funciona nas sessões de estudo e no Professor IA.` });
    } catch (e) {
      setMsg({ tone: 'bad', text: explainError(e) });
    } finally { setBusy(false); }
  };

  return (
    <Card title="IA integrada (opcional)">
      <div className="stack small">
        <p>Para conversar com a IA <b>dentro do app</b> é preciso uma chave de API. A assinatura do ChatGPT Plus ou do Claude Pro <b>não inclui</b> API: ela é cobrada à parte, por uso (centavos por conversa). Defina um limite de gasto no site do provedor.</p>
        <ul>
          <li><b>Claude:</b> entre em <a href="https://platform.claude.com/" target="_blank" rel="noreferrer">platform.claude.com</a>, crie a chave em Settings → API Keys e adicione créditos em Billing.</li>
          <li><b>ChatGPT:</b> crie a chave em <a href="https://platform.openai.com/api-keys" target="_blank" rel="noreferrer">platform.openai.com</a>, e adicione créditos em Billing.</li>
        </ul>
        <Notice tone="info">A chave fica guardada só neste navegador, neste computador. Ela não vai para o backup, para o GitHub nem para mais ninguém. As mensagens vão direto daqui para a Anthropic ou para a OpenAI, contendo só o tópico estudado e as suas perguntas. Não escreva dados pessoais no chat.</Notice>
      </div>
      <div className="fields" style={{ marginTop: 10 }}>
        <label className="field">Provedor
          <select value={c.provider} onChange={(e) => { set({ provider: e.target.value as AIConfig['provider'] }); setModels([]); setMsg(null); }}>
            <option value="claude">Claude (Anthropic)</option><option value="openai">ChatGPT (OpenAI)</option>
          </select></label>
        <label className="field">Chave de API
          <input type="password" autoComplete="off" spellCheck={false} value={key} placeholder={c.provider === 'claude' ? 'sk-ant-…' : 'sk-…'}
            onChange={(e) => set(c.provider === 'claude' ? { claudeKey: e.target.value } : { openaiKey: e.target.value })} /></label>
        <label className="field">Modelo
          {c.provider === 'claude' ? (
            <select value={c.claudeModel} onChange={(e) => set({ claudeModel: e.target.value })}>
              {CLAUDE_MODELS.map(([id, l]) => <option key={id} value={id}>{l}</option>)}
              {models.filter((m) => !CLAUDE_MODELS.some(([id]) => id === m)).map((m) => <option key={m} value={m}>{m}</option>)}
            </select>
          ) : (
            <select value={c.openaiModel} onChange={(e) => set({ openaiModel: e.target.value })} disabled={!models.length && !c.openaiModel}>
              {!c.openaiModel && <option value="">— teste a chave para listar —</option>}
              {[...new Set([c.openaiModel, ...models].filter(Boolean))].map((m) => <option key={m} value={m}>{m}</option>)}
            </select>
          )}
        </label>
      </div>
      <div className="row gap" style={{ marginTop: 10 }}>
        <button className="primary" disabled={!key.trim() || busy} onClick={test}>{busy ? 'Testando…' : 'Testar chave'}</button>
        <button disabled={!key} onClick={() => { set(c.provider === 'claude' ? { claudeKey: '' } : { openaiKey: '', openaiModel: '' }); setModels([]); setMsg({ tone: 'info', text: 'Chave removida deste navegador.' }); }}>Remover chave</button>
      </div>
      {msg && <div style={{ marginTop: 10 }}><Notice tone={msg.tone}>{msg.text}</Notice></div>}
    </Card>
  );
}
