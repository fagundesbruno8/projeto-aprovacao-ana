# Projeto Aprovação — Ana · IMA/SC 2027

Plataforma de estudos local para o cargo **Analista Administrativo** do IMA/SC (banca FURB, Edital 001/2026, prova em **14/02/2027**).
Roda no seu computador, sem login, sem mensalidade e sem enviar dados a ninguém.

> ⚠️ **Inscrições até 14/12/2026 e pagamento até 15/12/2026.** O checklist está em *Documentação*.

## Abrir online (qualquer computador, sem instalar)

**https://fagundesbruno8.github.io/projeto-aprovacao-ana/**

O app é só a "casca": o progresso fica salvo **no navegador de cada computador**. Para continuar em outro PC:
1. No computador de origem: *Dados e backup → Baixar backup JSON*.
2. No outro computador: abra o link → *Dados e backup → Restaurar backup*.

Faça isso sempre que trocar de máquina; senão cada PC terá um progresso diferente. A versão online é atualizada a cada `git push` na branch `main`.

## Instalar e abrir localmente

Pré-requisito: **Node.js 20 ou mais recente** (https://nodejs.org → versão LTS). Instale uma vez só.

### macOS
```bash
cd ~/Pessoal/IMA-ANA-2027      # ou a pasta onde o projeto estiver
npm install                    # só na primeira vez
npm run dev
```

### Windows (PowerShell)
```powershell
cd C:\caminho\para\IMA-ANA-2027
npm install
npm run dev
```

Depois abra **http://127.0.0.1:5173/** no Chrome, Edge ou Firefox. Para fechar, `Ctrl + C` no terminal.
Não abra o `index.html` com dois cliques: o app precisa do servidor local.

### Outros comandos
| Comando | O que faz |
|---|---|
| `npm run build` | Gera a versão otimizada em `dist/` |
| `npm run preview` | Serve a versão otimizada em http://127.0.0.1:4173/ |
| `npm test` | Roda os 47 testes automáticos |
| `npm run edital` | Regera `data/edital.json` e o conteúdo inicial a partir de `sources/` (precisa de Python 3) |

## Primeiro uso

1. Na primeira abertura, confira as datas e a disponibilidade (padrão: 120 min de segunda a sexta, 180 min no sábado e no domingo) e bloqueie os dias de descanso.
2. Clique em **Salvar e gerar meu plano**. A agenda vai de 04/12/2026 a 13/02/2027 e nunca agenda estudo no dia da prova.
3. Todo dia, abra **Início**: lá estão as tarefas de hoje, as revisões e a evolução. Em cada tarefa use **Iniciar**, **Pausar** e **Concluir**. O cronômetro continua contando mesmo se você fechar a aba.

## Onde ficam os dados e como fazer backup

- Os dados ficam no **IndexedDB do navegador**, neste computador e neste navegador. Usar outro navegador ou janela anônima mostra um app vazio.
- Faça backup semanal: **Dados e backup → Baixar backup JSON**. Guarde o arquivo num lugar seguro, como um pendrive ou a nuvem pessoal.
- Para restaurar ou trocar de computador: instale o app, abra **Dados e backup → Restaurar backup**, escolha o arquivo e confira a prévia antes de confirmar.
- Limpar os dados do navegador apaga o progresso. Tenha sempre um backup recente.

## Usando IA sem pagar API (Professor IA)

1. Em **Professor IA**, escolha o tópico e o tipo de prompt (questões, teoria, flashcards, explicação de lei, revisão de erro ou avaliação de resumo).
2. Clique em **Copiar prompt** e cole no ChatGPT ou no Claude que você já assina.
3. Copie a resposta, que deve vir só em JSON, cole no app e clique em **Validar e pré-visualizar**. Escolha o que entra e salve.
4. Tudo o que vem da IA entra como **rascunho** ou **não validado**. Confira na lei, valide e só então o conteúdo passa a contar na métrica principal.

## O que está pronto e o que falta

Veja [docs/STATUS.md](docs/STATUS.md) para o checklist completo. A conferência do edital está em [docs/validacao-edital.md](docs/validacao-edital.md).

## Estrutura

```
src/domain     regras puras: agenda, prioridade, revisão espaçada, pontuação, domínio, cronômetro
src/storage    banco local (Dexie/IndexedDB), carga inicial, ações, backup
src/schemas    contratos de importação (IA em JSON, CSV)
src/services   biblioteca de prompts
src/pages      telas
src/tests      testes (Vitest + IndexedDB simulado)
sources/       PDFs oficiais (edital, errata, impugnações, isenções) e texto extraído
data/          edital.json (matriz e programa rastreáveis) e seed-content.json (conteúdo inicial em rascunho)
scripts/       geradores de data/*.json
```
