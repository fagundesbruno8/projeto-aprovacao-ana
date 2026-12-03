// IA integrada: Claude (SDK oficial da Anthropic) e ChatGPT (API da OpenAI), chamados direto do navegador.
// A chave é digitada pela usuária e fica só neste navegador (localStorage); nunca vai para o código,
// para o backup nem para o GitHub. Os prompts levam só o tópico e material de estudo — nada pessoal.
import Anthropic from '@anthropic-ai/sdk';

export type Provider = 'claude' | 'openai';

export interface AIConfig {
  provider: Provider;
  claudeKey: string;
  openaiKey: string;
  claudeModel: string;
  openaiModel: string;
}

export interface ChatTurn {
  role: 'user' | 'assistant';
  content: string;
}

const STORAGE_KEY = 'aprovacao-ana:ai';
export const DEFAULT_CLAUDE_MODEL = 'claude-opus-5-5';
export const DEFAULT_OPENAI_MODEL = '';

export const CLAUDE_MODELS: [string, string][] = [
  ['claude-opus-5-5', 'Claude Opus 5.5 — melhor qualidade (padrão)'],
  ['claude-sonnet-5-5', 'Claude Sonnet 5.5 — rápido e mais barato'],
  ['claude-haiku-5-5', 'Claude Haiku 5.5 — o mais barato'],
];

export function loadAIConfig(): AIConfig {
  const base: AIConfig = { provider: 'claude', claudeKey: '', openaiKey: '', claudeModel: DEFAULT_CLAUDE_MODEL, openaiModel: DEFAULT_OPENAI_MODEL };
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? { ...base, ...JSON.parse(raw) } : base;
  } catch {
    return base;
  }
}

export function saveAIConfig(c: AIConfig) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(c));
  } catch {
    /* armazenamento bloqueado: a configuração vale só nesta sessão */
  }
}

export function hasKey(c: AIConfig): boolean {
  return c.provider === 'claude' ? !!c.claudeKey.trim() : !!c.openaiKey.trim() && !!c.openaiModel;
}

export function modelLabel(c: AIConfig): string {
  return c.provider === 'claude' ? c.claudeModel : c.openaiModel;
}

const supportsFallback = (m: string) => /^claude-(opus-5-5|sonnet-5-5|opus-5|fable-5)/.test(m);

function claudeClient(key: string) {
  return new Anthropic({ apiKey: key.trim(), dangerouslyAllowBrowser: true, maxRetries: 2 });
}

/** Mensagem de erro em português, sem expor a chave. */
export function explainError(e: unknown): string {
  if (e instanceof Anthropic.AuthenticationError) return 'Chave da Anthropic inválida. Confira em Configurações → IA integrada.';
  if (e instanceof Anthropic.PermissionDeniedError) return 'A chave não tem permissão para este modelo.';
  if (e instanceof Anthropic.NotFoundError) return 'Modelo não encontrado para esta chave. Escolha outro em Configurações.';
  if (e instanceof Anthropic.RateLimitError) return 'Limite de uso atingido (ou sem créditos). Aguarde um pouco ou confira o saldo da conta.';
  if (e instanceof Anthropic.APIConnectionError) return 'Sem conexão com a Anthropic. Verifique a internet.';
  if (e instanceof Anthropic.APIError) return `Erro da API Anthropic (${e.status}): ${e.message}`;
  if (e instanceof DOMException && e.name === 'AbortError') return 'Resposta interrompida.';
  return (e as Error)?.message ?? 'Erro desconhecido.';
}

/**
 * Envia a conversa e recebe a resposta em streaming.
 * `onText` recebe cada pedaço de texto; retorna o texto completo.
 */
export async function streamChat(
  c: AIConfig,
  system: string,
  turns: ChatTurn[],
  onText: (delta: string) => void,
  signal?: AbortSignal,
): Promise<string> {
  if (c.provider === 'claude') return streamClaude(c, system, turns, onText, signal);
  return streamOpenAI(c, system, turns, onText, signal);
}

