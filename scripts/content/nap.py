from common import T, Q, r

T("nap-01", "CF/88: princípios fundamentais, direitos e Administração Pública", """
PRINCÍPIOS FUNDAMENTAIS (arts. 1º a 4º)
• Fundamentos (art. 1º) — SO-CI-DI-VA-PLU: soberania, cidadania, dignidade da pessoa humana, valores sociais do trabalho e da livre iniciativa, pluralismo político.
• Poderes (art. 2º): Legislativo, Executivo e Judiciário, independentes e harmônicos.
• Objetivos fundamentais (art. 3º) — verbos: construir sociedade livre, justa e solidária; garantir o desenvolvimento nacional; erradicar a pobreza e a marginalização e reduzir desigualdades; promover o bem de todos sem preconceitos.
• Relações internacionais (art. 4º): independência nacional, prevalência dos direitos humanos, autodeterminação dos povos, não intervenção, igualdade entre os Estados, defesa da paz, solução pacífica dos conflitos, repúdio ao terrorismo e ao racismo, cooperação, asilo político.

DIREITOS E GARANTIAS (art. 5º) — pontos clássicos
• Legalidade: ninguém é obrigado a fazer ou deixar de fazer algo senão em virtude de lei (II).
• Casa é asilo inviolável: ingresso sem consentimento só em flagrante, desastre, socorro ou, de dia, por ordem judicial (XI).
• Sigilo de correspondência e comunicações (XII); direito de petição e de certidões, independentemente de taxas (XXXIV).
• Remédios: habeas corpus (liberdade de locomoção), mandado de segurança (direito líquido e certo), habeas data (informações pessoais), mandado de injunção (falta de norma regulamentadora), ação popular (anular ato lesivo ao patrimônio público, moralidade, meio ambiente).
• Direitos sociais (art. 6º): educação, saúde, alimentação, trabalho, moradia, transporte, lazer, segurança, previdência social, proteção à maternidade e à infância, assistência aos desamparados.

ADMINISTRAÇÃO PÚBLICA (art. 37)
• Princípios LIMPE: legalidade, impessoalidade, moralidade, publicidade, eficiência.
• Concurso público para cargo/emprego efetivo (II); validade de até 2 anos, prorrogável uma vez por igual período (III).
• Cargos em comissão: livre nomeação e exoneração; funções de confiança só para servidores efetivos (V).
• Estabilidade após 3 anos de efetivo exercício, com avaliação especial de desempenho (art. 41).
""", [r("cf", "arts. 1º a 6º, 37 e 41")], [
    Q("São fundamentos da República Federativa do Brasil, segundo o art. 1º da CF/88:",
      ["soberania, cidadania e dignidade da pessoa humana.", "erradicar a pobreza e reduzir desigualdades.", "independência nacional e não intervenção.", "legalidade, impessoalidade e moralidade.", "garantir o desenvolvimento nacional e defender a paz."], 0,
      "Art. 1º: soberania, cidadania, dignidade da pessoa humana, valores sociais do trabalho e da livre iniciativa, pluralismo político.",
      ["São objetivos fundamentais (art. 3º).", "São princípios das relações internacionais (art. 4º).", "São princípios da Administração Pública (art. 37).", "Mistura objetivo (art. 3º) e relação internacional (art. 4º)."], r("cf", "art. 1º"), 1),
    Q("O remédio constitucional adequado para obter informações pessoais constantes de banco de dados de entidade governamental é:",
      ["habeas corpus.", "mandado de segurança.", "habeas data.", "mandado de injunção.", "ação popular."], 2,
      "Habeas data assegura conhecimento e retificação de informações relativas à pessoa do impetrante (art. 5º, LXXII).",
      ["Protege a liberdade de locomoção.", "Protege direito líquido e certo não amparado por HC ou HD.", "Supre a falta de norma regulamentadora.", "Anula ato lesivo ao patrimônio público e outros bens."], r("cf", "art. 5º, LXXII"), 1),
    Q("Segundo a CF/88, o prazo de validade do concurso público é de:",
      ["1 ano, improrrogável.", "até 2 anos, prorrogável uma vez por igual período.", "2 anos, prorrogável duas vezes.", "até 4 anos, improrrogável.", "5 anos, prorrogável uma vez."], 1,
      "Art. 37, III.",
      ["Não há prazo fixo de 1 ano.", "Só uma prorrogação.", "Prazo e regra incorretos.", "Prazo incorreto."], r("cf", "art. 37, III"), 1),
    Q("As funções de confiança, conforme o art. 37, V, da CF/88:",
      ["podem ser ocupadas por qualquer pessoa, sem vínculo.", "são exercidas exclusivamente por servidores ocupantes de cargo efetivo.", "dependem de concurso específico.", "destinam-se apenas a atribuições técnicas.", "são vedadas na administração indireta."], 1,
      "Funções de confiança: exclusivamente servidores efetivos; destinam-se a direção, chefia e assessoramento.",
      ["Isso descreve parte dos cargos em comissão, não as funções.", "Não há concurso para função de confiança.", "Destinam-se a direção, chefia e assessoramento.", "Não há essa vedação."], r("cf", "art. 37, V"), 2),
    Q("São direitos sociais expressamente previstos no art. 6º da CF/88, EXCETO:",
      ["educação.", "moradia.", "transporte.", "propriedade.", "lazer."], 3,
      "Propriedade é direito individual (art. 5º, XXII), não está no rol do art. 6º.",
      ["Está no art. 6º.", "Está no art. 6º.", "Está no art. 6º (incluído pela EC 90/2015).", "Está no art. 6º."], r("cf", "art. 6º"), 2),
])

