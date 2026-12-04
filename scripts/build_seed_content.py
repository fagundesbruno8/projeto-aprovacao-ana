"""Conteúdo inicial (rascunho gerado por IA, conferido contra o texto do Planalto em 03/12/2026).
Tudo entra como 'rascunho' / 'pending' — a Ana deve revisar antes de validar.
Uso: python3 -I scripts/build_seed_content.py <projeto>"""
import json, sys
from pathlib import Path

P = "https://www.planalto.gov.br/ccivil_03/"
L9784 = P + "leis/l9784.htm"; L12527 = P + "_ato2011-2014/2011/lei/l12527.htm"; L4320 = P + "leis/l4320.htm"
LC101 = P + "leis/lcp/lcp101.htm"; L14133 = P + "_ato2019-2022/2021/lei/l14133.htm"; L8429 = P + "leis/l8429.htm"
L13709 = P + "_ato2015-2018/2018/lei/l13709.htm"; L6938 = P + "leis/l6938.htm"; LC140 = P + "leis/lcp/lcp140.htm"
CF = P + "constituicao/constituicao.htm"
EDITAL = "https://anexos-r2.selecao.net.br/uploads/342/concursos/584/anexos/6e92d322-854e-4590-8338-b953838877ff.pdf"
def r(url, loc): return {"url": url, "locator": loc}

M = []
def mat(id, topic, kind, title, body, refs):
    M.append({"id": "seed-m-" + id, "topicId": topic, "kind": kind, "title": title, "body": body.strip(), "sourceRefs": refs, "validation": "rascunho", "origin": "ai_original"})

mat("9784-teoria", "ce-16", "teoria", "Lei 9.784/1999 — prazos e recursos que mais caem", """
Princípios (art. 2º): legalidade, finalidade, motivação, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, segurança jurídica, interesse público e eficiência.

Prazos-chave:
• Prazo geral para atos do órgão e dos administrados, sem disposição específica: 5 dias, salvo força maior (art. 24).
• Decisão após concluída a instrução: até 30 dias, prorrogáveis por igual período com motivação expressa (art. 49).
• Recurso: cabe por razões de legalidade e de mérito (art. 56). É dirigido à autoridade que decidiu; se ela não reconsiderar em 5 dias, encaminha à autoridade superior (art. 56, §1º).
• Prazo para interpor recurso: 10 dias, contados da ciência ou divulgação oficial da decisão (art. 59).
• Prazo para decidir o recurso: até 30 dias a partir do recebimento dos autos, quando a lei não fixar outro (art. 59, §1º).
• Decadência: a Administração tem 5 anos para anular atos com efeitos favoráveis ao destinatário, contados da prática do ato, salvo comprovada má-fé (art. 54).

Órgão do recurso (art. 64): pode confirmar, modificar, anular ou revogar, total ou parcialmente, a decisão recorrida.
Revisão (art. 65): processos de que resultem sanções podem ser revistos a qualquer tempo, de ofício ou a pedido, diante de fatos novos ou circunstâncias relevantes que justifiquem a inadequação da sanção.

Pegadinhas comuns: confundir recurso (10 dias) com reconsideração (5 dias); achar que a decadência do art. 54 alcança casos de má-fé; esquecer que a revisão do art. 65 é para processos sancionatórios.
""", [r(L9784, "arts. 2º, 24, 49, 54, 56, 59, 64 e 65")])

mat("9784-mapa", "ce-16", "mapa", "Mapa mental — Processo administrativo federal", """
Lei 9.784/1999
  Princípios (art. 2º)
    legalidade · finalidade · motivação
    razoabilidade · proporcionalidade · moralidade
    ampla defesa · contraditório · segurança jurídica
    interesse público · eficiência
  Prazos
    geral: 5 dias (art. 24)
    decidir: 30 dias + 30 motivados (art. 49)
    recurso: 10 dias (art. 59)
      reconsideração: 5 dias (art. 56 §1º)
      julgar recurso: 30 dias (art. 59 §1º)
    anular ato favorável: 5 anos, salvo má-fé (art. 54)
  Recurso
    legalidade e mérito (art. 56)
    confirmar · modificar · anular · revogar (art. 64)
  Revisão de sanções
    a qualquer tempo, fatos novos (art. 65)
""", [r(L9784, "arts. 2º, 24, 49, 54, 56, 59, 64 e 65")])

mat("aposentadoria-exemplo", "ce-16", "exemplo", "Exemplo do serviço público — processo de aposentadoria", """
Use sua rotina no setor de aposentadoria para fixar a Lei 9.784/1999 (aplicada aqui como referência federal; no Estado, confira também a norma estadual de processo administrativo, se houver):
• Instrução: juntada de certidões de tempo de contribuição e documentos funcionais é a fase de instrução; concluída, conta o prazo para decidir.
• Motivação: o indeferimento de um pedido precisa indicar fatos e fundamentos jurídicos.
• Recurso: o servidor que discorda pode recorrer por razões de legalidade e de mérito; a autoridade que decidiu pode reconsiderar antes de encaminhar ao superior.
• Decadência: se um ato favorável foi praticado com erro (sem má-fé do beneficiário), a anulação fica sujeita ao prazo de 5 anos do art. 54.
Atenção: este exemplo é didático. Regras específicas de aposentadoria (ex.: registro pelo Tribunal de Contas) não estão no recorte do edital e não devem ser estudadas agora.
""", [r(L9784, "arts. 38, 49, 50, 54 e 56")])

