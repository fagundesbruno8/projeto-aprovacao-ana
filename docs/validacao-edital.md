# Validação do edital — IMA/SC 2027 · Analista Administrativo

Conferência feita em **03/12/2026** na página oficial da FURB (https://concursos.furb.br/informacoes/584/).
Documentos baixados para `sources/` (hash SHA-256 completo em `data/edital.json`):

| Documento | Publicação | Arquivo | SHA-256 (início) |
|---|---|---|---|
| Edital n.º 001/2026, consolidado com a Errata n.º 01 (71 p.) | 04/11/2026 | `2026-11-04_edital-001-2026_consolidado-errata.pdf` | `6f2587b4839f298e` |
| Errata n.º 01 (10 p.) | 12/11/2026 | `2026-11-12_errata-01.pdf` | `88ba006398b27ca9` |
| Resposta às impugnações (5 p.) | 12/11/2026 | `2026-11-12_resposta-impugnacoes.pdf` | `54450c443e025f15` |
| Resultado das isenções (96 p.) | 30/11/2026 | `2026-11-30_resultado-isencoes.pdf` | `4882654d70730773` |

O portal do IMA (ima.sc.gov.br/concurso-publico) não foi consultado: a FURB é a banca e publica os documentos oficiais. Não havia outras erratas publicadas até 03/12/2026.

**Status: VALIDADO.** Não há conflito relevante entre os documentos. Todas as páginas usadas estavam legíveis (texto nativo do PDF, sem OCR).

## Itens confirmados

| Item | Valor | Onde |
|---|---|---|
| Cargo | Analista Administrativo — grupo Analista de Controle Administrativo (ANA) | Anexo II; Errata 01 item 5 |
| Lotação / vagas | Florianópolis/São José — 1+CR ampla, CR PcD | Errata 01, p. 9 |
| Subsídio | R$ 12.300,00 | Errata 01, p. 8 |
| Requisito | Curso superior (qualquer área) → **Gestão Pública habilita** | Anexo II; Errata 01, p. 9 |
| Etapas | Objetiva (eliminatória/classificatória); Títulos (facultativa, classificatória); Exame toxicológico (eliminatório, na nomeação) | item 1.7, p. 1 |
| Data da prova | 14/02/2027, 4 h; portões 13h15–14h00; prova 14h15–18h15; saída a partir de 16h15 | item 7.7, p. 12 |
| Matriz | 60 questões, 5 alternativas, 1 ponto cada: LP 6 · RLM 6 · Noções de Adm. Pública 6 · Legislação Ambiental 6 · Específicos 36 | item 7.1, p. 12 |
| Mínimos (eliminatórios) | ≥ 50% em Conhecimentos Gerais (9 de 18) **e** ≥ 50% em Conhecimentos Específicos (21 de 42) | item 7.3.1, p. 12 |
| Anulação | Questão anulada conta como correta para todos | item 17.7 |
| Nota final | NF = NPO + NPT (0 a 66) | item 16.1 |
| Desempate | Específicos → Leg. Ambiental → Adm. Pública → Português → RLM → jurado → idade | item 15.2 |
| Títulos | Doutorado 1,8; Mestrado 1,2; Especialização (≥ 360 h) 0,6; Experiência 0,6/ano até 2,4; total 6,0 | item 14.2, p. 18 |
| Títulos — condição | Área do grupo ANA **e** relação direta com as atribuições (Anexo III); experiência deve demonstrar relação com as atribuições | itens 14.3.1 e 14.3.2 (Errata 01) |
| Envio de títulos | 18/02/2027 08h a 24/02/2027 23h59, na Área do Candidato | item 14.2 |
| Inscrições | 13/11 a **14/12/2026**; pagamento até **15/12/2026** | Anexo I, p. 30 |
| Locais de prova | publicados em 04/02/2027 | item 7.6 |
| Conteúdo programático | Anexo V (nível superior), p. 58–61 | Anexo V |

A premissa provisória do CLAUDE.md (6/6/6/6/36) **foi confirmada** pelo item 7.1. A Errata 01 e a resposta às impugnações não alteraram a matriz nem o Anexo V.

## Observações

1. Divergência redacional sem efeito: o edital consolidado traz "Conclusão de Curso Superior em qualquer área. [errata n.º 01]" e o "Leia-se" da Errata 01 traz "Conclusão de Curso Superior.". As duas redações aceitam Gestão Pública.
2. Legislação ambiental do cargo ANA é **mais curta** que a do grupo ANF: CF art. 225, LC 140/2011, Lei 6.938/1981, Lei estadual 14.675/2009 (só Títulos I e II) e Lei estadual 17.354/2017. Leis como 15.190/2025, 9.605, 12.651 e 9.985 **não** caem para este cargo.
3. Prova de títulos da Ana (pós em RH e 5 anos de serviço público) **não foi pontuada**: depende de a banca reconhecer a área e a relação com as atribuições, e de a experiência ser de nível superior. O app mostra os critérios, não uma nota.

## Programa extraído

O texto oficial de cada tópico foi recortado **literalmente** do Anexo V por `scripts/build_edital.py` e está em `data/edital.json` (65 tópicos, 94 subtópicos, cada um com página). O teste `src/tests/edital.test.ts` confere que todo trecho existe no PDF e que os hashes batem.

| Disciplina | Questões | Tópicos | Páginas |
|---|---|---|---|
| Língua Portuguesa | 6 | 9 | 58 |
| Raciocínio Lógico-Matemático | 6 | 9 | 58 |
| Noções de Administração Pública | 6 | 11 | 58–59 |
| Legislação Ambiental Aplicada (ANA) | 6 | 5 | 59–60 |
| Conhecimentos Específicos — Analista Administrativo | 36 | 31 | 60–61 |

## Como atualizar se sair nova errata

1. Baixe o PDF em concursos.furb.br e salve em `sources/` com data no nome.
2. Se o edital consolidado for republicado, substitua o arquivo, gere o texto com `pdftotext -layout` e ajuste os nomes em `scripts/build_edital.py`.
3. Rode `npm run edital` e `npm test`. Se algum marcador de tópico não for encontrado, o script para com erro: assim nada é inventado.