T("nap-02", "Administração Pública: conceitos e princípios", """
CONCEITOS
• Sentido subjetivo/orgânico (Administração Pública, com maiúsculas): o conjunto de órgãos, entidades e agentes.
• Sentido objetivo/material (administração pública): a atividade administrativa (serviço público, polícia administrativa, fomento, intervenção).
• Finalidade: o interesse público.

PRINCÍPIOS EXPRESSOS (art. 37 CF — LIMPE)
• Legalidade: a Administração só faz o que a lei permite (o particular faz tudo que a lei não proíbe).
• Impessoalidade: finalidade pública, sem favoritismo; vedação de promoção pessoal em publicidade oficial (art. 37, §1º).
• Moralidade: ética, boa-fé, probidade. Súmula Vinculante 13 veda o nepotismo.
• Publicidade: transparência como regra, sigilo como exceção; condição de eficácia dos atos.
• Eficiência (EC 19/1998): resultados, qualidade, economicidade.

PRINCÍPIOS IMPLÍCITOS/LEGAIS (Lei 9.784, art. 2º, e doutrina)
• Supremacia do interesse público sobre o privado: dá prerrogativas (ex.: cláusulas exorbitantes, desapropriação).
• Indisponibilidade do interesse público: impõe sujeições (concurso, licitação, não pode renunciar a créditos sem lei).
• Razoabilidade e proporcionalidade, motivação, segurança jurídica, autotutela (anular atos ilegais e revogar inconvenientes — Súmula 473 STF), continuidade do serviço público.

REGIME JURÍDICO-ADMINISTRATIVO = prerrogativas (supremacia) + sujeições (indisponibilidade).
""", [r("cf", "art. 37"), r("9784", "art. 2º")], [
    Q("O princípio que impõe à Administração agir somente quando e como a lei autoriza é o da:",
      ["impessoalidade.", "legalidade.", "moralidade.", "eficiência.", "publicidade."], 1,
      "Legalidade administrativa: atuação condicionada à lei.",
      ["Impessoalidade trata de finalidade pública e vedação de favorecimento.", "Moralidade trata de ética e boa-fé.", "Eficiência trata de resultados.", "Publicidade trata de transparência."], r("cf", "art. 37"), 1),
    Q("A vedação de nomes, símbolos ou imagens que caracterizem promoção pessoal na publicidade oficial decorre diretamente do princípio da:",
      ["legalidade.", "impessoalidade.", "eficiência.", "continuidade.", "autotutela."], 1,
      "Art. 37, §1º: publicidade com caráter educativo/informativo, sem promoção pessoal — aplicação da impessoalidade.",
      ["Não é o fundamento principal.", "Eficiência trata de resultados.", "Continuidade trata de serviços públicos.", "Autotutela é o controle dos próprios atos."], r("cf", "art. 37, §1º"), 2),
    Q("O princípio da eficiência foi inserido expressamente no caput do art. 37 da CF pela:",
      ["redação original de 1988.", "EC 19/1998.", "EC 45/2004.", "Lei 9.784/1999.", "LC 101/2000."], 1,
      "A Reforma Administrativa (EC 19/1998) incluiu a eficiência.",
      ["Não constava da redação original.", "A EC 45 é a Reforma do Judiciário.", "Lei não altera a CF.", "A LRF não altera a CF."], r("cf", "art. 37"), 2),
    Q("A exigência de licitação e de concurso público, que limitam a liberdade da Administração, decorre mais diretamente do princípio da:",
      ["supremacia do interesse público.", "indisponibilidade do interesse público.", "autotutela.", "especialidade.", "hierarquia."], 1,
      "Indisponibilidade gera sujeições: o administrador não é dono do interesse público e deve seguir procedimentos.",
      ["Supremacia gera prerrogativas, não sujeições.", "Autotutela é rever os próprios atos.", "Especialidade relaciona-se às entidades criadas por lei.", "Hierarquia é organização interna."], r("cf", "art. 37, II e XXI")),
    Q("O sentido subjetivo de Administração Pública corresponde:",
      ["à atividade administrativa exercida pelo Estado.", "ao conjunto de órgãos, entidades e agentes que exercem a função administrativa.", "apenas ao Poder Executivo federal.", "à função legislativa.", "às empresas privadas concessionárias."], 1,
      "Subjetivo/orgânico/formal: quem exerce (órgãos, entidades, agentes).",
      ["Esse é o sentido objetivo/material.", "Abrange todos os entes e Poderes no exercício da função administrativa.", "Função legislativa é outra.", "Concessionárias prestam serviço, mas não integram a Administração."], r("cf", "art. 37"), 2),
])