mat("lai-resumo", "ce-13", "resumo", "LAI (Lei 12.527/2011) — resumo de prazos e diretrizes", """
Diretrizes (art. 3º): publicidade como preceito geral e sigilo como exceção; divulgação de informações de interesse público independentemente de solicitação (transparência ativa); uso de tecnologia da informação; cultura de transparência; controle social.

Pedido de acesso (art. 11): acesso imediato à informação disponível; não sendo possível, prazo não superior a 20 dias, prorrogável por mais 10 dias mediante justificativa expressa, com ciência ao requerente.

Recurso (art. 15): 10 dias a contar da ciência do indeferimento.

Classificação de sigilo — prazos máximos contados da produção (art. 24, §1º): ultrassecreta 25 anos; secreta 15 anos; reservada 5 anos.

Ligação com o edital: o mesmo tema aparece em Noções de Administração Pública (transparência ativa/passiva, controle social, accountability).
""", [r(L12527, "arts. 3º, 11, 15 e 24")])

mat("4320-teoria", "ce-22", "teoria", "Execução da despesa — empenho, liquidação e pagamento (Lei 4.320/1964)", """
Estágios da despesa:
1. Empenho (art. 58): ato da autoridade competente que cria para o Estado obrigação de pagamento, pendente ou não de implemento de condição. É vedada despesa sem prévio empenho (art. 60).
2. Liquidação (art. 63): verificação do direito adquirido pelo credor, com base nos títulos e documentos comprobatórios do crédito.
3. Pagamento (arts. 62, 64 e 65): só é efetuado quando ordenado após a regular liquidação; a ordem de pagamento é o despacho da autoridade competente determinando que a despesa seja paga; é feito por tesouraria/pagadoria ou bancos credenciados e, excepcionalmente, por adiantamento.

Regime (art. 35): pertencem ao exercício as receitas nele arrecadadas (regime de caixa) e as despesas nele legalmente empenhadas (regime de competência).
Restos a pagar (art. 36): despesas empenhadas mas não pagas até 31 de dezembro, distinguindo processadas (já liquidadas) e não processadas.
Princípios citados no art. 2º: unidade, universalidade e anualidade.
""", [r(L4320, "arts. 2º, 35, 36, 58, 60, 62, 63, 64 e 65")])

mat("creditos-resumo", "ce-20", "resumo", "Créditos adicionais (Lei 4.320/1964, art. 41)", """
• Suplementares: reforço de dotação orçamentária já existente.
• Especiais: despesas sem dotação orçamentária específica.
• Extraordinários: despesas urgentes e imprevistas (guerra, comoção intestina ou calamidade pública).
Dica de prova: "reforço" → suplementar; "não há dotação" → especial; "urgente e imprevisível" → extraordinário.
""", [r(L4320, "art. 41")])

mat("lrf-resumo", "ce-24", "resumo", "LRF — limites de despesa com pessoal", """
Limites globais sobre a receita corrente líquida (art. 19): União 50%; Estados 60%; Municípios 60%.
Repartição nos Estados (art. 20, II): Legislativo (incluído o TCE) 3%; Judiciário 6%; Executivo 49%; Ministério Público 2%.
Alerta do Tribunal de Contas: quando a despesa ultrapassa 90% do limite (art. 59, §1º, II).
Limite prudencial: acima de 95% do limite ficam vedadas as condutas do art. 22, parágrafo único.
Excesso sobre o limite (art. 23): eliminar o percentual excedente nos dois quadrimestres seguintes, sendo pelo menos um terço no primeiro.
""", [r(LC101, "arts. 19, 20, 22, 23 e 59")])

mat("14133-resumo", "ce-26", "resumo", "Lei 14.133/2021 — fases, modalidades e critérios", """
Fases, em sequência (art. 17): preparatória → divulgação do edital → apresentação de propostas e lances (quando for o caso) → julgamento → habilitação → recursal → homologação.
Repare: a regra é julgar ANTES de habilitar.

Modalidades (art. 28): pregão, concorrência, concurso, leilão e diálogo competitivo. (Tomada de preços e convite não existem na lei nova.)

Critérios de julgamento (art. 33): menor preço; maior desconto; melhor técnica ou conteúdo artístico; técnica e preço; maior lance (leilão); maior retorno econômico.

Princípios (art. 5º) incluem, além dos clássicos LIMPE: interesse público, probidade, igualdade, planejamento, transparência, eficácia, segregação de funções, motivação, vinculação ao edital, julgamento objetivo, segurança jurídica, razoabilidade, competitividade, proporcionalidade, celeridade, economicidade e desenvolvimento nacional sustentável.
""", [r(L14133, "arts. 5º, 17, 28 e 33")])

mat("14133-mapa", "ce-26", "mapa", "Mapa mental — Licitação na Lei 14.133/2021", """
Licitação (Lei 14.133/2021)
  Fases (art. 17)
    preparatória
    divulgação do edital
    propostas e lances
    julgamento
    habilitação
    recursal
    homologação
  Modalidades (art. 28)
    pregão
    concorrência
    concurso
    leilão
    diálogo competitivo
  Critérios (art. 33)
    menor preço · maior desconto
    melhor técnica ou conteúdo artístico
    técnica e preço
    maior lance (leilão)
    maior retorno econômico
""", [r(L14133, "arts. 17, 28 e 33")])

mat("improbidade-resumo", "ce-12", "resumo", "Improbidade após a Lei 14.230/2021", """
• Só há improbidade com conduta DOLOSA tipificada nos arts. 9º, 10 e 11 (art. 1º, §1º). Dolo = vontade livre e consciente de alcançar o resultado ilícito; não basta a voluntariedade (art. 1º, §2º).
• Art. 9º: enriquecimento ilícito. Art. 10: lesão ao erário (perda patrimonial efetiva e comprovada). Art. 11: violação de princípios (deveres de honestidade, imparcialidade e legalidade), nas condutas enumeradas.
• Sanções (art. 12): suspensão de direitos políticos até 14 anos (art. 9º) e até 12 anos (art. 10); no art. 11 não há suspensão de direitos políticos. Proibição de contratar: até 14, 12 e 4 anos, respectivamente.
• Prescrição: 8 anos (art. 23).
""", [r(L8429, "arts. 1º, 9º, 10, 11, 12 e 23")])