async function streamClaude(c: AIConfig, system: string, turns: ChatTurn[], onText: (d: string) => void, signal?: AbortSignal) {
  const client = claudeClient(c.claudeKey);
  const fallback = supportsFallback(c.claudeModel);
  const stream = client.beta.messages.stream(
    {
      model: c.claudeModel,
      max_tokens: 16000,
      system,
      messages: turns.map((t) => ({ role: t.role, content: t.content })),
      output_config: { effort: 'medium' },
      // fallback no servidor: se um classificador de segurança recusar, outro modelo responde
      ...(fallback ? { betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default' as const } : {}),
    },
    { signal },
  );
  let full = '';
  for await (const ev of stream) {
    if (ev.type === 'content_block_delta' && ev.delta.type === 'text_delta') {
      full += ev.delta.text;
      onText(ev.delta.text);
    }
  }
  const final = await stream.finalMessage();
  if (final.stop_reason === 'refusal' && !full) {
    const msg = 'O modelo recusou responder a esta mensagem. Reformule a pergunta.';
    onText(msg);
    return msg;
  }
  if (final.stop_reason === 'max_tokens') {
    const note = '\n\n[resposta cortada por tamanho — peça para continuar]';
    onText(note);
    full += note;
  }
  return full;
}

/** Lê eventos SSE (`data: ...`) de um corpo de resposta. Exportado para teste. */
export async function* readSSE(body: ReadableStream<Uint8Array>): AsyncGenerator<string> {
  const reader = body.getReader();
  const dec = new TextDecoder();
  let buf = '';
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    buf += dec.decode(value, { stream: true });
    let i: number;
    while ((i = buf.indexOf('\n')) >= 0) {
      const line = buf.slice(0, i).trim();
      buf = buf.slice(i + 1);
      if (line.startsWith('data:')) yield line.slice(5).trim();
    }
  }
  if (buf.trim().startsWith('data:')) yield buf.trim().slice(5).trim();
}

async function openaiError(r: Response): Promise<Error> {
  let detail = '';
  try {
    detail = ((await r.json()) as { error?: { message?: string } }).error?.message ?? '';
  } catch {
    /* corpo não é JSON */
  }
  if (r.status === 401) return new Error('Chave da OpenAI inválida. Confira em Configurações → IA integrada.');
  if (r.status === 429) return new Error('Limite de uso da OpenAI atingido ou sem créditos na conta de API.');
  if (r.status === 404) return new Error('Modelo da OpenAI não encontrado para esta chave. Escolha outro em Configurações.');
  return new Error(`Erro da API OpenAI (${r.status}) ${detail}`.trim());
}

async function streamOpenAI(c: AIConfig, system: string, turns: ChatTurn[], onText: (d: string) => void, signal?: AbortSignal) {
  const r = await fetch('https://api.openai.com/v1/chat/completions', {
    method: 'POST',
    signal,
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${c.openaiKey.trim()}` },
    body: JSON.stringify({ model: c.openaiModel, stream: true, messages: [{ role: 'system', content: system }, ...turns] }),
  });
  if (!r.ok || !r.body) throw await openaiError(r);
  let full = '';
  for await (const data of readSSE(r.body)) {
    if (data === '[DONE]') break;
    try {
      const delta = (JSON.parse(data) as { choices?: { delta?: { content?: string } }[] }).choices?.[0]?.delta?.content;
      if (delta) {
        full += delta;
        onText(delta);
      }
    } catch {
      /* linha SSE incompleta: ignora */
    }
  }
  return full;
}

/** Lista modelos de chat disponíveis para a chave (valida a chave ao mesmo tempo). */
export async function listModels(provider: Provider, key: string): Promise<string[]> {
  if (provider === 'claude') {
    const client = claudeClient(key);
    const ids: string[] = [];
    for await (const m of client.models.list()) ids.push(m.id);
    return ids;
  }
  const r = await fetch('https://api.openai.com/v1/models', { headers: { Authorization: `Bearer ${key.trim()}` } });
  if (!r.ok) throw await openaiError(r);
  const data = ((await r.json()) as { data: { id: string; created: number }[] }).data;
  return data
    .filter((m) => /^(gpt-|o\d|chatgpt-)/.test(m.id) && !/(audio|realtime|tts|transcribe|image|search|embedding|instruct|codex)/.test(m.id))
    .sort((a, b) => b.created - a.created)
    .map((m) => m.id);
}

export function tutorSystemPrompt(ctx: { subject?: string; topicTitle?: string; officialText?: string; locator?: string; material?: string }): string {
  const parts = [
    'Você é um professor particular paciente e objetivo, preparando uma candidata para a prova objetiva do concurso do IMA/SC 2027 (banca FURB), cargo Analista Administrativo. A prova tem 60 questões de múltipla escolha com 5 alternativas.',
    'Responda em português do Brasil, com linguagem clara e exemplos práticos do serviço público estadual. Use parágrafos curtos e listas quando ajudar. Não use tabelas em HTML.',
    'Quando citar lei, informe o número da lei e do artigo. Se não tiver certeza de um artigo, prazo ou detalhe, diga isso claramente em vez de inventar e sugira conferir no texto oficial (planalto.gov.br ou leis.alesc.sc.gov.br).',
    'Se a candidata pedir questões, crie no estilo FURB e só mostre o gabarito depois que ela responder.',
  ];
  if (ctx.topicTitle) {
    parts.push(`Tópico em estudo agora: ${ctx.subject ? ctx.subject + ' — ' : ''}${ctx.topicTitle}.`);
    if (ctx.officialText) parts.push(`Texto oficial do edital (${ctx.locator ?? 'Anexo V'}):\n"""${ctx.officialText}"""`);
    if (ctx.material) parts.push(`Material de estudo da candidata sobre o tópico (pode conter erros — se notar algum, aponte):\n"""${ctx.material.slice(0, 12000)}"""`);
  }
  return parts.join('\n\n');
}

/** Gera conteúdo (questões/teoria/flashcards) a partir de um prompt da biblioteca, sem streaming visível. */
export async function complete(c: AIConfig, prompt: string, signal?: AbortSignal): Promise<string> {
  return streamChat(c, 'Siga exatamente o formato pedido. Responda somente com JSON puro, sem texto antes ou depois.', [{ role: 'user', content: prompt }], () => {}, signal);
}