T("nap-03", "Organização administrativa", """
• Centralização: o Estado executa diretamente (administração direta: União, Estados, DF, Municípios e seus órgãos).
• Descentralização: transfere a atividade a OUTRA PESSOA (jurídica). Por outorga/serviços (lei cria entidade e transfere a titularidade — ex.: autarquias) ou por delegação/colaboração (contrato ou ato transfere só a execução — ex.: concessionárias).
• Desconcentração: distribuição de competências DENTRO da mesma pessoa, criando órgãos (sem personalidade jurídica), com hierarquia. Concentração é o inverso.
• Órgãos públicos não têm personalidade jurídica (teoria do órgão/imputação).

ADMINISTRAÇÃO INDIRETA (CF art. 37, XIX)
• Autarquia: criada por LEI específica; pessoa jurídica de direito público; atividades típicas de Estado; bens públicos; ex.: IMA, IPREV, INSS.
• Fundação pública: lei específica AUTORIZA (lei complementar define áreas de atuação); pode ser de direito público (= "autarquia fundacional") ou privado.
• Empresa pública: lei autoriza; direito privado; capital 100% público; qualquer forma societária.
• Sociedade de economia mista: lei autoriza; direito privado; sempre S.A.; maioria do capital votante com o poder público.
• Vinculação (supervisão/tutela ministerial ou da secretaria) — NÃO há hierarquia entre a entidade e a administração direta.
""", [r("cf", "art. 37, XIX e XX")], [
    Q("A criação de órgãos dentro de uma mesma pessoa jurídica, com distribuição interna de competências, caracteriza:",
      ["descentralização por outorga.", "descentralização por delegação.", "desconcentração.", "concentração.", "privatização."], 2,
      "Desconcentração: divisão interna, sem nova pessoa jurídica.",
      ["Outorga cria outra pessoa por lei.", "Delegação transfere execução a outra pessoa.", "Concentração é o oposto.", "Não se trata de privatização."], r("cf", "art. 37"), 1),
    Q("Conforme a CF/88, somente por lei específica poderá ser:",
      ["autorizada a criação de autarquia.", "criada autarquia e autorizada a instituição de empresa pública, sociedade de economia mista e fundação.", "criada sociedade de economia mista.", "criada empresa pública.", "extinto órgão por decreto."], 1,
      "Art. 37, XIX: lei específica CRIA autarquia e AUTORIZA as demais.",
      ["Autarquia é criada, não autorizada.", "SEM é autorizada, não criada pela lei.", "Empresa pública é autorizada.", "Matéria diferente."], r("cf", "art. 37, XIX"), 2),
    Q("O Instituto do Meio Ambiente de Santa Catarina (IMA) é uma:",
      ["secretaria de Estado.", "autarquia.", "empresa pública.", "fundação de direito privado.", "organização social."], 1,
      "Lei estadual 17.354/2017, art. 1º: o IMA é autarquia.",
      ["Secretaria é órgão da administração direta.", "Não é empresa estatal.", "A antiga FATMA era fundação; foi extinta.", "OS é entidade privada do terceiro setor."], r("sc17354", "art. 1º"), 1),
    Q("A sociedade de economia mista caracteriza-se por:",
      ["personalidade jurídica de direito público e capital exclusivamente público.", "forma de sociedade anônima e maioria do capital votante pertencente ao poder público.", "criação direta por lei, sem registro.", "subordinação hierárquica ao Ministério supervisor.", "ser órgão despersonalizado."], 1,
      "SEM: direito privado, S.A., controle acionário público.",
      ["Descreve parcialmente a empresa pública (capital) e a autarquia (regime).", "É autorizada por lei e constituída com registro.", "Há vinculação, não hierarquia.", "Tem personalidade própria."], r("cf", "art. 37, XIX"), 2),
    Q("Entre a administração direta e as entidades da administração indireta existe relação de:",
      ["hierarquia.", "subordinação.", "vinculação (controle finalístico/tutela).", "independência total, sem controle.", "delegação contratual."], 2,
      "Há supervisão/tutela, sem hierarquia.",
      ["Não há hierarquia entre pessoas distintas.", "Sinônimo de hierarquia.", "Há controle finalístico.", "A relação decorre de lei, não de contrato."], r("cf", "art. 37"), 2),
])

T("nap-04", "Atos administrativos", """
ELEMENTOS/REQUISITOS (COM-FI-FOR-M-OB)
• Competência (sempre vinculada; pode ser delegada/avocada, salvo exceções), Finalidade (interesse público; desvio de finalidade gera nulidade), Forma (em regra escrita), Motivo (situação de fato e de direito), Objeto (conteúdo).
• Motivo e objeto formam o MÉRITO nos atos discricionários.

ATRIBUTOS (PATI)
• Presunção de legitimidade/veracidade (relativa); Autoexecutoriedade (execução sem ordem judicial, quando a lei prevê ou em urgência); Tipicidade; Imperatividade (impõe obrigações independentemente de concordância).

EXTINÇÃO E CONTROLE
• Anulação: ato ILEGAL; pela Administração ou pelo Judiciário; efeitos retroativos (ex tunc). Prazo decadencial de 5 anos para atos favoráveis, salvo má-fé (Lei 9.784, art. 54).
• Revogação: ato LEGAL mas inconveniente/inoportuno; só a Administração; efeitos para frente (ex nunc); não atinge atos vinculados nem direitos adquiridos.
• Convalidação: corrige vícios sanáveis (em regra, competência não exclusiva e forma) se não houver lesão ao interesse público nem prejuízo a terceiros (art. 55).
• Cassação (descumprimento de condições pelo beneficiário), caducidade (lei nova incompatível), contraposição.
• Súmula 473 STF: a Administração pode anular seus atos ilegais e revogar os inconvenientes, respeitados direitos adquiridos.

ESPÉCIES: normativos (decretos, regulamentos), ordinatórios (portarias, ordens de serviço), negociais (licença, autorização, permissão), enunciativos (certidões, pareceres), punitivos (multas).
• Licença: vinculada, definitiva. Autorização: discricionária, precária.
""", [r("9784", "arts. 53 a 55")], [
    Q("A revogação de um ato administrativo:",
      ["pode ser feita pelo Judiciário no exercício da função jurisdicional.", "atinge atos ilegais, com efeitos retroativos.", "incide sobre atos válidos, por conveniência e oportunidade, com efeitos prospectivos.", "pode recair sobre atos vinculados.", "dispensa respeito a direitos adquiridos."], 2,
      "Revogação: ato legal, mérito, ex nunc, só pela própria Administração.",
      ["Judiciário anula, não revoga atos de outro Poder.", "Isso é anulação.", "Atos vinculados não são revogáveis.", "Direitos adquiridos devem ser respeitados."], r("9784", "art. 53"), 1),
    Q("O atributo que permite à Administração impor obrigações ao particular independentemente de sua concordância é a:",
      ["presunção de legitimidade.", "imperatividade.", "tipicidade.", "autoexecutoriedade.", "motivação."], 1,
      "Imperatividade (poder extroverso).",
      ["Presunção é a crença na validade.", "Tipicidade é correspondência a tipos legais.", "Autoexecutoriedade é executar sem ordem judicial.", "Motivação não é atributo, é exposição dos motivos."], r("9784", "art. 2º"), 2),
    Q("Segundo a Lei 9.784/1999, atos que apresentem defeitos sanáveis poderão ser convalidados quando:",
      ["houver prejuízo a terceiros.", "não acarretarem lesão ao interesse público nem prejuízo a terceiros.", "o vício for de finalidade.", "decorrerem de má-fé do beneficiário.", "o Judiciário autorizar."], 1,
      "Art. 55 da Lei 9.784/1999.",
      ["É justamente o impedimento.", "Desvio de finalidade não é sanável.", "Má-fé impede.", "Convalidação é feita pela própria Administração."], r("9784", "art. 55"), 2),
    Q("Sobre licença e autorização, é correto afirmar:",
      ["ambas são discricionárias.", "a licença é ato vinculado; a autorização é, em regra, discricionária e precária.", "a licença é precária; a autorização é definitiva.", "ambas são atos normativos.", "a autorização não pode ser revogada."], 1,
      "Licença: preenchidos os requisitos, deve ser concedida. Autorização: discricionária, precária.",
      ["Licença é vinculada.", "Inverte as características.", "São atos negociais.", "Autorização é revogável a qualquer tempo."], r("9784", "art. 53")),
    Q("Os elementos do ato administrativo que compõem o mérito, nos atos discricionários, são:",
      ["competência e forma.", "motivo e objeto.", "finalidade e forma.", "competência e finalidade.", "forma e objeto."], 1,
      "No ato discricionário, há liberdade (dentro da lei) na escolha do motivo e do objeto.",
      ["São sempre vinculados.", "Finalidade e forma são vinculadas.", "Ambos vinculados.", "Forma é vinculada."], r("9784", "art. 50"), 2),
])