mat("lgpd-resumo", "ce-14", "resumo", "LGPD no setor público — essencial", """
Definições (art. 5º): dado pessoal = informação relacionada a pessoa natural identificada ou identificável; dado sensível = origem racial ou étnica, convicção religiosa, opinião política, filiação sindical ou a organização religiosa, filosófica ou política, saúde, vida sexual, genético ou biométrico; titular = pessoa natural a quem se referem os dados; controlador = a quem competem as decisões sobre o tratamento.
Princípios (art. 6º): boa-fé + finalidade, adequação, necessidade, livre acesso, qualidade dos dados, transparência, segurança, prevenção, não discriminação, responsabilização e prestação de contas.
Bases legais (art. 7º): 10 hipóteses; para o poder público destacam-se o cumprimento de obrigação legal (inciso II) e a execução de políticas públicas (inciso III).
Poder público (art. 23): tratamento para atender à finalidade pública, na persecução do interesse público, para executar competências legais.
Encarregado (art. 41): o controlador deve indicar encarregado pelo tratamento de dados.
""", [r(L13709, "arts. 5º, 6º, 7º, 23 e 41")])

mat("225-resumo", "lea-01", "resumo", "CF/88, art. 225 — meio ambiente", """
Caput: todos têm direito ao meio ambiente ecologicamente equilibrado, bem de uso comum do povo e essencial à sadia qualidade de vida; cabe ao Poder Público e à coletividade defendê-lo e preservá-lo para as presentes e futuras gerações.
§1º: incumbências do Poder Público — ex.: exigir estudo prévio de impacto ambiental (com publicidade) para obra ou atividade potencialmente causadora de significativa degradação (inciso IV); proteger fauna e flora, vedadas práticas que submetam animais a crueldade (inciso VII).
§3º: condutas lesivas sujeitam pessoas físicas ou jurídicas a sanções penais e administrativas, independentemente da obrigação de reparar os danos (tríplice responsabilidade).
§4º: são patrimônio nacional a Floresta Amazônica brasileira, a Mata Atlântica, a Serra do Mar, o Pantanal Mato-Grossense e a Zona Costeira.
Revise a redação completa no Planalto: o artigo recebeu emendas (ex.: §7º e inciso VIII do §1º).
""", [r(CF, "art. 225")])

mat("lc140-resumo", "lea-02", "resumo", "LC 140/2011 — cooperação e competência", """
Objetivos (art. 3º): proteger o meio ambiente com gestão descentralizada, democrática e eficiente; garantir equilíbrio entre desenvolvimento e proteção; harmonizar políticas evitando sobreposição e conflitos; garantir uniformidade da política ambiental respeitando peculiaridades regionais e locais.
Instrumentos de cooperação (art. 4º): consórcios públicos; convênios e acordos de cooperação técnica (podem ter prazo indeterminado); Comissão Tripartite Nacional, Comissões Tripartites Estaduais e Comissão Bipartite do DF; fundos públicos e privados e outros instrumentos econômicos; delegação de atribuições; delegação da execução de ações administrativas.
Licenciamento por um único ente (art. 13): os demais podem se manifestar, de forma não vinculante.
Auto de infração (art. 17): compete ao órgão responsável pelo licenciamento; os demais entes podem fiscalizar, mas prevalece o auto lavrado pelo órgão licenciador (§3º).
""", [r(LC140, "arts. 3º, 4º, 13 e 17")])

mat("6938-mapa", "lea-03", "mapa", "Mapa mental — PNMA e SISNAMA (Lei 6.938/1981)", """
Lei 6.938/1981
  Objetivo (art. 2º)
    preservação, melhoria e recuperação da qualidade ambiental
  SISNAMA (art. 6º)
    órgão superior: Conselho de Governo
    consultivo e deliberativo: CONAMA
    órgão central
    executores: IBAMA e ICMBio
    seccionais: órgãos/entidades estaduais (ex.: IMA/SC)
    locais: órgãos/entidades municipais
  Instrumentos (art. 9º) — exemplos
    padrões de qualidade ambiental
    zoneamento ambiental
    avaliação de impactos ambientais
    licenciamento e revisão de atividades poluidoras
""", [r(L6938, "arts. 2º, 6º e 9º")])

mat("logica-teoria", "rlm-07", "teoria", "Negações e equivalências que a FURB costuma cobrar", """
Negação de "e": ~(p ∧ q) ≡ ~p ∨ ~q. Ex.: "Ana estuda e trabalha" → "Ana não estuda ou não trabalha".
Negação de "ou": ~(p ∨ q) ≡ ~p ∧ ~q.
Negação do condicional: ~(p → q) ≡ p ∧ ~q. Ex.: "Se chove, levo guarda-chuva" → "Chove e não levo guarda-chuva".
Equivalências do condicional: p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q.
Negação de "todo A é B": "algum A não é B". Negação de "nenhum A é B": "algum A é B".
Condicional só é falso quando o antecedente é verdadeiro e o consequente é falso.
""", [r(EDITAL, "Anexo V, p. 58 — Lógica proposicional e argumentação")])

mat("crase-resumo", "lp-06", "resumo", "Crase — regras essenciais", """
Crase = fusão da preposição "a" com o artigo "a(s)" ou com o "a" inicial de aquele(s), aquela(s), aquilo.
Ocorre: antes de palavra feminina que admite artigo, quando o termo regente exige "a" (ex.: "Refiro-me à servidora").
Não ocorre: antes de masculino, de verbo, de pronomes pessoais e da maioria dos de tratamento, entre palavras repetidas ("cara a cara"), antes de "uma" indefinido.
Locuções femininas adverbiais, prepositivas e conjuntivas levam acento: "às vezes", "à medida que", "à custa de".
Teste prático: troque a palavra feminina por uma masculina — se surgir "ao", há crase.
""", [r(EDITAL, "Anexo V, p. 58 — Emprego do sinal indicativo de crase")])

