# STATUS — Projeto Aprovação — Ana

Atualizado em 03/12/2026 (v2: roteiro guiado, vídeos e IA integrada).

## Checklist por etapa

### A. Ambiente e fontes ✅
- [x] Ambiente: macOS, Node 26.3, npm 11.17. Stack escolhida: React 18 + TypeScript + Vite 6 + Dexie 4 + Zod (versões fixadas, com `package-lock.json`).
- [x] Edital consolidado, Errata 01, resposta às impugnações e resultado das isenções baixados em `sources/` com hash.
- [x] Matriz, mínimos, datas, títulos e programa extraídos com página → `data/edital.json` e `docs/validacao-edital.md`.
- [x] Premissa 6/6/6/6/36 **confirmada** (item 7.1). Habilitação de Gestão Pública confirmada.

### B. App base ✅
- [x] Navegação lateral, tema claro/escuro, foco visível, link "pular para o conteúdo", layout responsivo.
- [x] Onboarding/configurações: data da prova, minutos por dia da semana, dias bloqueados (atalhos de Natal e Ano Novo, sem aplicar nada automaticamente), meta, sessões, pausas, distribuição, domínio, intervalos e autoavaliação identificada como tal.
- [x] Agenda: calendário com carga/orçamento, tarefas com objetivo e critério, cronômetro persistente, concluir, reagendar (com aviso de estouro), descanso, registro manual, replanejamento que preserva o histórico, déficit dos últimos 14 dias e tópicos que não cabem.
- [x] Edital: Kanban com 5 colunas (arrastar e soltar + setas do teclado), árvore disciplina > tópico > subtópico com texto oficial, busca, filtros, vínculos (material, questões, tarefas), histórico de mudanças, prioridade com motivo e ajuste manual.
- [x] Persistência em IndexedDB.

### C. Módulos ✅
- [x] Biblioteca: teoria, resumo, exemplo do serviço público, mapa mental (árvore em texto), links, notas e flashcards por tópico; status rascunho → revisado → validado; fontes obrigatórias sinalizadas.
- [x] Banco de questões: filtros (disciplina, tópico, origem, status, dificuldade, ano, nunca respondidas, erradas), resposta com gabarito, justificativa e distratores, anulação, validação, exclusão com confirmação, importação JSON/CSV com prévia e detecção de duplicatas.
- [x] Simulados: modo prova (regressivo, entrega automática ao vencer) e treino, navegação, dúvidas, entrega confirmada, correção por bloco, mínimos oficiais só com matriz completa e validada; parcial identificado; evita questões dos últimos 14 dias.
- [x] Revisão e erros: fila (vencidas primeiro), revisão de tópico e de questão, flashcards com repetição espaçada, caderno de erros com motivo, confiança e nota.
- [x] Professor IA: 6 prompts parametrizados, copiar e importar com validação, prévia e seleção.
- [x] Documentação: checklist com datas do edital, critérios de títulos sem pontuação garantida.
- [x] Dados: backup JSON versionado, restauração com prévia e validação referencial, CSV de desempenho, apagar com confirmação digitada, histórico de alterações.

### D. Conteúdo ⚠️ parcial (honesto)
- [x] Edital: 100% do programa do cargo com fonte e página.
- [x] Conteúdo inicial em **rascunho**: 16 materiais, 27 questões inéditas e 20 flashcards (`data/seed-content.json`). Os artigos citados foram conferidos no Planalto em 03/12/2026 (Leis 9.784, 12.527, 4.320, LC 101, 14.133, 8.429, 13.709, 6.938 e LC 140). Mesmo assim, tudo exige revisão da Ana antes de validar.
- [x] (v3) Todos os 65 tópicos têm teoria e questões. ~~Cobertura real: 13 dos 65 tópicos tinham material.~~ Faltam os outros 52, sobretudo:
  - Português (8 de 9 tópicos sem material), RLM (8 de 9), Noções de Adm. Pública (todos, mas há sobreposição com Específicos)
  - Específicos: Dir. Constitucional, atos, agentes públicos + **Lei estadual 6.745/1985**, poderes, controle, responsabilidade civil, serviços públicos, LINDB, Lei Anticorrupção, **LC estadual 741/2019**, terceiro setor, contratos e crimes da Lei 14.133
  - Legislação estadual: **Lei 14.675/2009 (Títulos I e II)** e **Lei 17.354/2017 (IMA)**. Sem material inicial, porque o texto não foi conferido na fonte da ALESC.