T("nap-05", "Processo administrativo (Lei 9.784/1999)", """
• Aplica-se à Administração Federal; vários Estados e Municípios aplicam por analogia (e o Código Ambiental de SC remete aos princípios da Lei 9.784).
• Critérios (art. 2º, parágrafo único): atuação conforme a lei e o Direito; objetividade; interpretação que melhor garanta o fim público; vedada a aplicação retroativa de nova interpretação; impulsão de ofício.
• Direitos do administrado (art. 3º): ser tratado com respeito; ter ciência e vista dos autos, obter cópias; formular alegações e apresentar documentos; ser assistido por advogado (facultativo, salvo exigência legal).
• Deveres (art. 4º): expor os fatos conforme a verdade, lealdade, urbanidade, boa-fé.

COMPETÊNCIA (arts. 11 a 17)
• Irrenunciável; pode ser delegada parcialmente. NÃO podem ser delegados: edição de atos normativos, decisão de recursos administrativos e matérias de competência exclusiva (art. 13).
• Avocação temporária de competência de órgão inferior é excepcional e motivada (art. 15).

IMPEDIMENTO x SUSPEIÇÃO
• Impedimento (art. 18): interesse direto, participou como perito/testemunha/representante, litígio com o interessado — dever de comunicar; omissão é falta grave.
• Suspeição (art. 20): amizade íntima ou inimizade notória.

PRAZOS: atos em geral 5 dias (art. 24); intimação com antecedência mínima de 3 dias úteis (art. 26, §2º); decidir em 30 dias após a instrução (art. 49); recurso em 10 dias (art. 59); reconsideração em 5 dias (art. 56, §1º); recurso tramita por no máximo 3 instâncias (art. 57); decisão do recurso em 30 dias (art. 59, §1º); decadência 5 anos (art. 54).
• Reformatio in pejus: pode haver agravamento no recurso, com ciência prévia do recorrente; na revisão (art. 65) é proibido agravar a sanção.
""", [r("9784", "arts. 2º a 65")], [
    Q("Segundo a Lei 9.784/1999, NÃO pode ser objeto de delegação:",
      ["a emissão de pareceres técnicos.", "a decisão de recursos administrativos.", "a instrução de processos.", "a expedição de certidões.", "a realização de vistorias."], 1,
      "Art. 13: não podem ser delegados atos normativos, decisão de recursos e matérias de competência exclusiva.",
      ["Não está entre as vedações.", "Não está entre as vedações.", "Não está entre as vedações.", "Não está entre as vedações."], r("9784", "art. 13"), 1),
    Q("A amizade íntima entre a autoridade e o interessado configura, na Lei 9.784/1999, hipótese de:",
      ["impedimento.", "suspeição.", "incompetência absoluta.", "avocação.", "nulidade automática do processo."], 1,
      "Art. 20: amizade íntima ou inimizade notória → suspeição.",
      ["Impedimento: interesse direto, participação anterior, litígio (art. 18).", "Não é questão de competência.", "Avocação é chamar a competência.", "Não há nulidade automática."], r("9784", "art. 20"), 1),
    Q("Salvo disposição legal diversa, o recurso administrativo tramitará por, no máximo:",
      ["duas instâncias.", "três instâncias administrativas.", "quatro instâncias.", "uma instância.", "quantas a autoridade definir."], 1,
      "Art. 57.",
      ["Número incorreto.", "Número incorreto.", "Número incorreto.", "Há limite legal."], r("9784", "art. 57"), 2),
    Q("Nos processos administrativos de que resultem sanções, a revisão:",
      ["só pode ocorrer a pedido, no prazo de 10 dias.", "pode ocorrer a qualquer tempo, diante de fatos novos, e não pode agravar a sanção.", "é vedada após o trânsito administrativo.", "pode agravar a sanção, se houver novas provas.", "depende de autorização judicial."], 1,
      "Art. 65 e parágrafo único: revisão a qualquer tempo; vedado o agravamento.",
      ["Pode ser de ofício e a qualquer tempo.", "É justamente permitida após a decisão.", "O agravamento é vedado.", "Não depende do Judiciário."], r("9784", "art. 65"), 2),
    Q("Concluída a instrução, a Administração tem para decidir o prazo de até:",
      ["5 dias.", "10 dias.", "15 dias.", "30 dias, prorrogável por igual período mediante motivação.", "60 dias, improrrogável."], 3,
      "Art. 49.",
      ["Prazo geral do art. 24.", "Prazo do recurso.", "Não corresponde à lei.", "Não corresponde à lei."], r("9784", "art. 49"), 1),
])