Q = []
def q(id, subj, topics, stem, opts, correct, expl, distr, refs, diff=2):
    assert len(opts) == 5 and len(distr) == 4 and 0 <= correct <= 4
    Q.append({"id": "seed-q-" + id, "subjectId": subj, "topicIds": topics, "stem": stem, "options": opts, "correctOption": correct,
              "explanation": expl, "distractors": distr, "origin": "ai_original", "sourceRefs": refs, "difficulty": diff})

q("9784-1", "ce", ["ce-16"], "Segundo a Lei n.º 9.784/1999, salvo disposição legal específica, o prazo para interposição de recurso administrativo é de:",
  ["5 dias, contados da decisão.", "10 dias, contados da ciência ou divulgação oficial da decisão recorrida.", "15 dias, contados da publicação.", "30 dias, contados do recebimento dos autos.", "5 anos, contados da prática do ato."], 1,
  "Art. 59: salvo disposição legal específica, é de dez dias o prazo para interposição de recurso, contado da ciência ou divulgação oficial da decisão.",
  ["5 dias é o prazo para a autoridade reconsiderar (art. 56, §1º) e o prazo geral do art. 24, não o de recurso.", "15 dias não aparece na Lei 9.784 para recurso.", "30 dias é o prazo para DECIDIR o recurso (art. 59, §1º).", "5 anos é o prazo decadencial para anular atos favoráveis (art. 54)."],
  [r(L9784, "art. 59")], 1)
q("9784-2", "ce", ["ce-16"], "De acordo com a Lei n.º 9.784/1999, o direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os destinatários:",
  ["é imprescritível, por se tratar de nulidade.", "decai em 10 anos, contados da publicação do ato.", "decai em 5 anos, contados da data em que foram praticados, salvo comprovada má-fé.", "decai em 5 anos em qualquer hipótese, inclusive com má-fé.", "prescreve em 2 anos, contados da ciência do vício."], 2,
  "Art. 54: decai em cinco anos, contados da data em que foram praticados, salvo comprovada má-fé.",
  ["Há prazo decadencial expresso no art. 54.", "Não é 10 anos nem contado da publicação.", "A má-fé comprovada afasta a decadência.", "Não há prazo de 2 anos nem contagem a partir da ciência."],
  [r(L9784, "art. 54")], 2)
q("9784-3", "nap", ["nap-05"], "Na Lei n.º 9.784/1999, o recurso administrativo é dirigido à autoridade que proferiu a decisão, a qual, se não a reconsiderar, encaminhará o recurso à autoridade superior no prazo de:",
  ["24 horas.", "3 dias.", "5 dias.", "10 dias.", "30 dias."], 2,
  "Art. 56, §1º: se não reconsiderar no prazo de cinco dias, encaminhará à autoridade superior.",
  ["Não há prazo de 24 horas para isso.", "3 dias não é o prazo legal.", "10 dias é o prazo para interpor o recurso (art. 59).", "30 dias é o prazo para decidir (arts. 49 e 59, §1º)."],
  [r(L9784, "art. 56, §1º")], 2)
q("lai-1", "ce", ["ce-13"], "Conforme a Lei n.º 12.527/2011, não sendo possível conceder o acesso imediato à informação, o órgão deverá atender ao pedido em prazo não superior a:",
  ["10 dias, prorrogáveis por mais 10.", "15 dias, improrrogáveis.", "20 dias, prorrogáveis por mais 10 dias mediante justificativa expressa.", "30 dias, prorrogáveis por mais 30.", "5 dias úteis."], 2,
  "Art. 11, §§1º e 2º: prazo não superior a 20 dias, prorrogável por mais 10 mediante justificativa expressa, cientificado o requerente.",
  ["10 dias é o prazo de recurso (art. 15) e da prorrogação, não o prazo principal.", "Não há prazo de 15 dias improrrogáveis.", "30+30 confunde com a Lei 9.784.", "Não há prazo de 5 dias úteis na LAI para isso."],
  [r(L12527, "art. 11")], 1)
q("lai-2", "nap", ["nap-07"], "Na Lei de Acesso à Informação, o prazo máximo de restrição de acesso de uma informação classificada como secreta é de:",
  ["5 anos.", "10 anos.", "15 anos.", "25 anos.", "50 anos."], 2,
  "Art. 24, §1º: ultrassecreta 25 anos; secreta 15 anos; reservada 5 anos.",
  ["5 anos é para reservada.", "10 anos não é uma das categorias.", "25 anos é para ultrassecreta.", "50 anos não existe como prazo de classificação."],
  [r(L12527, "art. 24, §1º")], 2)
q("4320-1", "ce", ["ce-22"], "Segundo a Lei n.º 4.320/1964, a verificação do direito adquirido pelo credor, tendo por base os títulos e documentos comprobatórios do respectivo crédito, corresponde ao estágio da despesa denominado:",
  ["empenho.", "fixação.", "liquidação.", "ordem de pagamento.", "inscrição em restos a pagar."], 2,
  "Art. 63: a liquidação consiste na verificação do direito adquirido pelo credor com base nos títulos e documentos comprobatórios.",
  ["Empenho cria a obrigação de pagamento (art. 58).", "Fixação é a etapa de planejamento (autorização na LOA), não a verificação do direito do credor.", "Ordem de pagamento é o despacho que determina o pagamento (art. 64).", "Restos a pagar são despesas empenhadas e não pagas até 31/12 (art. 36)."],
  [r(L4320, "arts. 58, 63, 64 e 36")], 1)
q("4320-2", "ce", ["ce-20"], "Créditos adicionais destinados a despesas para as quais não haja dotação orçamentária específica são classificados, pela Lei n.º 4.320/1964, como:",
  ["suplementares.", "especiais.", "extraordinários.", "complementares.", "emergenciais."], 1,
  "Art. 41, II: especiais, destinados a despesas sem dotação orçamentária específica.",
  ["Suplementares reforçam dotação existente (inciso I).", "Extraordinários são para despesas urgentes e imprevistas (inciso III).", "'Complementares' não é espécie legal de crédito adicional.", "'Emergenciais' não é espécie legal de crédito adicional."],
  [r(L4320, "art. 41")], 1)
