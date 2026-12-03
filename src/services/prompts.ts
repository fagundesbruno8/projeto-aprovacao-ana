// Biblioteca de prompts parametrizados. Inclui só o tópico, o texto oficial e referências — nenhum dado pessoal.
import type { AIKind } from '../schemas/ai';

export interface PromptContext {
  topicId: string;
  topicTitle: string;
  subjectName: string;
  officialText: string;
  sourceTitle: string;
  sourceUrl: string;
  locator: string;
  extra?: string;
}

export interface PromptTemplate {
  id: string;
  label: string;
  description: string;
  returns: AIKind;
  needsExtra?: string;
  build: (c: PromptContext) => string;
}

const header = (c: PromptContext) => `Contexto: concurso IMA/SC 2027 (banca FURB), cargo Analista Administrativo, prova objetiva com 5 alternativas.
Disciplina: ${c.subjectName}
Tópico (id ${c.topicId}): ${c.topicTitle}
Texto oficial do edital (${c.sourceTitle}, ${c.locator}):
"""${c.officialText}"""
Fonte do edital: ${c.sourceUrl}`;

const rules = `Regras obrigatórias:
- Responda SOMENTE com JSON puro (sem texto antes ou depois, sem bloco de código).
- Use legislação oficial vigente (planalto.gov.br, alesc.sc.gov.br etc.). Cite artigo/página em "locator".
- NÃO invente fontes, artigos ou jurisprudência. Se não tiver certeza da referência, use "sourceRefs": [] .
- Tudo em português do Brasil.`;

export const SCHEMAS: Record<AIKind, string> = {
  questions: `{"topicId":"<id>","questions":[{"stem":"...","options":["...","...","...","...","..."],"correctOption":0,"explanation":"...","distractors":["por que A/B/... está errada","...","...","..."],"sourceRefs":[{"url":"https://...","locator":"art. X"}],"origin":"ai_original","validation":"pending","difficulty":2}]}`,
  theory: `{"topicId":"<id>","materials":[{"kind":"teoria|resumo|exemplo|mapa","title":"...","body":"texto simples; para 'mapa' use uma linha por nó com recuo de 2 espaços por nível","sourceRefs":[{"url":"https://...","locator":"art. X"}],"validation":"rascunho"}]}`,
  flashcards: `{"topicId":"<id>","flashcards":[{"front":"pergunta curta","back":"resposta objetiva","sourceRefs":[{"url":"https://...","locator":"art. X"}]}]}`,
  review: `{"topicId":"<id>","feedback":"...","gaps":["lacuna 1","..."],"sourceRefs":[{"url":"https://...","locator":"art. X"}]}`,
};

export const TEMPLATES: PromptTemplate[] = [
  {
    id: 'teoria', label: 'Teoria do tópico', returns: 'theory', description: 'Explicação didática + resumo + mapa mental em texto.',
    build: (c) => `${header(c)}

Tarefa: produza material de estudo para este tópico com 3 itens: (1) "teoria" — explicação didática e completa, focada no que a FURB costuma cobrar, com exemplos do serviço público estadual; (2) "resumo" — tópicos de revisão rápida; (3) "mapa" — mapa mental em texto (um nó por linha, recuo de 2 espaços por nível).
${rules}
Formato exato:
${SCHEMAS.theory.replace('<id>', c.topicId)}`,
  },
  {
    id: 'questoes', label: 'Questões inéditas', returns: 'questions', description: '10 questões estilo FURB com gabarito comentado.',
    build: (c) => `${header(c)}

Tarefa: crie 10 questões INÉDITAS de múltipla escolha (5 alternativas, uma única correta), no estilo de banca FURB, cobrindo partes diferentes do texto oficial. Varie dificuldade (1 fácil, 2 média, 3 difícil). Explique a correta em "explanation" e cada uma das 4 erradas em "distractors" (na ordem das alternativas erradas). Distribua o gabarito entre 0 e 4.
${rules}
- "origin" deve ser "ai_original" e "validation" deve ser "pending".
Formato exato:
${SCHEMAS.questions.replace('<id>', c.topicId)}`,
  },
  {
    id: 'erro', label: 'Revisão de erro', returns: 'review', needsExtra: 'Cole a questão, a alternativa marcada e o gabarito.',
    description: 'Diagnóstico do erro e lacunas a revisar.',
    build: (c) => `${header(c)}

Questão que errei (sem dados pessoais):
"""${c.extra ?? ''}"""

Tarefa: explique por que a alternativa correta está certa, por que a marcada está errada, qual conceito provavelmente falta e liste lacunas objetivas para revisar.
${rules}
Formato exato:
${SCHEMAS.review.replace('<id>', c.topicId)}`,
  },
  {
    id: 'lei', label: 'Explicação de lei', returns: 'theory', needsExtra: 'Informe a lei/artigos (ex.: Lei 9.784/1999, arts. 53 a 55).',
    description: 'Leitura guiada de dispositivos legais citados no edital.',
    build: (c) => `${header(c)}

Dispositivos a explicar: ${c.extra ?? '(os citados no texto oficial)'}

Tarefa: faça uma leitura guiada dos dispositivos: transcreva apenas trechos curtos essenciais, explique em linguagem simples, destaque prazos, exceções e pegadinhas comuns. Gere 1 item "teoria" e 1 item "resumo".
${rules}
Formato exato:
${SCHEMAS.theory.replace('<id>', c.topicId)}`,
  },
  {
    id: 'flashcards', label: 'Flashcards', returns: 'flashcards', description: '20 cartões de pergunta e resposta curtas.',
    build: (c) => `${header(c)}

Tarefa: crie 20 flashcards (pergunta curta / resposta objetiva) cobrindo prazos, conceitos, exceções e classificações do tópico.
${rules}
Formato exato:
${SCHEMAS.flashcards.replace('<id>', c.topicId)}`,
  },
  {
    id: 'resumo', label: 'Avaliação de resumo', returns: 'review', needsExtra: 'Cole o seu resumo (sem dados pessoais).',
    description: 'Correção do resumo feito de memória.',
    build: (c) => `${header(c)}

Meu resumo de memória:
"""${c.extra ?? ''}"""

Tarefa: avalie o resumo frente ao texto oficial: aponte erros conceituais, omissões importantes para a prova e sugestões. Não reescreva o resumo inteiro.
${rules}
Formato exato:
${SCHEMAS.review.replace('<id>', c.topicId)}`,
  },
];