- [ ] **Banco de questões:** nenhuma questão real da FURB foi importada (sem fonte com permissão verificada). As 27 inéditas estão como "não validadas", então ainda não existe simulado com a matriz oficial. Caminho: gerar no Professor IA por tópico, revisar e validar, ou importar provas oficiais com permissão via CSV.

### E. Testes ✅
`npm test` → **58 testes passando** (v2); na v1 eram 47 (5 arquivos). Cobrem: agenda 120/180 = 72 dias e 165 h; feriados bloqueados; dia da prova; fuso America/Sao_Paulo; arredondamento das sessões; distribuição; todas as disciplinas toda semana; simulados semanais; véspera reduzida; replanejamento (histórico e orçamento); revisão 1/3/7/14/30 com teto na véspera; cronômetro após recarregar; prioridade neutra; gabarito; anuladas como corretas; mínimos de 50% (CG e CE); simulado parcial sem critérios; questões não validadas fora da métrica; domínio; importação de IA válida e inválida; CSV; duplicatas; integridade e hash das fontes; persistência após reabrir o banco; fluxo plano → sessão → revisão; erro → caderno → revisão; simulado com prazo vencido; backup de ida e volta; backup inválido recusado.

`npm run build` ✅ (TypeScript estrito sem erros).

Teste no navegador (Chrome, servidor dev): onboarding, geração do plano, cronômetro continuando após recarregar, resposta errada → caderno classificado, simulado parcial entregue e corrigido, Kanban e todas as 11 telas sem erros de console. Os dados de teste foram apagados depois.

### F. Entrega ✅
README com comandos para macOS e Windows. URL local: http://127.0.0.1:5173/

### v2 — Estudo guiado ✅
- [x] **Roteiro por tópico** (`data/guides.json`, gerado por `scripts/build_guides.py`): 65 tópicos com dica do professor, leituras oficiais com link para o artigo (Planalto/ALESC) e **98 vídeos** do YouTube incorporados no app.
- [x] Vídeos escolhidos automaticamente entre resultados reais do YouTube, só de canais de cursinhos/professores reconhecidos (Estratégia, Gran, AlfaCon, Nova, Focus, PHD, Monster, Me Julga, Prof. Noslen, Pamba, Álvaro Ferreira etc.), com duração de 6 a 150 min e incorporação permitida (oEmbed conferido). Tópicos de lei alterada recentemente (14.133, improbidade, LGPD) só aceitam vídeos dos últimos 4 anos.
- [x] **Sessão de estudo guiada** (`#/estudar/<tarefa>`): o que o edital pede → assistir → ler na fonte → material → praticar (questões dentro da página) → resumo de memória → chat com o professor IA. Checklist dos passos salva na tarefa.
- [x] **Início** mostra o roteiro do dia com passos e botão "Começar".
- [x] Agenda começa com conteúdo **no dia 1** (diagnóstico vira autoavaliação no onboarding enquanto não houver questões validadas). Tópicos grandes viram 2–3 sessões com fatias contíguas de vídeos e leituras. Pares NAP ↔ Específicos com o mesmo conteúdo (LAI, LGPD, improbidade, Lei 9.784 etc.) contam como um só estudo, e todo o edital cabe no plano padrão.
- [x] **IA integrada** (`src/services/ai.ts`): Claude pelo SDK oficial `@anthropic-ai/sdk` (padrão `claude-opus-5-5`, esforço médio, streaming, fallback do servidor em caso de recusa) ou ChatGPT pela API da OpenAI (modelos listados pela própria chave). Chave guardada só no `localStorage` do navegador, fora do backup. Conversas salvas na tabela `chats` (schema v2; backup v1 ainda é aceito).
- [x] "Gerar direto com a IA" no Professor IA: o JSON volta direto para a validação e a prévia.
- [x] 58 testes passando (novos: roteiros, partes, cobertura total, SSE, prompt sem dados pessoais, backup v1, conversas no backup).