q("4320-3", "ce", ["ce-22"], "Consideram-se restos a pagar, nos termos da Lei n.º 4.320/1964:",
  ["as receitas lançadas e não arrecadadas até 31 de dezembro.", "as despesas empenhadas, mas não pagas até o dia 31 de dezembro, distinguindo-se as processadas das não processadas.", "as despesas liquidadas e pagas após o encerramento do exercício.", "as dotações não utilizadas, que se transferem automaticamente ao exercício seguinte.", "as despesas sem empenho realizadas em caráter de urgência."], 1,
  "Art. 36: restos a pagar são as despesas empenhadas mas não pagas até 31 de dezembro, distinguindo processadas e não processadas.",
  ["Receita não arrecadada não é resto a pagar (é dívida ativa, se for o caso).", "Despesa paga não é resto a pagar.", "Dotações não utilizadas não se transferem como restos a pagar.", "Despesa sem prévio empenho é vedada (art. 60)."],
  [r(L4320, "arts. 36 e 60")], 2)
q("lrf-1", "ce", ["ce-24"], "Pela Lei Complementar n.º 101/2000, no âmbito dos Estados, o limite de despesa total com pessoal do Poder Executivo corresponde a qual percentual da receita corrente líquida?",
  ["60%.", "50%.", "49%.", "6%.", "3%."], 2,
  "Art. 20, II, c: 49% para o Executivo estadual. O limite global do Estado é 60% (art. 19, II).",
  ["60% é o limite global do Estado (art. 19, II).", "50% é o limite global da União (art. 19, I).", "6% é o do Judiciário estadual (art. 20, II, b).", "3% é o do Legislativo estadual, incluído o TCE (art. 20, II, a)."],
  [r(LC101, "arts. 19 e 20")], 2)
q("lrf-2", "ce", ["ce-23"], "Segundo a LRF, se a despesa total com pessoal de um Poder ultrapassar o limite, o percentual excedente deverá ser eliminado:",
  ["no mesmo quadrimestre.", "nos dois quadrimestres seguintes, sendo pelo menos um terço no primeiro.", "em até 12 meses, sem percentual mínimo.", "nos três quadrimestres seguintes, metade no primeiro.", "até o final do mandato do chefe do Poder."], 1,
  "Art. 23: eliminar nos dois quadrimestres seguintes, sendo pelo menos um terço no primeiro.",
  ["Não precisa ser no mesmo quadrimestre.", "Há prazo e percentual mínimo definidos.", "São dois quadrimestres, com um terço no primeiro.", "Não há regra vinculada ao mandato."],
  [r(LC101, "art. 23")], 2)
q("14133-1", "ce", ["ce-26"], "Na Lei n.º 14.133/2021, como regra, a fase de habilitação ocorre:",
  ["antes da divulgação do edital.", "antes da apresentação de propostas.", "depois do julgamento das propostas.", "depois da homologação.", "simultaneamente à fase preparatória."], 2,
  "Art. 17: a sequência é preparatória, divulgação do edital, propostas e lances, julgamento, habilitação, recursal e homologação.",
  ["A divulgação do edital vem antes; habilitação não precede o edital.", "Propostas vêm antes do julgamento e da habilitação.", "Homologação é a última fase.", "A fase preparatória é a primeira e distinta da habilitação."],
  [r(L14133, "art. 17")], 1)
q("14133-2", "ce", ["ce-25"], "São modalidades de licitação previstas na Lei n.º 14.133/2021:",
  ["concorrência, tomada de preços, convite, concurso e leilão.", "pregão, concorrência, concurso, leilão e diálogo competitivo.", "pregão, convite, concurso, leilão e credenciamento.", "concorrência, pregão, registro de preços, leilão e concurso.", "pregão, concorrência, pré-qualificação, concurso e leilão."], 1,
  "Art. 28: pregão, concorrência, concurso, leilão e diálogo competitivo.",
  ["Tomada de preços e convite eram da Lei 8.666/1993.", "Convite não existe na lei nova; credenciamento é instrumento auxiliar.", "Registro de preços é instrumento auxiliar, não modalidade.", "Pré-qualificação é instrumento auxiliar, não modalidade."],
  [r(L14133, "art. 28")], 1)
q("improb-1", "ce", ["ce-12"], "Após as alterações da Lei n.º 14.230/2021, a configuração de ato de improbidade administrativa previsto nos arts. 9º, 10 e 11 da Lei n.º 8.429/1992 exige:",
  ["culpa grave ou dolo.", "apenas a voluntariedade do agente.", "conduta dolosa, entendida como vontade livre e consciente de alcançar o resultado ilícito tipificado.", "dano ao erário em qualquer hipótese.", "condenação criminal prévia."], 2,
  "Art. 1º, §§1º e 2º: consideram-se atos de improbidade as condutas dolosas; dolo é a vontade livre e consciente de alcançar o resultado ilícito, não bastando a voluntariedade.",
  ["A modalidade culposa foi suprimida pela Lei 14.230/2021.", "A lei diz expressamente que não basta a voluntariedade (§2º).", "O art. 11 não exige dano ao erário.", "Não se exige condenação criminal prévia."],
  [r(L8429, "art. 1º, §§1º e 2º")], 2)
q("improb-2", "nap", ["nap-09"], "Pela redação vigente da Lei n.º 8.429/1992, a ação para aplicação das sanções de improbidade prescreve em:",
  ["5 anos.", "8 anos.", "10 anos.", "12 anos.", "É imprescritível."], 1,
  "Art. 23: a ação prescreve em 8 anos, contados da ocorrência do fato ou, nas infrações permanentes, do dia em que cessou a permanência.",
  ["5 anos era a regra anterior para mandatários (redação antiga).", "10 anos não é o prazo vigente.", "12 anos é limite de suspensão de direitos políticos no art. 10, não prescrição.", "A ação sancionatória prescreve; a imprescritibilidade discutida no STF refere-se ao ressarcimento por ato doloso."],
  [r(L8429, "art. 23")], 2)