T("nap-06", "Orçamento público: PPA, LDO e LOA", """
INSTRUMENTOS (CF, art. 165) — todos de iniciativa do Poder Executivo
• PPA (Plano Plurianual): diretrizes, objetivos e metas para despesas de capital e programas de duração continuada, de forma regionalizada; vigência de 4 anos (do 2º ano do mandato ao 1º do mandato seguinte).
• LDO (Lei de Diretrizes Orçamentárias): metas e prioridades, orienta a elaboração da LOA, dispõe sobre alterações na legislação tributária, política das agências de fomento; com a LRF, traz Anexo de Metas Fiscais e Anexo de Riscos Fiscais.
• LOA (Lei Orçamentária Anual): orçamento fiscal, de investimento das empresas estatais e da seguridade social.

PRINCÍPIOS ORÇAMENTÁRIOS
• Unidade, universalidade, anualidade (Lei 4.320, art. 2º).
• Exclusividade: a LOA não contém matéria estranha à receita e à despesa, salvo autorização de créditos suplementares e operações de crédito (art. 165, §8º).
• Equilíbrio, não vinculação de receita de impostos (art. 167, IV, com exceções), legalidade, publicidade, especificação.

CICLO ORÇAMENTÁRIO: elaboração → discussão/votação/aprovação (Legislativo) → execução → controle e avaliação.
• Orçamento-programa: organiza despesas por programas e ações, com metas e resultados.
""", [r("cf", "arts. 165 a 167"), r("4320", "art. 2º")], [
    Q("O instrumento de planejamento que estabelece, de forma regionalizada, diretrizes, objetivos e metas para despesas de capital e programas de duração continuada é:",
      ["a LOA.", "a LDO.", "o PPA.", "o Anexo de Riscos Fiscais.", "o decreto de programação financeira."], 2,
      "Art. 165, §1º da CF: Plano Plurianual.",
      ["LOA é o orçamento anual.", "LDO traz metas e prioridades anuais.", "É anexo da LDO.", "Decreto de execução, não planejamento."], r("cf", "art. 165, §1º"), 1),
    Q("O princípio da exclusividade determina que a LOA:",
      ["contenha todas as receitas e despesas.", "não contenha dispositivo estranho à previsão da receita e à fixação da despesa, ressalvadas as exceções constitucionais.", "seja única para cada ente.", "tenha vigência de um ano.", "seja aprovada antes do PPA."], 1,
      "Art. 165, §8º.",
      ["É a universalidade.", "É a unidade.", "É a anualidade.", "Não é princípio."], r("cf", "art. 165, §8º"), 2),
    Q("A LOA compreende:",
      ["orçamento fiscal, orçamento de investimento das estatais e orçamento da seguridade social.", "apenas o orçamento fiscal.", "PPA e LDO.", "metas fiscais e riscos fiscais.", "somente despesas de capital."], 0,
      "Art. 165, §5º.",
      ["Incompleto.", "São outros instrumentos.", "São anexos da LDO.", "Incompleto."], r("cf", "art. 165, §5º"), 1),
    Q("A iniciativa das leis do PPA, da LDO e da LOA é:",
      ["do Poder Legislativo.", "do Poder Executivo.", "concorrente entre os Poderes.", "do Tribunal de Contas.", "popular."], 1,
      "Art. 165, caput: leis de iniciativa do Poder Executivo.",
      ["O Legislativo aprova.", "Não é concorrente.", "O TC fiscaliza.", "Não há iniciativa popular nessas leis."], r("cf", "art. 165"), 1),
])