**Não testado ao vivo:** o chat com a API real. Não tenho chave e não devo usar uma; a integração passou nos tipos, no leitor de streaming e na tela sem chave. Quando a Ana cadastrar a chave, o botão "Testar chave" confirma o funcionamento.
**Sem vídeo:** só `lea-04` (Lei estadual 14.675/2009); não há aula de cursinho reconhecido sobre ela. Os vídeos foram escolhidos por título, canal e audiência, sem ninguém assistir. Vale conferir os primeiros.

### v3 — Conteúdo pronto ✅
- [x] **Teoria pronta para os 65 tópicos** (`scripts/content/*.py` → `data/seed-content.json`, versão 2), escrita a partir da lei e conferida pontualmente no Planalto e na ALESC (Leis estaduais 14.675, 17.354, 6.745 e LC 741 lidas na fonte em 03/12/2026).
- [x] **312 questões comentadas** (no mínimo 4 por tópico, com 5 alternativas, gabarito, justificativa e explicação dos 4 distratores). As alternativas foram embaralhadas de forma fixa, com gabaritos distribuídos de A a E.
- [x] Na sessão de estudo, a ordem é: o que o edital pede → teoria (aberta) → aulas → leis → questões do tópico → professor IA.
- [ ] Tudo continua marcado como **rascunho / não validado**: é conteúdo gerado por IA. A Ana deve validar as questões em Questões → Gerenciar depois de conferir. Só assim elas entram na métrica principal e no simulado com matriz oficial.

## Decisões
- **Sem backend:** tudo no IndexedDB, sem chaves de API. A IA entra por copiar e colar, com o JSON validado por Zod.
- **Etapas calculadas pela data da prova:** a etapa 4 cobre os últimos 14 dias, a etapa 3 os 14 anteriores e a etapa 1 os 3 primeiros dias. Com as datas padrão, bate exatamente com o CLAUDE.md. Se a data mudar, as etapas acompanham.
- **Composição do dia:** revisão reserva 0%, 20%, 30% e 40% do orçamento nas etapas 1 a 4. Há simulado aos sábados na etapa 3 e às quartas e sábados na etapa 4, ocupando o dia inteiro. A véspera tem 50% da carga, só com revisão leve. Cada tópico tem uma sessão de estudo com questões; depois entram rodadas de questões pelos tópicos mais fracos.
- **Distribuição padrão 60/15/10/7,5/7,5** mantida, ao lado dos pesos oficiais (36/6/6/6/6) para comparar. A prioridade semanal usa os pesos oficiais.
- **Anulada conta como acerto** no simulado (item 17.7) e fica fora da métrica de acertos do treino.
- **Mapa mental** em árvore de texto indentado, sem Mermaid, para evitar dependência pesada (alternativa prevista no CLAUDE.md).
- **Replanejamento semanal automático** ao abrir o app, se o último plano tiver 7 dias ou mais. Quando o atraso passa de 120 min, aparece um aviso para replanejar.
- A Lei 6.938/1981, art. 6º, I, tem redação alterada pela Lei 15.190/2025. O mapa mental do SISNAMA deve ser conferido nesse ponto.

## Limitações
- Os dados ficam presos a um navegador e a um computador; não há sincronização. O backup é manual.
- Questões, materiais e flashcards iniciais são de IA e não estão validados.
- Feriados não são descontados automaticamente: as 165 h são brutas, como definido.
- O teste de interface foi manual, com o Chrome; não há suíte E2E automatizada (Playwright não foi instalado para evitar dependência pesada).
- Para atualizar com uma errata nova, é preciso baixar o PDF e rodar `npm run edital` (README).

## Próximos passos sugeridos
1. **Fazer a inscrição até 14/12** e pagar até 15/12.
2. Revisar e validar as 27 questões iniciais (Questões → Gerenciar).
3. Gerar material e questões no Professor IA para os tópicos sem conteúdo, começando pelos Específicos, que valem 36 questões.
4. Ler na fonte as leis estaduais 14.675/2009, 17.354/2017, 6.745/1985 e LC 741/2019 (ALESC) e criar notas na Biblioteca.
5. Fazer backup toda semana.