q("lgpd-1", "ce", ["ce-14"], "Para a LGPD, dado pessoal sensível NÃO inclui, por si só, o dado sobre:",
  ["origem racial ou étnica.", "convicção religiosa.", "filiação a sindicato.", "endereço residencial.", "dado biométrico vinculado a pessoa natural."], 3,
  "Art. 5º, II lista origem racial/étnica, convicção religiosa, opinião política, filiação sindical ou a organização religiosa, filosófica ou política, saúde, vida sexual, dado genético ou biométrico. Endereço é dado pessoal, mas não sensível.",
  ["Origem racial ou étnica é sensível.", "Convicção religiosa é sensível.", "Filiação a sindicato é sensível.", "Biométrico vinculado a pessoa natural é sensível."],
  [r(L13709, "art. 5º, I e II")], 1)
q("lgpd-2", "nap", ["nap-11"], "Na LGPD, a pessoa natural ou jurídica, de direito público ou privado, a quem competem as decisões referentes ao tratamento de dados pessoais é o:",
  ["titular.", "operador.", "encarregado.", "controlador.", "agente de fiscalização."], 3,
  "Art. 5º, VI: controlador é a quem competem as decisões referentes ao tratamento.",
  ["Titular é a pessoa natural a quem se referem os dados.", "Operador realiza o tratamento em nome do controlador.", "Encarregado é o canal de comunicação indicado pelo controlador (art. 41).", "'Agente de fiscalização' não é figura definida no art. 5º."],
  [r(L13709, "art. 5º")], 1)
q("225-1", "lea", ["lea-01"], "Nos termos do art. 225, §4º, da Constituição Federal, NÃO figura entre os biomas/regiões declarados patrimônio nacional:",
  ["a Floresta Amazônica brasileira.", "a Mata Atlântica.", "a Serra do Mar.", "o Cerrado.", "a Zona Costeira."], 3,
  "O §4º lista Floresta Amazônica brasileira, Mata Atlântica, Serra do Mar, Pantanal Mato-Grossense e Zona Costeira. O Cerrado e a Caatinga não constam do texto.",
  ["Floresta Amazônica consta do §4º.", "Mata Atlântica consta do §4º.", "Serra do Mar consta do §4º.", "Zona Costeira consta do §4º."],
  [r(CF, "art. 225, §4º")], 2)
q("225-2", "lea", ["lea-01"], "Conforme o art. 225, §3º, da CF/88, as condutas e atividades lesivas ao meio ambiente sujeitarão os infratores:",
  ["apenas a sanções administrativas, se pessoa jurídica.", "a sanções penais e administrativas, independentemente da obrigação de reparar os danos causados.", "somente à reparação civil, se houver dolo.", "a sanções penais apenas quando pessoas físicas.", "a sanções administrativas, que substituem a reparação do dano."], 1,
  "§3º: pessoas físicas ou jurídicas sujeitam-se a sanções penais e administrativas, independentemente da obrigação de reparar os danos (tríplice responsabilização).",
  ["Pessoa jurídica também pode sofrer sanção penal.", "A reparação independe de dolo e não é a única consequência.", "Pessoas jurídicas também respondem penalmente.", "Sanção administrativa não substitui a reparação."],
  [r(CF, "art. 225, §3º")], 1)
q("6938-1", "lea", ["lea-03"], "No SISNAMA, estruturado pela Lei n.º 6.938/1981, os órgãos ou entidades estaduais responsáveis pela execução de programas, projetos e pelo controle e fiscalização de atividades capazes de provocar a degradação ambiental são os órgãos:",
  ["superiores.", "centrais.", "executores.", "seccionais.", "locais."], 3,
  "Art. 6º, V: órgãos seccionais são os órgãos ou entidades estaduais. O IMA/SC atua nessa posição.",
  ["Órgão superior é o Conselho de Governo.", "Órgão central é o órgão federal de coordenação.", "Executores são IBAMA e ICMBio.", "Locais são os órgãos municipais."],
  [r(L6938, "art. 6º")], 1)
q("6938-2", "lea", ["lea-03"], "É instrumento da Política Nacional do Meio Ambiente listado no art. 9º da Lei n.º 6.938/1981:",
  ["o plano diretor municipal.", "o zoneamento ambiental.", "a outorga onerosa do direito de construir.", "o tombamento.", "a desapropriação por interesse social."], 1,
  "Art. 9º, II: zoneamento ambiental. Também são instrumentos padrões de qualidade, avaliação de impactos, licenciamento, entre outros.",
  ["Plano diretor é instrumento da política urbana (Estatuto da Cidade).", "Outorga onerosa é instrumento urbanístico.", "Tombamento protege patrimônio cultural.", "Desapropriação não está no art. 9º."],
  [r(L6938, "art. 9º")], 2)
q("lc140-1", "lea", ["lea-02"], "De acordo com a LC n.º 140/2011, em caso de autos de infração lavrados por mais de um ente sobre o mesmo empreendimento licenciado:",
  ["prevalece o auto do ente que primeiro lavrar.", "prevalece o auto lavrado pelo órgão que detenha a atribuição de licenciamento ou autorização.", "prevalece sempre o auto federal.", "todos os autos são somados.", "o conflito é decidido pelo CONAMA."], 1,
  "Art. 17, §3º: os demais entes podem fiscalizar, prevalecendo o auto de infração lavrado pelo órgão que detenha a atribuição de licenciamento ou autorização.",
  ["A ordem cronológica não define a prevalência.", "Não há prevalência automática da União.", "Não há soma de autos; a lei define qual prevalece.", "O CONAMA não arbitra esse conflito."],
  [r(LC140, "art. 17")], 2)