T("nap-07", "Transparência e acesso à informação (LAI)", """
• Transparência ATIVA: o órgão divulga por iniciativa própria, em sítio oficial (LAI, art. 8º): competências, estrutura, repasses, despesas, licitações e contratos, programas, perguntas frequentes.
• Transparência PASSIVA: resposta a pedidos de acesso (arts. 10 a 14). Qualquer interessado pode pedir; é vedado exigir os motivos do pedido.
• Controle social e accountability: prestação de contas e responsabilização dos gestores perante a sociedade.

PRAZOS E REGRAS
• Acesso imediato; se não for possível, até 20 dias, prorrogáveis por mais 10 com justificativa (art. 11).
• Recurso em 10 dias da ciência (art. 15).
• Serviço de busca e fornecimento é gratuito, salvo custo de reprodução (art. 12).
• Sigilo: ultrassecreta 25 anos, secreta 15, reservada 5 (art. 24).
• Informações pessoais: acesso restrito por até 100 anos, independentemente de classificação (art. 31).
• Diretriz: publicidade é a regra; sigilo é a exceção (art. 3º, I).
""", [r("12527", "arts. 3º, 8º, 10 a 15, 24 e 31")], [
    Q("A divulgação, pelo órgão público, de informações de interesse coletivo independentemente de requerimento caracteriza:",
      ["transparência passiva.", "transparência ativa.", "sigilo reservado.", "classificação de informação.", "habeas data."], 1,
      "LAI, art. 8º: transparência ativa.",
      ["Passiva é resposta a pedidos.", "Sigilo é exceção.", "Classificação restringe acesso.", "Habeas data é ação constitucional."], r("12527", "art. 8º"), 1),
    Q("Segundo a LAI, para o pedido de acesso a informações de interesse público:",
      ["é obrigatório informar os motivos.", "são vedadas exigências relativas aos motivos determinantes da solicitação.", "o requerente deve comprovar interesse jurídico.", "o pedido deve ser feito pessoalmente.", "é cobrada taxa pela busca da informação."], 1,
      "Art. 10, §3º.",
      ["É vedado exigir motivos.", "Não se exige interesse jurídico.", "Pode ser por qualquer meio legítimo.", "A busca é gratuita (art. 12)."], r("12527", "art. 10, §3º"), 2),
    Q("As informações pessoais relativas à intimidade terão acesso restrito pelo prazo máximo de:",
      ["5 anos.", "15 anos.", "25 anos.", "50 anos.", "100 anos."], 4,
      "Art. 31, §1º, I: até 100 anos.",
      ["Prazo da reservada.", "Prazo da secreta.", "Prazo da ultrassecreta.", "Prazo inexistente na LAI."], r("12527", "art. 31"), 2),
    Q("Negado o acesso à informação, o interessado pode recorrer no prazo de:",
      ["5 dias.", "10 dias.", "15 dias.", "20 dias.", "30 dias."], 1,
      "Art. 15.",
      ["Prazo incorreto.", "Prazo incorreto.", "Prazo para atender o pedido.", "Prazo incorreto."], r("12527", "art. 15"), 1),
])

T("nap-08", "Ética, integridade e conflito de interesses", """
• Ética: reflexão sobre valores; moral: conjunto de normas aceitas por um grupo. No serviço público, a ética se concretiza em deveres funcionais e no princípio da moralidade.
• Deveres típicos do agente: lealdade à instituição, legalidade, imparcialidade, urbanidade, sigilo sobre assuntos da repartição, zelo com o patrimônio, assiduidade, representar contra ilegalidades.
• Conflito de interesses: situação em que interesse privado pode comprometer o interesse público ou influenciar o desempenho da função (ex.: atuar em processo de empresa de parente; receber presentes de quem tem interesse em decisão; usar informação privilegiada). No âmbito federal há a Lei 12.813/2013; em SC aplicam-se o Estatuto (Lei 6.745/1985) e normas de integridade.
• Programas de integridade (compliance): código de conduta, canais de denúncia, gestão de riscos, treinamento, due diligence. A Lei Anticorrupção (12.846/2013) considera a existência de programa de integridade na dosimetria das sanções da empresa.
• Prevenção de desvios: segregação de funções, transparência, controle interno, rodízio, dupla checagem.
• Relação com improbidade: violar deveres de honestidade, imparcialidade e legalidade pode configurar improbidade (Lei 8.429, art. 11), se houver dolo.
""", [r("8429", "art. 11"), r("12846", "art. 7º, VIII")], [
    Q("Configura situação típica de conflito de interesses:",
      ["o servidor participar de capacitação oferecida pelo órgão.", "o servidor analisar pedido de licença de empresa da qual seu cônjuge é sócio.", "o servidor tirar férias regulamentares.", "o servidor recusar presente de valor elevado.", "o servidor comunicar seu impedimento à chefia."], 1,
      "Interesse privado (do cônjuge) pode influenciar a decisão pública.",
      ["Atividade regular.", "Direito do servidor.", "Conduta adequada.", "Conduta adequada, prevista na Lei 9.784 (art. 19)."], r("9784", "arts. 18 e 19"), 1),
    Q("A segregação de funções, como mecanismo de integridade, significa:",
      ["concentrar as etapas de um processo em um único servidor para agilizar.", "separar entre pessoas diferentes as funções de autorizar, executar e controlar atividades sensíveis.", "proibir o servidor de exercer outra atividade privada.", "dividir o órgão em secretarias.", "afastar servidores investigados."], 1,
      "Evita que uma só pessoa controle todo o ciclo de uma operação de risco.",
      ["É o oposto.", "É regra de acumulação/impedimento, não segregação.", "É organização administrativa.", "É medida cautelar disciplinar."], r("14133", "art. 5º"), 2),
    Q("Segundo a Lei 12.846/2013, a existência de mecanismos e procedimentos internos de integridade na empresa:",
      ["isenta a empresa de qualquer sanção.", "será levada em consideração na aplicação das sanções.", "é irrelevante.", "torna a responsabilidade subjetiva.", "impede a celebração de acordo de leniência."], 1,
      "Art. 7º, VIII: considerado na dosimetria.",
      ["Não isenta.", "É relevante.", "A responsabilidade continua objetiva.", "Não impede leniência."], r("12846", "art. 7º"), 2),
    Q("Moralidade administrativa, como princípio, exige do agente público:",
      ["apenas cumprir a letra da lei.", "atuação conforme padrões éticos, de boa-fé, lealdade e probidade.", "obediência cega às ordens superiores.", "sigilo absoluto sobre todos os atos.", "busca de lucro para o Estado."], 1,
      "Moralidade vai além da legalidade estrita.",
      ["Isso é legalidade estrita.", "Ordens manifestamente ilegais não devem ser cumpridas.", "Publicidade é a regra.", "Lucro não é finalidade da Administração."], r("cf", "art. 37"), 1),
])