q("cf37-1", "nap", ["nap-01"], "O art. 37, caput, da Constituição Federal enumera como princípios expressos da Administração Pública:",
  ["legalidade, impessoalidade, moralidade, publicidade e eficiência.", "legalidade, finalidade, motivação, razoabilidade e eficiência.", "supremacia do interesse público, legalidade, moralidade, publicidade e economicidade.", "legalidade, impessoalidade, motivação, publicidade e eficácia.", "legalidade, moralidade, probidade, transparência e eficiência."], 0,
  "Art. 37, caput (redação da EC 19/1998): legalidade, impessoalidade, moralidade, publicidade e eficiência (LIMPE).",
  ["Finalidade, motivação e razoabilidade estão na Lei 9.784 (art. 2º), não no caput do art. 37.", "Supremacia do interesse público é princípio implícito; economicidade está no art. 70.", "Motivação e eficácia não estão no caput do art. 37.", "Probidade e transparência não estão no caput do art. 37."],
  [r(CF, "art. 37, caput")], 1)
q("logica-1", "rlm", ["rlm-07"], "A negação lógica da proposição \"Se o processo foi instruído, então a decisão foi proferida\" é:",
  ["Se o processo não foi instruído, então a decisão não foi proferida.", "O processo foi instruído e a decisão não foi proferida.", "O processo não foi instruído ou a decisão foi proferida.", "Se a decisão não foi proferida, então o processo não foi instruído.", "O processo não foi instruído e a decisão não foi proferida."], 1,
  "~(p → q) ≡ p ∧ ~q.",
  ["É a inversa, que não equivale à negação.", "É equivalente ao próprio condicional (~p ∨ q), não à negação.", "É a contrapositiva, equivalente ao condicional original.", "Nega os dois componentes; não é a negação do condicional."],
  [r(EDITAL, "Anexo V, p. 58")], 1)
q("logica-2", "rlm", ["rlm-07"], "A negação de \"Todo servidor do setor cumpriu a meta\" é:",
  ["Nenhum servidor do setor cumpriu a meta.", "Algum servidor do setor não cumpriu a meta.", "Todo servidor do setor não cumpriu a meta.", "Algum servidor do setor cumpriu a meta.", "Nenhum servidor do setor deixou de cumprir a meta."], 1,
  "A negação de \"todo A é B\" é \"algum A não é B\".",
  ["\"Nenhum\" é a contrária, não a negação.", "\"Todo... não\" equivale a \"nenhum\".", "\"Algum cumpriu\" é compatível com a frase original.", "Equivale à frase original."],
  [r(EDITAL, "Anexo V, p. 58")], 1)
q("porcent-1", "rlm", ["rlm-02"], "Um setor analisou 200 processos em janeiro e 15% a mais em fevereiro. Em março, analisou 10% a menos que em fevereiro. Quantos processos foram analisados em março?",
  ["200", "205", "207", "210", "230"], 2,
  "Fevereiro: 200 × 1,15 = 230. Março: 230 × 0,90 = 207. Aumentos e reduções percentuais sucessivos não se somam.",
  ["Voltar a 200 seria supor que +15% e −10% se anulam.", "205 corresponde a +2,5%, erro de combinar os percentuais pela média.", "210 corresponde a +5% (15 − 10), erro de somar percentuais.", "230 é o valor de fevereiro."],
  [r(EDITAL, "Anexo V, p. 58 — Porcentagem")], 1)
q("crase-1", "lp", ["lp-06"], "Assinale a alternativa em que o sinal indicativo de crase está empregado corretamente:",
  ["O parecer foi entregue à Vossa Senhoria.", "A servidora começou à analisar os processos.", "Refiro-me à norma publicada ontem.", "Ficaram frente à frente na reunião.", "O pedido foi encaminhado à um analista."], 2,
  "\"Referir-se a\" + artigo \"a\" de \"norma\" (feminino) = à.",
  ["Não há crase antes de pronomes de tratamento como Vossa Senhoria.", "Não há crase antes de verbo.", "Não há crase entre palavras repetidas.", "Não há crase antes de \"um\"/\"uma\" indefinidos (e \"um\" é masculino)."],
  [r(EDITAL, "Anexo V, p. 58 — crase")], 1)
q("concord-1", "lp", ["lp-06"], "Assinale a frase correta quanto à concordância verbal segundo a norma-padrão:",
  ["Fazem dois anos que o concurso foi anunciado.", "Houveram muitas inscrições no último dia.", "Devem haver recursos contra o gabarito.", "Existem dúvidas sobre a prova de títulos.", "Faltou dois documentos na inscrição."], 3,
  "\"Existir\" é pessoal e concorda com o sujeito \"dúvidas\".",
  ["\"Fazer\" indicando tempo é impessoal: \"Faz dois anos\".", "\"Haver\" no sentido de existir é impessoal: \"Houve muitas inscrições\".", "O auxiliar de \"haver\" impessoal também fica no singular: \"Deve haver\".", "\"Faltar\" concorda com o sujeito: \"Faltaram dois documentos\"."],
  [r(EDITAL, "Anexo V, p. 58 — Concordância verbal e nominal")], 2)

F = []
def f(id, topic, front, back, refs):
    F.append({"id": "seed-f-" + id, "topicId": topic, "front": front, "back": back, "sourceRefs": refs, "validation": "rascunho", "origin": "ai_original"})