T("nap-09", "Improbidade administrativa (Lei 8.429/1992)", """
• Após a Lei 14.230/2021, só há improbidade com DOLO — vontade livre e consciente de alcançar o resultado ilícito (art. 1º, §§1º e 2º). Mera voluntariedade, erro ou divergência interpretativa não bastam.
• Espécies: enriquecimento ilícito (art. 9º); lesão ao erário, com perda patrimonial efetiva e comprovada (art. 10); violação de princípios (art. 11 — rol TAXATIVO de condutas, ex.: revelar segredo, frustrar concurso, deixar de prestar contas, nepotismo).
• Sujeitos: agente público (inclusive quem exerce função transitória ou sem remuneração) e particular que induza ou concorra dolosamente.
• Sanções (art. 12): perda dos bens acrescidos, ressarcimento, perda da função, suspensão dos direitos políticos (até 14 anos no art. 9º; até 12 no art. 10; não há no art. 11), multa e proibição de contratar (até 14, 12 e 4 anos).
• Ação: proposta pelo Ministério Público (redação atual após o STF reconhecer também a legitimidade da pessoa jurídica lesada); prescrição em 8 anos (art. 23).
• Independência das instâncias: a ação de improbidade não impede sanções penais, civis e administrativas, com as compensações previstas na lei.
""", [r("8429", "arts. 1º, 9º a 12 e 23")], [
    Q("Após a Lei 14.230/2021, a configuração de improbidade administrativa exige:",
      ["culpa grave.", "dolo, entendido como vontade livre e consciente de alcançar o resultado ilícito.", "apenas a voluntariedade do agente.", "dano ao erário em todas as modalidades.", "condenação penal prévia."], 1,
      "Art. 1º, §§1º e 2º.",
      ["Modalidade culposa foi extinta.", "Voluntariedade não basta (§2º).", "O art. 11 dispensa dano.", "Instâncias são independentes."], r("8429", "art. 1º"), 1),
    Q("A modalidade de improbidade cuja sanção NÃO prevê suspensão dos direitos políticos é a do:",
      ["art. 9º (enriquecimento ilícito).", "art. 10 (lesão ao erário).", "art. 11 (violação de princípios).", "art. 9º e 10.", "nenhuma: todas preveem."], 2,
      "Art. 12, III: para o art. 11, multa e proibição de contratar por até 4 anos, sem suspensão de direitos políticos.",
      ["Até 14 anos.", "Até 12 anos.", "Ambos preveem.", "O art. 11 não prevê."], r("8429", "art. 12"), 2),
    Q("A ação para aplicação das sanções da Lei de Improbidade prescreve em:",
      ["3 anos.", "5 anos.", "8 anos.", "10 anos.", "é imprescritível."], 2,
      "Art. 23.",
      ["Prazo incorreto.", "Era a regra antiga.", "Prazo incorreto.", "A ação sancionatória prescreve."], r("8429", "art. 23"), 1),
    Q("O rol de condutas do art. 11 da Lei 8.429/1992 (violação de princípios), após 2021, é considerado:",
      ["exemplificativo.", "taxativo.", "inexistente.", "aplicável só a particulares.", "aplicável apenas com culpa."], 1,
      "O caput passou a dizer \"caracterizada por uma das seguintes condutas\": rol taxativo.",
      ["Deixou de ser exemplificativo.", "O artigo existe.", "Aplica-se a agentes e particulares que concorram.", "Exige dolo."], r("8429", "art. 11"), 2),
])

T("nap-10", "IA, automação e transformação digital no setor público", """
APLICAÇÕES
• Atendimento (chatbots), triagem e classificação de processos, análise de imagens de satélite para fiscalização ambiental, detecção de fraudes, previsão de demanda, apoio à decisão, automação de tarefas repetitivas (RPA).
• Benefícios: produtividade, padronização, redução de prazos, melhor uso de dados, serviços digitais 24h.

RISCOS E LIMITES
• Vieses: dados históricos podem reproduzir discriminações.
• Opacidade ("caixa-preta"): dificulta explicar decisões → exigir explicabilidade e transparência.
• Alucinações/erros: a IA pode gerar informação falsa com aparência de verdade → revisão humana.
• Responsabilização: a decisão administrativa continua sendo do agente/órgão; supervisão humana é indispensável em decisões que afetam direitos.
• Proteção de dados e segurança da informação: LGPD, controle de acesso, não inserir dados pessoais ou sigilosos em ferramentas sem garantia.
• Confiabilidade: testes, monitoramento, auditoria dos sistemas.

PRINCÍPIOS QUE A BANCA COSTUMA COBRAR: centralidade no ser humano, transparência, explicabilidade, não discriminação, segurança, responsabilização (accountability), supervisão humana, privacidade.
""", [r("13709", "arts. 6º e 20"), r("edital", "Anexo V, p. 59 — IA no setor público")], [
    Q("Um órgão usa sistema de IA para priorizar pedidos de licença. Para reduzir riscos, a medida MAIS adequada é:",
      ["deixar a IA decidir sozinha, sem revisão, para ganhar tempo.", "manter supervisão humana, registrar critérios e permitir revisão das decisões.", "esconder os critérios para evitar fraudes.", "alimentar o sistema com dados pessoais irrestritos.", "proibir qualquer uso de tecnologia."], 1,
      "Supervisão humana, transparência e possibilidade de revisão são salvaguardas centrais.",
      ["Elimina a responsabilização humana.", "Viola transparência/explicabilidade.", "Viola a minimização de dados (LGPD).", "Desconsidera benefícios da tecnologia."], r("13709", "art. 20"), 1),
    Q("A reprodução de discriminações presentes nos dados usados para treinar um sistema de IA é chamada de:",
      ["alucinação.", "viés algorítmico.", "criptografia.", "interoperabilidade.", "automação robótica."], 1,
      "Viés: o modelo aprende padrões injustos dos dados.",
      ["Alucinação é gerar conteúdo falso.", "Criptografia protege dados.", "Interoperabilidade é integração de sistemas.", "RPA automatiza tarefas."], r("edital", "Anexo V, p. 59"), 1),
    Q("Segundo a LGPD, o titular tem direito a solicitar a revisão de decisões tomadas unicamente com base em tratamento automatizado que afetem seus interesses. Essa garantia está ligada ao princípio da:",
      ["supervisão/explicabilidade e transparência.", "publicidade dos atos normativos.", "anualidade.", "hierarquia.", "continuidade do serviço público."], 0,
      "LGPD, art. 20: revisão de decisões automatizadas e informações sobre os critérios.",
      ["Publicidade de atos normativos não trata do tema.", "Princípio orçamentário.", "Organização administrativa.", "Princípio dos serviços públicos."], r("13709", "art. 20"), 2),
    Q("Ao usar ferramentas de IA generativa no trabalho, um servidor deve:",
      ["inserir livremente documentos sigilosos para obter resumos.", "conferir as informações geradas, evitar dados pessoais/sigilosos e assumir a responsabilidade pelo resultado.", "citar a IA como autora do ato administrativo.", "dispensar a motivação dos atos.", "usar a resposta sem revisão, pois a IA não erra."], 1,
      "IA pode errar; responsabilidade e proteção de dados continuam com o agente.",
      ["Viola sigilo e LGPD.", "A autoria e a responsabilidade são da Administração.", "Motivação continua obrigatória.", "IA pode alucinar."], r("edital", "Anexo V, p. 59"), 1),
])

T("nap-11", "Proteção de dados no setor público (LGPD)", """
• Dado pessoal: informação relacionada a pessoa natural identificada ou identificável. Dado sensível: origem racial/étnica, religião, opinião política, filiação sindical ou a organização religiosa/filosófica/política, saúde, vida sexual, genético, biométrico (art. 5º).
• Agentes de tratamento: controlador (decide) e operador (trata em nome do controlador). Encarregado (DPO): canal com titulares e ANPD (art. 41).
• Princípios (art. 6º): finalidade, adequação, necessidade (minimização), livre acesso, qualidade, transparência, segurança, prevenção, não discriminação, responsabilização e prestação de contas.
• Bases legais (art. 7º): 10 hipóteses, entre elas consentimento, cumprimento de obrigação legal, execução de políticas públicas pela administração, estudos por órgão de pesquisa, execução de contrato, exercício de direitos em processo, proteção da vida, tutela da saúde, legítimo interesse, proteção do crédito.
• Poder público (arts. 23 a 32): trata dados para cumprir finalidade pública e competências legais, informando as hipóteses; uso compartilhado para execução de políticas públicas; em regra, não pode transferir dados a entidades privadas, salvo exceções legais.
• Direitos do titular (art. 18): confirmação, acesso, correção, anonimização, portabilidade, eliminação, informação sobre compartilhamento, revogação do consentimento.
• ANPD fiscaliza e aplica sanções (multa não se aplica a órgãos públicos, mas advertência, publicização e bloqueio sim).
""", [r("13709", "arts. 5º a 7º, 18, 23 a 32 e 41")], [
    Q("Para o poder público, a base legal mais típica para tratar dados pessoais na execução de suas competências é:",
      ["o consentimento do titular em todos os casos.", "o cumprimento de obrigação legal ou a execução de políticas públicas.", "o legítimo interesse de terceiros.", "a proteção do crédito.", "a tutela da saúde, exclusivamente."], 1,
      "Art. 7º, II e III, e art. 23.",
      ["O consentimento não é a regra para o poder público.", "Legítimo interesse não é base típica do poder público.", "Hipótese voltada ao mercado.", "Só em situações de saúde."], r("13709", "arts. 7º e 23"), 1),
    Q("A informação sobre a filiação sindical de um servidor é, segundo a LGPD:",
      ["dado anonimizado.", "dado pessoal sensível.", "dado público irrestrito.", "dado não pessoal.", "dado estatístico."], 1,
      "Art. 5º, II.",
      ["Anonimizado não identifica o titular.", "A LGPD protege esse dado.", "Refere-se a pessoa identificada.", "Não se trata de estatística."], r("13709", "art. 5º"), 1),
    Q("O princípio segundo o qual o tratamento deve limitar-se ao mínimo necessário para atingir suas finalidades é o da:",
      ["adequação.", "necessidade.", "transparência.", "qualidade dos dados.", "livre acesso."], 1,
      "Art. 6º, III.",
      ["Adequação: compatibilidade com a finalidade informada.", "Transparência: informações claras ao titular.", "Qualidade: exatidão e atualização.", "Livre acesso: consulta facilitada."], r("13709", "art. 6º"), 2),
    Q("A pessoa indicada pelo controlador para atuar como canal de comunicação com os titulares e a ANPD é o:",
      ["operador.", "encarregado.", "controlador conjunto.", "titular.", "auditor externo."], 1,
      "Art. 5º, VIII, e art. 41.",
      ["Operador trata dados em nome do controlador.", "Não é figura de comunicação.", "É a pessoa a quem os dados se referem.", "Não previsto na LGPD com essa função."], r("13709", "art. 41"), 1),
])