f("1", "ce-16", "Lei 9.784: prazo para interpor recurso?", "10 dias da ciência ou divulgação oficial (art. 59).", [r(L9784, "art. 59")])
f("2", "ce-16", "Lei 9.784: prazo para a autoridade reconsiderar antes de encaminhar o recurso?", "5 dias (art. 56, §1º).", [r(L9784, "art. 56 §1º")])
f("3", "ce-16", "Lei 9.784: prazo para decidir após a instrução?", "Até 30 dias, prorrogáveis por igual período motivadamente (art. 49).", [r(L9784, "art. 49")])
f("4", "ce-16", "Lei 9.784: decadência para anular ato favorável?", "5 anos da prática do ato, salvo comprovada má-fé (art. 54).", [r(L9784, "art. 54")])
f("5", "ce-13", "LAI: prazo de resposta quando não há acesso imediato?", "Até 20 dias, + 10 com justificativa (art. 11).", [r(L12527, "art. 11")])
f("6", "ce-13", "LAI: prazos máximos de sigilo?", "Ultrassecreta 25; secreta 15; reservada 5 anos (art. 24 §1º).", [r(L12527, "art. 24")])
f("7", "ce-22", "Estágios da despesa (Lei 4.320)?", "Empenho (art. 58) → liquidação (art. 63) → pagamento (arts. 62-65).", [r(L4320, "arts. 58-65")])
f("8", "ce-22", "Restos a pagar?", "Despesas empenhadas e não pagas até 31/12; processadas × não processadas (art. 36).", [r(L4320, "art. 36")])
f("9", "ce-20", "Crédito especial × suplementar × extraordinário?", "Especial: sem dotação; suplementar: reforço; extraordinário: urgente e imprevisto (art. 41).", [r(L4320, "art. 41")])
f("10", "ce-24", "LRF: limite global de pessoal do Estado e do Executivo estadual?", "Estado 60% da RCL; Executivo estadual 49% (arts. 19 e 20).", [r(LC101, "arts. 19-20")])
f("11", "ce-24", "LRF: alerta e limite prudencial?", "Alerta acima de 90% do limite (art. 59 §1º II); prudencial acima de 95% (art. 22 p.ú.).", [r(LC101, "arts. 22 e 59")])
f("12", "ce-26", "Lei 14.133: modalidades?", "Pregão, concorrência, concurso, leilão e diálogo competitivo (art. 28).", [r(L14133, "art. 28")])
f("13", "ce-26", "Lei 14.133: ordem julgamento × habilitação?", "Julgamento antes da habilitação (art. 17).", [r(L14133, "art. 17")])
f("14", "ce-12", "Improbidade: elemento subjetivo exigido?", "Dolo (art. 1º §§1º e 2º); não existe mais modalidade culposa.", [r(L8429, "art. 1º")])
f("15", "ce-12", "Improbidade: prazo prescricional?", "8 anos (art. 23).", [r(L8429, "art. 23")])
f("16", "ce-14", "LGPD: quantas bases legais no art. 7º?", "10 hipóteses (incisos I a X).", [r(L13709, "art. 7º")])
f("17", "lea-01", "CF art. 225 §4º: patrimônio nacional?", "Floresta Amazônica, Mata Atlântica, Serra do Mar, Pantanal Mato-Grossense e Zona Costeira.", [r(CF, "art. 225 §4º")])
f("18", "lea-03", "SISNAMA: posição dos órgãos estaduais?", "Órgãos seccionais (Lei 6.938, art. 6º, V).", [r(L6938, "art. 6º")])
f("19", "lea-02", "LC 140: quem lavra o auto de infração?", "O órgão licenciador; seu auto prevalece (art. 17 e §3º).", [r(LC140, "art. 17")])
f("20", "rlm-07", "Negação de p → q?", "p ∧ ~q.", [r(EDITAL, "Anexo V p. 58")])

root = Path(sys.argv[1])

# ---- conteúdo pronto por tópico (scripts/content/*.py) ----
import hashlib, random
sys.path.insert(0, str(root / "scripts" / "content"))
import common  # noqa: E402
for mod in ["lp", "rlm", "nap", "lea", "ce1", "ce2", "ce3"]:
    __import__(mod)
edital_topics = {t["id"] for t in json.loads((root / "data" / "edital.json").read_text())["topics"]}
for t in common.TOPICS:
    assert t["topic"] in edital_topics, t["topic"]
    M.append({"id": f"seed-t-{t['topic']}", "topicId": t["topic"], "kind": "teoria", "title": t["title"], "body": t["body"],
              "sourceRefs": t["refs"], "validation": "rascunho", "origin": "ai_original"})
    for n, q in enumerate(t["questions"], 1):
        Q.append({"id": f"seed-q-{t['topic']}-{n}", "subjectId": t["topic"].split("-")[0], "topicIds": [t["topic"]], "stem": q["stem"],
                  "options": q["options"], "correctOption": q["correctOption"], "explanation": q["explanation"], "distractors": q["distractors"],
                  "origin": "ai_original", "sourceRefs": [q["ref"]] if q["ref"] else t["refs"][:1], "difficulty": q["difficulty"]})

def shuffle_q(q):
    """Embaralha alternativas de forma determinística (por id), mantendo explicações dos distratores alinhadas."""
    wrong = [i for i in range(5) if i != q["correctOption"]]
    dmap = dict(zip(wrong, q["distractors"]))
    order = list(range(5))
    random.Random(int(hashlib.md5(q["id"].encode()).hexdigest(), 16)).shuffle(order)
    q["options"] = [q["options"][i] for i in order]
    q["correctOption"] = order.index(q["correctOption"])
    q["distractors"] = [dmap[i] for i in order if i in dmap]

for q in Q:
    shuffle_q(q)

ids = [q["id"] for q in Q]
assert len(ids) == len(set(ids)), "ids repetidos"
(root / "data" / "seed-content.json").write_text(json.dumps({"version": 2, "generatedAt": "2026-12-03", "notice": "Conteúdo gerado por IA, conferido pontualmente contra Planalto/ALESC; status rascunho/pendente até revisão da usuária.", "materials": M, "questions": Q, "flashcards": F}, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
print(len(M), "materiais,", len(Q), "questões,", len(F), "flashcards; gabaritos:", dict(sorted(Counter("ABCDE"[q["correctOption"]] for q in Q).items())))
