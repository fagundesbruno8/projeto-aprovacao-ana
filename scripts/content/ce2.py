from common import T, Q, r

T("ce-12", "Improbidade administrativa: condutas, sanções e processo", """
(base: ver também Noções de Adm. Pública)
EXEMPLOS DE CONDUTAS
• Art. 9º (enriquecimento ilícito): receber vantagem para facilitar contratação; usar em obra particular máquinas ou servidores da Administração; adquirir bens desproporcionais à renda; receber vantagem para omitir ato de ofício.
• Art. 10 (lesão ao erário — perda patrimonial efetiva): permitir aquisição por preço superior ao de mercado; frustrar licitação ou dispensá-la indevidamente com perda patrimonial; conceder benefício fiscal sem observar a lei; liberar verba sem observar normas.
• Art. 11 (princípios — rol taxativo): revelar fato que deva permanecer em segredo para beneficiar alguém; negar publicidade a atos oficiais (salvo sigilo legal); frustrar o caráter concorrencial de concurso; deixar de prestar contas quando obrigado, com intuito de ocultar irregularidades; nepotismo; publicidade com promoção pessoal.

PROCESSO
• Ação proposta pelo Ministério Público (o STF reconheceu também a legitimidade da pessoa jurídica interessada).
• Indisponibilidade de bens para garantir o ressarcimento (exige demonstração de perigo de dano).
• Acordo de não persecução civil (art. 17-B), com ressarcimento integral.
• Sucessor/herdeiro responde até o limite da herança (art. 8º).
• Sanções aplicadas isolada ou cumulativamente, conforme a gravidade; a perda da função e a suspensão de direitos políticos só se efetivam com o trânsito em julgado.
• Prescrição: 8 anos (art. 23); há prescrição intercorrente de 4 anos (metade) após o ajuizamento.
""", [r("8429", "arts. 8º a 12, 16, 17, 17-B e 23")], [
    Q("Permitir a aquisição de bem por preço superior ao de mercado, causando perda patrimonial efetiva, com dolo, configura ato de improbidade que:",
      ["importa enriquecimento ilícito (art. 9º).", "causa lesão ao erário (art. 10).", "atenta apenas contra princípios (art. 11).", "não configura improbidade.", "é crime de responsabilidade."], 1,
      "Art. 10, V.",
      ["Art. 9º exige vantagem patrimonial indevida ao agente.", "Há dano ao erário, art. 10.", "Configura, havendo dolo.", "Não é a classificação da Lei 8.429."], r("8429", "art. 10"), 2),
    Q("A nomeação de cônjuge da autoridade nomeante para cargo em comissão, em violação à legislação, foi expressamente tipificada como improbidade:",
      ["no art. 9º.", "no art. 10.", "no art. 11 (atentado aos princípios).", "apenas na Lei Anticorrupção.", "não é tipificada."], 2,
      "Art. 11, XI (incluído pela Lei 14.230/2021).",
      ["Não é enriquecimento ilícito por si.", "Não exige dano ao erário.", "Está no art. 11.", "A Lei 12.846 trata de pessoas jurídicas."], r("8429", "art. 11, XI"), 2),
    Q("O sucessor ou herdeiro daquele que causar dano ao erário ou se enriquecer ilicitamente:",
      ["responde integralmente, sem limite.", "está sujeito apenas à obrigação de reparar o dano até o limite do valor da herança ou do patrimônio transferido.", "não responde em hipótese alguma.", "sofre suspensão dos direitos políticos.", "perde automaticamente seus cargos públicos."], 1,
      "Art. 8º.",
      ["Há limite.", "Responde até o limite.", "Sanções pessoais não se transmitem.", "Sanções pessoais não se transmitem."], r("8429", "art. 8º"), 2),
    Q("A perda da função pública e a suspensão dos direitos políticos, na Lei 8.429/1992, efetivam-se:",
      ["com a decisão de primeira instância.", "com o trânsito em julgado da sentença condenatória.", "com a instauração do inquérito.", "por decisão do Tribunal de Contas.", "por decreto do Governador."], 1,
      "Art. 20.",
      ["Exige trânsito em julgado.", "Exige trânsito em julgado.", "TC não aplica essas sanções.", "Não é ato do Executivo."], r("8429", "art. 20"), 2),
])

T("ce-13", "Lei de Acesso à Informação: abrangência, procedimento e responsabilidades", """
(base: ver também Noções de Adm. Pública)
• Abrangência (arts. 1º e 2º): órgãos dos três Poderes, Tribunais de Contas, Ministério Público, administração indireta e demais entidades controladas; entidades privadas sem fins lucrativos que recebam recursos públicos, quanto a esses recursos.
• Direitos (art. 7º): orientação, informação produzida ou custodiada, informação sobre atividades, licitações, contratos, programas, resultados de inspeções e auditorias. Quando parte da informação for sigilosa, garante-se acesso à parte não sigilosa (§2º).
• Transparência ativa em sítio oficial (art. 8º), dispensada a internet para Municípios com até 10.000 habitantes (§4º), que mantêm a divulgação de execução orçamentária em tempo real (LRF).
• SIC — Serviço de Informações ao Cidadão (art. 9º).
• Pedido: identificação do requerente e especificação da informação; vedadas exigências de motivos (art. 10).
• Negativa: deve ser fundamentada; o requerente pode recorrer em 10 dias à autoridade hierarquicamente superior (art. 15).
• Classificação de sigilo: informações imprescindíveis à segurança da sociedade ou do Estado (art. 23) — ultrassecreta 25, secreta 15, reservada 5 anos.
• Responsabilidade do agente (art. 32): recusar-se a fornecer, retardar, fornecer de forma incorreta, utilizar indevidamente, divulgar informação sigilosa ou pessoal — infração disciplinar (e pode configurar improbidade).
""", [r("12527", "arts. 1º, 2º, 7º a 15, 23, 24, 31 e 32")], [
    Q("Quando não for autorizado acesso integral à informação por ser parcialmente sigilosa, a LAI assegura:",
      ["a negativa total do pedido.", "o acesso à parte não sigilosa, por meio de certidão, extrato ou cópia com ocultação da parte sob sigilo.", "o acesso integral mediante pagamento.", "o acesso apenas por ordem judicial.", "o arquivamento do pedido."], 1,
      "Art. 7º, §2º.",
      ["Não é a regra.", "Não há pagamento para acesso a sigiloso.", "Não depende de ordem judicial.", "Não é a solução legal."], r("12527", "art. 7º, §2º"), 2),
    Q("Estão sujeitas à LAI, quanto à parcela dos recursos públicos recebidos:",
      ["empresas privadas com fins lucrativos sem vínculo com o Estado.", "entidades privadas sem fins lucrativos que recebam recursos públicos.", "pessoas físicas em geral.", "partidos políticos estrangeiros.", "nenhuma entidade privada."], 1,
      "Art. 2º.",
      ["Não estão sujeitas sem vínculo.", "Não se aplica a pessoas físicas.", "Não há previsão.", "Há previsão para entidades sem fins lucrativos."], r("12527", "art. 2º"), 1),
    Q("Recusar-se a fornecer informação requerida nos termos da LAI ou retardar deliberadamente seu fornecimento constitui, para o agente público:",
      ["conduta lícita.", "conduta ilícita que enseja responsabilidade (infração disciplinar).", "mero erro formal sem consequência.", "crime hediondo.", "causa de aposentadoria compulsória."], 1,
      "Art. 32, I.",
      ["É ilícita.", "Tem consequência.", "Não é crime hediondo.", "Não há essa previsão."], r("12527", "art. 32"), 1),
    Q("Os Municípios com população de até 10.000 habitantes, quanto à divulgação de informações na internet prevista na LAI:",
      ["estão obrigados igualmente.", "estão dispensados da divulgação obrigatória na internet, mantida a divulgação em tempo real de informações orçamentárias e financeiras.", "estão dispensados de qualquer transparência.", "devem divulgar apenas em jornal impresso.", "devem pedir autorização ao Estado."], 1,
      "Art. 8º, §4º.",
      ["Há dispensa específica.", "Não estão dispensados de toda transparência.", "Não há essa regra.", "Não há essa exigência."], r("12527", "art. 8º, §4º"), 3),
])

T("ce-14", "LGPD: aplicação, direitos, segurança e sanções", """
(base: ver também Noções de Adm. Pública)
• Não se aplica (art. 4º): tratamento por pessoa natural para fins particulares e não econômicos; fins exclusivamente jornalísticos, artísticos ou acadêmicos; segurança pública, defesa nacional, segurança do Estado, investigação e repressão de infrações penais (legislação específica).
• Dados de crianças: no melhor interesse; consentimento específico de pelo menos um dos pais ou responsável (art. 14).
• Término do tratamento (art. 15): finalidade alcançada, fim do período, comunicação do titular (revogação do consentimento) ou determinação da ANPD; depois, eliminação, com exceções (art. 16, ex.: cumprimento de obrigação legal).
• Direitos do titular (art. 18): confirmação, acesso, correção, anonimização/bloqueio/eliminação de dados desnecessários, portabilidade, eliminação dos tratados com consentimento, informação sobre compartilhamento, revogação do consentimento.
• Segurança (art. 46) e comunicação de incidente à ANPD e ao titular quando houver risco ou dano relevante (art. 48).
• Sanções (art. 52): advertência; multa simples de até 2% do faturamento limitada a R$ 50 milhões por infração; multa diária; publicização; bloqueio; eliminação; suspensão. Órgãos públicos não sofrem as multas, mas sim as demais sanções aplicáveis.
• Agente de tratamento responde por danos (art. 42), com excludentes do art. 43.
""", [r("13709", "arts. 4º, 14 a 18, 42, 46, 48 e 52")], [
    Q("A LGPD NÃO se aplica ao tratamento de dados pessoais realizado:",
      ["por órgão público para executar políticas públicas.", "por pessoa natural para fins exclusivamente particulares e não econômicos.", "por empresas de comércio eletrônico.", "por hospitais privados.", "por bancos."], 1,
      "Art. 4º, I.",
      ["Aplica-se (arts. 23 a 32).", "Aplica-se.", "Aplica-se.", "Aplica-se."], r("13709", "art. 4º"), 1),
    Q("O tratamento de dados pessoais de crianças deve ser realizado com consentimento específico e em destaque dado:",
      ["pela própria criança.", "por pelo menos um dos pais ou pelo responsável legal.", "pela escola.", "pelo Ministério Público.", "pela ANPD."], 1,
      "Art. 14, §1º.",
      ["Não é a regra.", "Não é a regra.", "Não é a regra.", "Não é a regra."], r("13709", "art. 14"), 2),
    Q("Ocorrido incidente de segurança que possa acarretar risco ou dano relevante aos titulares, o controlador deve comunicar:",
      ["apenas a polícia.", "a ANPD e o titular.", "somente o operador.", "apenas a imprensa.", "ninguém, se o incidente for interno."], 1,
      "Art. 48.",
      ["Não é a exigência legal.", "O operador não é o destinatário legal.", "Não é a exigência legal.", "Há dever de comunicar."], r("13709", "art. 48"), 1),
    Q("A multa simples prevista na LGPD tem limite de:",
      ["R$ 1 milhão por infração.", "2% do faturamento, limitada a R$ 50 milhões por infração.", "10% do faturamento, sem limite.", "R$ 500 mil por ano.", "não há previsão de multa."], 1,
      "Art. 52, II.",
      ["Valor incorreto.", "Percentual e limite incorretos.", "Valor incorreto.", "Há previsão."], r("13709", "art. 52"), 2),
])

T("ce-15", "Lei Anticorrupção (Lei 12.846/2013)", """
• Responsabilização OBJETIVA, administrativa e civil, de PESSOAS JURÍDICAS por atos lesivos à administração pública, nacional ou estrangeira (arts. 1º e 2º).
• Dirigentes e administradores respondem na medida de sua culpabilidade (subjetiva) — art. 3º.
• Atos lesivos (art. 5º): prometer/dar vantagem indevida a agente público; financiar ou patrocinar ilícitos; usar interposta pessoa para ocultar interesses; fraudar licitação ou contrato (combinar preços, afastar licitante, criar empresa para participar de forma fraudulenta, manipular equilíbrio econômico-financeiro); dificultar fiscalização ou investigação.

SANÇÕES ADMINISTRATIVAS (art. 6º)
• Multa de 0,1% a 20% do faturamento bruto do último exercício anterior à instauração do processo, nunca inferior à vantagem auferida (se não houver como usar o faturamento: R$ 6 mil a R$ 60 milhões).
• Publicação extraordinária da decisão condenatória.
• A aplicação das sanções não exclui a obrigação de reparar integralmente o dano.
• Dosimetria (art. 7º) considera, entre outros, a cooperação e a existência de programa de integridade.

PROCESSO (PAR)
• Instauração e julgamento pela autoridade máxima de cada órgão ou entidade (art. 8º); comissão de 2 ou mais servidores estáveis; prazo de 180 dias, prorrogável (art. 10).

ACORDO DE LENIÊNCIA (art. 16)
• Requisitos: ser a primeira a manifestar interesse; cessar o envolvimento; admitir a participação e cooperar plenamente.
• Efeitos: isenta da publicação extraordinária e da proibição de receber incentivos; reduz a multa em até 2/3; não exime da reparação integral.

ESFERA JUDICIAL (art. 19): perdimento de bens, suspensão/interdição de atividades, dissolução compulsória, proibição de receber incentivos de 1 a 5 anos.
• Prescrição: 5 anos da ciência da infração (art. 25). Cadastro: CNEP.
""", [r("12846", "arts. 1º a 8º, 10, 16, 19 e 25")], [
    Q("A responsabilidade da pessoa jurídica prevista na Lei 12.846/2013, nas esferas administrativa e civil, é:",
      ["subjetiva, dependendo de dolo dos dirigentes.", "objetiva.", "apenas penal.", "inexistente se houver programa de integridade.", "solidária apenas com o Estado."], 1,
      "Arts. 1º e 2º.",
      ["Independe de culpa da empresa.", "Não é penal.", "Programa de integridade atenua, não exclui.", "Não é essa a regra."], r("12846", "art. 2º"), 1),
    Q("A multa administrativa da Lei Anticorrupção varia de:",
      ["1% a 10% do lucro líquido.", "0,1% a 20% do faturamento bruto do último exercício anterior à instauração do processo.", "R$ 1 mil a R$ 1 milhão.", "5% a 50% do valor do contrato.", "até 2% do faturamento, limitada a R$ 50 milhões."], 1,
      "Art. 6º, I.",
      ["Base e percentuais incorretos.", "Valores incorretos.", "Base e percentuais incorretos.", "Essa é a multa da LGPD."], r("12846", "art. 6º"), 2),
    Q("O acordo de leniência celebrado com base na Lei 12.846/2013:",
      ["isenta a empresa da obrigação de reparar o dano.", "pode reduzir a multa em até 2/3 e isenta da publicação extraordinária, sem eximir da reparação integral.", "extingue a punibilidade dos dirigentes.", "pode ser firmado com qualquer empresa envolvida, independentemente da ordem.", "dispensa a admissão de participação."], 1,
      "Art. 16, §§1º a 3º.",
      ["A reparação permanece.", "Não alcança automaticamente as pessoas físicas.", "Exige ser a primeira a manifestar interesse.", "Exige admissão e cooperação."], r("12846", "art. 16"), 2),
    Q("A instauração e o julgamento do processo administrativo de responsabilização (PAR) cabem:",
      ["ao Ministério Público.", "à autoridade máxima de cada órgão ou entidade dos Poderes.", "ao Tribunal de Contas.", "ao Poder Judiciário.", "à empresa investigada."], 1,
      "Art. 8º.",
      ["O MP atua na esfera judicial.", "O TC não instaura PAR.", "É processo administrativo.", "Não faz sentido."], r("12846", "art. 8º"), 1),
])

T("ce-16", "Processo administrativo (Lei 9.784/1999): instrução, decisão e recursos", """
(base de prazos e competência: ver também Noções de Adm. Pública)
INÍCIO E INTERESSADOS
• Início de ofício ou a pedido (art. 5º); requerimento em regra escrito (art. 6º); vedada a recusa imotivada de documentos.
• Interessados (art. 9º): quem inicia como titular de direito; quem possa ser afetado; organizações e associações (direitos coletivos); pessoas ou associações (difusos). Capazes: maiores de 18 anos (art. 10).

INSTRUÇÃO
• Atos em dias úteis, no horário de funcionamento (art. 23).
• Provas ilícitas são inadmissíveis (art. 30). Consulta pública (art. 31) e audiência pública (art. 32) em matéria de interesse geral.
• Parecer OBRIGATÓRIO e VINCULANTE não emitido no prazo: o processo NÃO prossegue até sua apresentação; se obrigatório e NÃO vinculante, pode prosseguir (art. 42).
• Encerrada a instrução, o interessado tem 10 dias para manifestar-se (alegações finais, art. 44).

DECISÃO E MOTIVAÇÃO
• Dever de decidir (art. 48). Motivação obrigatória nas hipóteses do art. 50.
• Desistência ou renúncia pelo interessado, por escrito, não impede a Administração de prosseguir se o interesse público exigir (art. 51).

RECURSO
• Legitimados (art. 58): titulares de direitos, terceiros afetados, organizações (coletivos) e cidadãos/associações (difusos).
• Em regra, SEM efeito suspensivo (art. 61); a autoridade pode concedê-lo se houver justo receio de prejuízo de difícil reparação.
• Não é conhecido (art. 63) se interposto fora do prazo, perante órgão incompetente, por quem não seja legitimado ou após exaurida a esfera administrativa.
• Prioridade de tramitação (art. 69-A): pessoa com 60 anos ou mais, pessoa com deficiência, portador de doença grave.
""", [r("9784", "arts. 5º a 69-A")], [
    Q("Na Lei 9.784/1999, se um parecer obrigatório e vinculante deixar de ser emitido no prazo fixado:",
      ["o processo prossegue normalmente.", "o processo não terá seguimento até a respectiva apresentação.", "a decisão é tomada sem o parecer.", "o processo é arquivado.", "o interessado deve emitir o parecer."], 1,
      "Art. 42, §1º.",
      ["Isso vale para o parecer obrigatório NÃO vinculante.", "Não é permitido.", "Não há arquivamento.", "Não faz sentido."], r("9784", "art. 42"), 2),
    Q("Em regra, o recurso administrativo na Lei 9.784/1999:",
      ["tem efeito suspensivo automático.", "não tem efeito suspensivo, salvo disposição legal em contrário, podendo a autoridade concedê-lo diante de justo receio de prejuízo.", "suspende todos os processos do órgão.", "só tem efeito suspensivo se pago caução.", "não pode ter efeito suspensivo em nenhuma hipótese."], 1,
      "Art. 61.",
      ["A regra é sem efeito suspensivo.", "Não há tal efeito.", "Não há caução.", "A autoridade pode concedê-lo."], r("9784", "art. 61"), 2),
    Q("Têm prioridade na tramitação dos processos administrativos, segundo a Lei 9.784/1999:",
      ["servidores públicos.", "pessoas com idade igual ou superior a 60 anos, pessoas com deficiência e portadores de doença grave.", "empresas de grande porte.", "apenas pessoas com mais de 80 anos.", "quem pagar taxa de urgência."], 1,
      "Art. 69-A.",
      ["Não há essa prioridade.", "Não há prioridade empresarial.", "A idade é 60 anos.", "Não há taxa de urgência."], r("9784", "art. 69-A"), 1),
    Q("Encerrada a instrução, o interessado tem o direito de manifestar-se no prazo máximo de:",
      ["3 dias.", "5 dias.", "10 dias, salvo outro prazo legal.", "15 dias.", "30 dias."], 2,
      "Art. 44.",
      ["Prazo de antecedência da intimação.", "Prazo geral dos atos.", "Prazo incorreto.", "Prazo para decidir."], r("9784", "art. 44"), 2),
])

T("ce-17", "Organização administrativa de SC (LC 741/2019)", """
• A LC 741/2019 dispõe sobre a estrutura organizacional básica e o modelo de gestão da Administração Pública do Poder Executivo de SC (art. 1º).
• Integram a Administração Estadual os órgãos da administração DIRETA e as entidades da INDIRETA (art. 2º).
• DIRETA (art. 3º): Gabinete do Governador, Gabinete do Vice-Governador e Secretarias de Estado. Secretarias podem ter unidades de direção, execução e assessoramento.
• INDIRETA (art. 4º), com personalidade jurídica própria: autarquias; fundações públicas de direito público e de direito privado; empresas públicas; sociedades de economia mista.
• Autarquias estaduais (art. 50) incluem: ARESC, DETRAN, IMA, IMETRO/SC, IPREV, JUCESC e SUDESC.
• IMA (art. 60): objetivo de promover políticas públicas e executar ações vinculadas à gestão e fiscalização ambiental no Estado, na forma da lei específica (Lei 17.354/2017).
• IPREV (art. 62): executa a política de previdência dos servidores e agentes políticos do Estado — relevante para quem trabalha com aposentadoria.
• Secretaria de Estado do Meio Ambiente e da Economia Verde (SEMAE): planeja, formula e normatiza as políticas ambientais, de recursos hídricos e mudanças climáticas; acompanha o cadastro técnico estadual de atividades poluidoras; acompanha e normatiza a fiscalização ambiental (art. 33-B).
• Atenção: a LC 741 é alterada com frequência (nomes de secretarias mudam). Na prova, foque na estrutura (direta x indireta), na natureza do IMA e nas competências gerais.
""", [r("sc741", "arts. 1º a 6º, 33-B, 50, 60 e 62")], [
    Q("Segundo a LC estadual 741/2019, a Administração Pública Estadual Direta é constituída por:",
      ["autarquias e fundações.", "Gabinete do Governador, Gabinete do Vice-Governador e Secretarias de Estado.", "empresas públicas e sociedades de economia mista.", "Assembleia Legislativa e Tribunal de Justiça.", "conselhos estaduais apenas."], 1,
      "Art. 3º.",
      ["Integram a indireta.", "Integram a indireta.", "São outros Poderes.", "Incompleto."], r("sc741", "art. 3º"), 1),
    Q("Conforme a LC 741/2019, o IMA tem por objetivo:",
      ["executar a política de previdência dos servidores.", "promover políticas públicas e executar ações vinculadas à gestão e fiscalização ambiental no Estado.", "registrar empresas mercantis.", "regular serviços públicos de energia.", "administrar o trânsito estadual."], 1,
      "Art. 60.",
      ["É o IPREV.", "É a JUCESC.", "É a ARESC.", "É o DETRAN."], r("sc741", "art. 60"), 1),
    Q("São espécies de entidades da Administração Indireta estadual, segundo a LC 741/2019, EXCETO:",
      ["autarquias.", "fundações públicas de direito público e de direito privado.", "empresas públicas.", "sociedades de economia mista.", "Secretarias Executivas."], 4,
      "Art. 4º: Secretarias não são entidades da indireta.",
      ["Integra a indireta.", "Integra a indireta.", "Integra a indireta.", "Integra a indireta."], r("sc741", "art. 4º"), 1),
    Q("Executar a política de previdência dos servidores públicos e agentes políticos do Estado compete, segundo a LC 741/2019, ao:",
      ["IMA.", "IPREV.", "DETRAN.", "IMETRO/SC.", "Gabinete do Vice-Governador."], 1,
      "Art. 62.",
      ["Área ambiental.", "Área de trânsito.", "Metrologia.", "Não é a competência."], r("sc741", "art. 62"), 1),
])

T("ce-18", "AFO: conceitos, funções e princípios orçamentários", """
• Orçamento público: instrumento de planejamento e controle que estima receitas e fixa despesas para um exercício (no Brasil, coincide com o ano civil — Lei 4.320, art. 34).
• Evolução: orçamento tradicional (foco no controle do gasto, objeto de despesa) → orçamento de desempenho (o que se faz) → ORÇAMENTO-PROGRAMA (ligado ao planejamento: programas, objetivos, metas e resultados — adotado no Brasil) → orçamento base zero (justifica cada despesa do zero) e participativo.
• Funções (Musgrave): ALOCATIVA (fornece bens públicos), DISTRIBUTIVA (reduz desigualdades) e ESTABILIZADORA (emprego, preços, crescimento).

PRINCÍPIOS
• Unidade/totalidade: um só orçamento por ente (com 3 esferas na LOA).
• Universalidade: todas as receitas e despesas na LOA.
• Anualidade/periodicidade: vigência de um exercício.
• Exclusividade: só matéria orçamentária (exceções: créditos suplementares e operações de crédito, inclusive ARO).
• Orçamento bruto: receitas e despesas pelos totais, sem deduções (Lei 4.320, art. 6º).
• Não afetação (não vinculação) da receita de IMPOSTOS a órgão, fundo ou despesa, salvo exceções constitucionais (saúde, educação etc. — CF art. 167, IV).
• Especificação/discriminação: vedadas dotações globais (Lei 4.320, arts. 5º e 15).
• Equilíbrio, legalidade, publicidade, transparência, clareza, programação.
""", [r("4320", "arts. 2º a 6º, 15 e 34"), r("cf", "arts. 165 a 167")], [
    Q("O modelo de orçamento que integra planejamento e orçamento, com programas, objetivos e metas, adotado no Brasil, é o:",
      ["orçamento tradicional.", "orçamento-programa.", "orçamento base zero puro.", "orçamento clássico de controle.", "orçamento legislativo."], 1,
      "Orçamento-programa.",
      ["Focava no controle.", "Técnica complementar, não o modelo legal.", "Sinônimo de tradicional.", "Não é classificação técnica."], r("4320", "art. 2º"), 1),
    Q("O princípio que determina que receitas e despesas constem da LOA pelos seus totais, vedadas quaisquer deduções, é o princípio do:",
      ["orçamento bruto.", "equilíbrio.", "exclusividade.", "anualidade.", "não afetação."], 0,
      "Lei 4.320, art. 6º.",
      ["Equilíbrio: receitas = despesas.", "Exclusividade: só matéria orçamentária.", "Anualidade: vigência anual.", "Não afetação: vedação de vinculação de impostos."], r("4320", "art. 6º"), 2),
    Q("A função orçamentária voltada a manter o nível de emprego e a estabilidade de preços é a:",
      ["alocativa.", "distributiva.", "estabilizadora.", "fiscalizadora.", "reguladora de mercado."], 2,
      "Função estabilizadora.",
      ["Alocativa: oferta de bens públicos.", "Distributiva: redistribui renda.", "Não é função clássica.", "Não é função clássica."], r("4320", "art. 2º"), 1),
    Q("O princípio da não afetação proíbe, em regra, a vinculação a órgão, fundo ou despesa da receita de:",
      ["taxas.", "impostos.", "contribuições de melhoria.", "multas.", "operações de crédito."], 1,
      "CF, art. 167, IV (com exceções como saúde e educação).",
      ["Taxas são vinculadas ao serviço.", "Não é a regra constitucional.", "Não é a regra constitucional.", "Não é a regra constitucional."], r("cf", "art. 167, IV"), 2),
])

T("ce-19", "Planejamento orçamentário: PPA, LDO e LOA — conteúdo e prazos", """
(base: ver também Noções de Adm. Pública)
CONTEÚDO
• PPA: diretrizes, objetivos e metas para despesas de capital e programas de duração continuada; regionalizado; nenhum investimento cuja execução ultrapasse um exercício pode começar sem estar no PPA ou em lei que o autorize (art. 167, §1º).
• LDO: metas e prioridades; orienta a LOA; alterações na legislação tributária; política das agências oficiais de fomento; com a LRF (art. 4º): equilíbrio entre receitas e despesas, critérios de limitação de empenho, ANEXO DE METAS FISCAIS (3 exercícios) e ANEXO DE RISCOS FISCAIS (passivos contingentes).
• LOA: orçamentos fiscal, de investimento das estatais e da seguridade social; com a LRF, reserva de contingência (art. 5º, III).

PRAZOS NA UNIÃO (ADCT, art. 35, §2º — Estados seguem suas Constituições)
• PPA: enviado até 4 meses antes do fim do 1º exercício do mandato (31/8); devolvido até o fim da sessão legislativa (22/12).
• LDO: enviado até 8 meses e meio antes do fim do exercício (15/4); devolvido até o fim do 1º período da sessão legislativa (17/7). A sessão legislativa não é interrompida sem aprovação da LDO (art. 57, §2º).
• LOA: enviado até 4 meses antes do fim do exercício (31/8); devolvido até 22/12.

EMENDAS À LOA (art. 166, §3º): compatíveis com PPA e LDO; indicar recursos por anulação de despesa, EXCETO dotações de pessoal e encargos, serviço da dívida e transferências constitucionais; ou relacionadas a correção de erros/omissões.
""", [r("cf", "arts. 57, 165 a 167; ADCT art. 35"), r("lrf", "arts. 4º e 5º")], [
    Q("Na União, o projeto da LDO deve ser encaminhado ao Congresso até:",
      ["31 de agosto.", "15 de abril (oito meses e meio antes do encerramento do exercício).", "22 de dezembro.", "17 de julho.", "1º de fevereiro."], 1,
      "ADCT, art. 35, §2º, II.",
      ["Prazo do PPA e da LOA.", "Prazo de devolução do PPA/LOA.", "Prazo de devolução da LDO.", "Início da sessão legislativa."], r("cf", "ADCT, art. 35"), 2),
    Q("O Anexo de Metas Fiscais e o Anexo de Riscos Fiscais integram:",
      ["a LOA.", "o PPA.", "a LDO.", "o Relatório de Gestão Fiscal.", "o decreto de programação financeira."], 2,
      "LRF, art. 4º, §§1º e 3º.",
      ["A LOA tem o demonstrativo de compatibilidade e a reserva de contingência.", "Não integram o PPA.", "O RGF é relatório quadrimestral.", "Não integram."], r("lrf", "art. 4º"), 1),
    Q("Ao propor emendas ao projeto da LOA, os parlamentares NÃO podem indicar como fonte a anulação de:",
      ["despesas de custeio genéricas.", "dotações para pessoal e encargos, serviço da dívida e transferências constitucionais.", "investimentos novos.", "despesas de capital quaisquer.", "reservas de programas não prioritários."], 1,
      "CF, art. 166, §3º, II.",
      ["Não há essa vedação.", "Não há essa vedação.", "Não há essa vedação.", "Não há essa vedação."], r("cf", "art. 166, §3º"), 2),
    Q("Nenhum investimento cuja execução ultrapasse um exercício financeiro poderá ser iniciado sem prévia inclusão:",
      ["na LDO.", "no PPA ou sem lei que autorize a inclusão.", "no decreto de execução.", "no Relatório Resumido.", "na reserva de contingência."], 1,
      "CF, art. 167, §1º.",
      ["Não é a exigência.", "Não é lei.", "É relatório.", "Não é a exigência."], r("cf", "art. 167, §1º"), 2),
])

T("ce-20", "Créditos adicionais, emendas parlamentares, metas e riscos fiscais", """
CRÉDITOS ADICIONAIS (Lei 4.320, arts. 40 a 46): autorizações de despesa não computadas ou insuficientemente dotadas na LOA.
• SUPLEMENTARES: reforço de dotação existente. Autorizados por lei (pode ser a própria LOA) e abertos por DECRETO.
• ESPECIAIS: despesas sem dotação específica. Autorizados por lei específica e abertos por decreto.
• EXTRAORDINÁRIOS: despesas urgentes e imprevisíveis (guerra, comoção interna, calamidade pública). Abertos por decreto (Lei 4.320) — na União, por MEDIDA PROVISÓRIA (CF, art. 167, §3º). Dispensam indicação de recursos.
• Fontes para suplementares/especiais (art. 43, §1º): superávit financeiro do balanço do exercício anterior; excesso de arrecadação; anulação parcial ou total de dotações; operações de crédito autorizadas; e, pela LRF, reserva de contingência.
• Vigência: no exercício em que forem abertos; especiais e extraordinários autorizados nos ÚLTIMOS 4 MESES podem ser reabertos no exercício seguinte, nos limites dos saldos (CF, art. 167, §2º).
• Vedada abertura de crédito suplementar ou especial sem prévia autorização legislativa e sem indicação de recursos (art. 167, V).

EMENDAS PARLAMENTARES IMPOSITIVAS (CF, art. 166, §§9º a 20)
• Individuais: execução obrigatória até 2% da receita corrente líquida do exercício anterior; metade para ações e serviços públicos de saúde (redação da EC 126/2022).
• De bancada estadual: execução obrigatória até 1% da RCL.
• Impedimentos de ordem técnica afastam a obrigatoriedade.

METAS E RISCOS FISCAIS (LRF): metas de resultado primário/nominal, receitas, despesas e dívida (Anexo de Metas Fiscais); passivos contingentes e outros riscos capazes de afetar as contas (Anexo de Riscos Fiscais).
""", [r("4320", "arts. 40 a 46"), r("cf", "arts. 166 e 167"), r("lrf", "art. 4º")], [
    Q("Créditos adicionais destinados a reforçar dotação orçamentária já existente são os:",
      ["especiais.", "extraordinários.", "suplementares.", "especiais e extraordinários.", "créditos de contingência."], 2,
      "Lei 4.320, art. 41, I.",
      ["Especiais: sem dotação específica.", "Extraordinários: urgentes e imprevisíveis.", "Incorreto.", "Não é classificação legal."], r("4320", "art. 41"), 1),
    Q("NÃO é fonte para abertura de crédito suplementar ou especial prevista na Lei 4.320/1964:",
      ["superávit financeiro apurado em balanço patrimonial do exercício anterior.", "excesso de arrecadação.", "anulação parcial ou total de dotações.", "operações de crédito autorizadas.", "emissão de moeda pelo Estado."], 4,
      "Estados não emitem moeda; não é fonte legal.",
      ["Fonte prevista.", "Fonte prevista.", "Fonte prevista.", "Fonte prevista."], r("4320", "art. 43"), 1),
    Q("Os créditos especiais e extraordinários autorizados nos últimos quatro meses do exercício:",
      ["perdem a validade em 31 de dezembro, sem exceção.", "podem ser reabertos nos limites de seus saldos e incorporados ao orçamento do exercício seguinte.", "transformam-se em restos a pagar.", "passam automaticamente para o PPA.", "dependem de nova lei para qualquer uso."], 1,
      "CF, art. 167, §2º.",
      ["Há exceção constitucional.", "Não se confundem com restos a pagar.", "Não vão para o PPA.", "A reabertura é prevista."], r("cf", "art. 167, §2º"), 2),
    Q("Na União, os créditos extraordinários são abertos por:",
      ["lei ordinária específica.", "decreto do Presidente, sem comunicação.", "medida provisória.", "resolução do Senado.", "portaria do Ministério do Planejamento."], 2,
      "CF, arts. 62 e 167, §3º.",
      ["Exigiria tramitação incompatível com a urgência.", "Na União, o instrumento é a MP.", "Não é competência do Senado.", "Não é o instrumento."], r("cf", "art. 167, §3º"), 2),
])

T("ce-21", "Classificações orçamentárias", """
RECEITA
• Orçamentária (integra a LOA) x extraorçamentária (ingressos transitórios: cauções, depósitos, consignações, ARO, inscrição de restos a pagar).
• Categorias econômicas (Lei 4.320, art. 11): CORRENTES (tributária, de contribuições, patrimonial, agropecuária, industrial, de serviços, transferências correntes, outras) x DE CAPITAL (operações de crédito, alienação de bens, amortização de empréstimos, transferências de capital, outras).
• Fonte/destinação de recursos: identifica a origem e a aplicação vinculada.

DESPESA
• Institucional: órgão e unidade orçamentária (quem gasta).
• Funcional: FUNÇÃO e SUBFUNÇÃO (em que área: ex.: função 18 Gestão Ambiental) — padronizada para todos os entes.
• Programática: PROGRAMA e AÇÃO (projeto — limitado no tempo, expande a ação; atividade — contínua, mantém; operação especial — não gera bens/serviços, ex.: dívida).
• Natureza da despesa: categoria econômica (corrente x capital), GRUPO DE NATUREZA (1 pessoal e encargos; 2 juros e encargos da dívida; 3 outras despesas correntes; 4 investimentos; 5 inversões financeiras; 6 amortização da dívida), modalidade de aplicação e elemento de despesa.
• Lei 4.320 (art. 12): despesas correntes = custeio + transferências correntes; despesas de capital = investimentos + inversões financeiras + transferências de capital.
• Investimento (obras, equipamentos) x inversão financeira (aquisição de imóveis/bens já em uso, participação em capital de empresas).
""", [r("4320", "arts. 11 a 13")], [
    Q("A receita proveniente de operações de crédito classifica-se, quanto à categoria econômica, como:",
      ["receita corrente.", "receita de capital.", "receita extraorçamentária.", "receita patrimonial.", "receita tributária."], 1,
      "Lei 4.320, art. 11, §2º.",
      ["Não é corrente.", "Operações de crédito autorizadas são orçamentárias (ARO é tratada à parte).", "Patrimonial é receita corrente de bens.", "Não é tributo."], r("4320", "art. 11"), 1),
    Q("A aquisição de imóvel já em utilização, pelo ente público, é classificada como:",
      ["investimento.", "inversão financeira.", "despesa de custeio.", "transferência corrente.", "amortização."], 1,
      "Lei 4.320, art. 12, §5º.",
      ["Investimento é obra/equipamento novo.", "Não é custeio.", "Não é transferência.", "Não é dívida."], r("4320", "art. 12"), 2),
    Q("Na classificação programática, a ação contínua e permanente necessária à manutenção do governo é a:",
      ["atividade.", "projeto.", "operação especial.", "função.", "subfunção."], 0,
      "Atividade: contínua. Projeto: limitado no tempo. Operação especial: não gera produto.",
      ["Projeto é limitado no tempo.", "Operação especial não gera bens/serviços.", "Função é classificação funcional.", "Subfunção é classificação funcional."], r("4320", "art. 12"), 2),
    Q("São exemplos de ingressos extraorçamentários:",
      ["receitas tributárias.", "cauções e depósitos de terceiros.", "transferências correntes.", "alienação de bens.", "receitas de serviços."], 1,
      "Ingressos transitórios que serão devolvidos.",
      ["Orçamentária.", "Orçamentária.", "Orçamentária de capital.", "Orçamentária corrente."], r("4320", "art. 3º"), 2),
])

T("ce-22", "Ciclo e execução orçamentária e financeira", """
RECEITA — estágios (Lei 4.320): PREVISÃO → LANÇAMENTO → ARRECADAÇÃO → RECOLHIMENTO.
• Lançamento: ato que verifica a procedência do crédito fiscal e a pessoa devedora e inscreve o débito (art. 53).

DESPESA — estágios: FIXAÇÃO (na LOA) → EMPENHO → LIQUIDAÇÃO → PAGAMENTO.
• Empenho: cria a obrigação de pagamento (art. 58); vedada despesa sem prévio empenho (art. 60); formalizado pela nota de empenho, que pode ser dispensada em casos especiais (art. 61). Espécies: ORDINÁRIO (valor exato, pago de uma vez), ESTIMATIVO (valor incerto, ex.: água, energia), GLOBAL (valor certo, pago em parcelas, ex.: contratos).
• Liquidação: verifica o direito adquirido do credor com base em títulos e documentos (art. 63).
• Pagamento: só após a liquidação; ordem de pagamento (art. 64).
• Regime: receitas pelo regime de CAIXA (arrecadadas) e despesas por COMPETÊNCIA (empenhadas) — art. 35.
• Restos a pagar (art. 36): empenhadas e não pagas até 31/12; processados (já liquidados) x não processados.
• Despesas de exercícios anteriores (art. 37): de exercício encerrado, sem empenho ou com empenho cancelado, pagas à conta de dotação específica.
• Suprimento de fundos/adiantamento (art. 68): despesas que não podem esperar o processamento normal; servidor presta contas.

EXECUÇÃO FINANCEIRA (LRF)
• Programação financeira e cronograma mensal de desembolso: até 30 dias após a publicação dos orçamentos (art. 8º).
• Limitação de empenho e movimentação financeira se a receita não comportar as metas (art. 9º), ao fim de cada bimestre.
""", [r("4320", "arts. 35 a 37, 53, 58 a 68"), r("lrf", "arts. 8º e 9º")], [
    Q("O empenho utilizado para despesas de valor não identificável previamente, como contas de energia elétrica, é o empenho:",
      ["ordinário.", "global.", "estimativo.", "por adiantamento.", "complementar."], 2,
      "Lei 4.320, art. 60, §2º.",
      ["Ordinário: valor exato, pagamento único.", "Global: valor certo parcelado.", "Adiantamento é regime de execução.", "Não é espécie clássica."], r("4320", "art. 60"), 1),
    Q("A ordem correta dos estágios da despesa pública, após a fixação, é:",
      ["liquidação, empenho e pagamento.", "empenho, liquidação e pagamento.", "pagamento, empenho e liquidação.", "empenho, pagamento e liquidação.", "lançamento, arrecadação e recolhimento."], 1,
      "Arts. 58 a 64 da Lei 4.320.",
      ["Empenho vem antes.", "Pagamento é o último.", "Liquidação precede o pagamento.", "São estágios da receita."], r("4320", "arts. 58 a 64"), 1),
    Q("Segundo a LRF, o Poder Executivo deve estabelecer a programação financeira e o cronograma de execução mensal de desembolso:",
      ["até o final do exercício.", "até 30 dias após a publicação dos orçamentos.", "a cada quadrimestre.", "apenas no primeiro ano do mandato.", "somente se houver déficit."], 1,
      "LRF, art. 8º.",
      ["Prazo incorreto.", "Não é quadrimestral.", "É anual.", "É obrigatório."], r("lrf", "art. 8º"), 2),
    Q("Despesas de exercício encerrado, para as quais o orçamento tinha crédito próprio mas que não foram processadas na época, devem ser pagas como:",
      ["restos a pagar não processados.", "despesas de exercícios anteriores, à conta de dotação específica.", "créditos extraordinários.", "suprimento de fundos.", "receita extraorçamentária."], 1,
      "Lei 4.320, art. 37.",
      ["Restos a pagar exigem empenho no exercício.", "Não é crédito extraordinário.", "Não é adiantamento.", "Não é receita."], r("4320", "art. 37"), 2),
])

T("ce-23", "Responsabilidade fiscal (LC 101/2000)", """
• Pilares: PLANEJAMENTO, TRANSPARÊNCIA, CONTROLE e RESPONSABILIZAÇÃO; ação planejada e transparente para prevenir riscos e corrigir desvios (art. 1º, §1º).
• Receita Corrente Líquida (art. 2º, IV): base dos limites; soma dos 12 meses (mês de referência + 11 anteriores), com deduções.

RENÚNCIA DE RECEITA (art. 14): concessão de benefício tributário exige estimativa de impacto no exercício e nos 2 seguintes, atender a LDO e: (I) demonstrar que a renúncia foi considerada na estimativa da LOA e não afeta as metas, OU (II) prever medidas de compensação (aumento de receita).

GERAÇÃO DE DESPESA (arts. 15 a 17)
• Criação/expansão de ação que aumente despesa: estimativa de impacto (exercício + 2 seguintes) e declaração do ordenador de adequação à LOA e compatibilidade com PPA e LDO (art. 16).
• Despesa obrigatória de caráter continuado: fixada por lei/ato, por período superior a 2 exercícios; exige estimativa e demonstração da origem dos recursos, com compensação (art. 17).

PESSOAL (arts. 18 a 23): limites 50% União / 60% Estados e Municípios; alerta 90%; prudencial 95%; recondução em 2 quadrimestres (1/3 no primeiro). Nulo ato que aumente despesa com pessoal nos 180 dias anteriores ao fim do mandato (art. 21).

TRANSFERÊNCIAS VOLUNTÁRIAS (art. 25): exigem dotação, regularidade fiscal, cumprimento dos limites; vedada para pagamento de pessoal.

FIM DE MANDATO (art. 42): vedado contrair, nos 2 últimos quadrimestres, obrigação que não possa ser paga integralmente no exercício ou sem disponibilidade de caixa para parcelas seguintes.

TRANSPARÊNCIA (arts. 48 a 55): planos, orçamentos, LDO, prestações de contas, RREO (bimestral, até 30 dias após o bimestre) e RGF (quadrimestral), com ampla divulgação, inclusive em meio eletrônico, e participação popular.
""", [r("lrf", "arts. 1º, 2º, 14 a 25, 42 e 48 a 55")], [
    Q("Segundo a LRF, considera-se despesa obrigatória de caráter continuado a despesa corrente derivada de lei ou ato que fixe obrigação legal de execução por período superior a:",
      ["um exercício.", "dois exercícios.", "três exercícios.", "quatro exercícios.", "um mandato."], 1,
      "Art. 17.",
      ["Prazo incorreto.", "Prazo incorreto.", "Prazo incorreto.", "Não é o critério."], r("lrf", "art. 17"), 1),
    Q("A concessão de benefício tributário que implique renúncia de receita deve estar acompanhada de estimativa do impacto orçamentário-financeiro:",
      ["apenas no exercício em que entrar em vigor.", "no exercício em que deva iniciar sua vigência e nos dois seguintes.", "nos quatro anos do PPA.", "apenas se superior a 1% da RCL.", "somente quando houver déficit."], 1,
      "Art. 14.",
      ["Incompleto.", "Prazo incorreto.", "Não há essa condição.", "Não há essa condição."], r("lrf", "art. 14"), 2),
    Q("O Relatório Resumido da Execução Orçamentária (RREO) é publicado:",
      ["anualmente.", "até 30 dias após o encerramento de cada bimestre.", "a cada quadrimestre.", "mensalmente, até o dia 10.", "apenas no fim do mandato."], 1,
      "CF, art. 165, §3º, e LRF, art. 52.",
      ["Periodicidade incorreta.", "É o RGF.", "Periodicidade incorreta.", "Periodicidade incorreta."], r("lrf", "art. 52"), 1),
    Q("Nos dois últimos quadrimestres do mandato, a LRF veda ao titular de Poder ou órgão:",
      ["realizar qualquer despesa.", "contrair obrigação de despesa que não possa ser cumprida integralmente dentro dele, ou que tenha parcelas a pagar no exercício seguinte sem suficiente disponibilidade de caixa.", "pagar restos a pagar processados.", "publicar o RGF.", "arrecadar tributos."], 1,
      "Art. 42.",
      ["Não há vedação total.", "Pagar é permitido.", "Publicar é obrigatório.", "Não faz sentido."], r("lrf", "art. 42"), 2),
])

T("ce-24", "CF arts. 165 a 169, Lei 4.320/1964 e LRF — visão integrada", """
VEDAÇÕES ORÇAMENTÁRIAS (CF, art. 167) — as mais cobradas
• Início de programas ou projetos não incluídos na LOA.
• Despesas ou obrigações que excedam os créditos orçamentários ou adicionais.
• REGRA DE OURO: operações de crédito que excedam as despesas de capital, ressalvadas as autorizadas por créditos suplementares/especiais com finalidade precisa, aprovados por maioria absoluta.
• Vinculação de receita de impostos, salvo exceções (saúde, educação, administração tributária, garantias etc.).
• Abertura de crédito suplementar ou especial sem autorização legislativa e sem indicação de recursos.
• Transposição, remanejamento ou transferência de recursos de uma categoria de programação para outra sem autorização legislativa.
• Concessão ou utilização de créditos ilimitados.

DUODÉCIMOS (art. 168): recursos dos Poderes Legislativo e Judiciário, MP e Defensoria entregues até o dia 20 de cada mês.

DESPESA COM PESSOAL (art. 169): não pode exceder limites da lei complementar (LRF). Para cumprir: reduzir em pelo menos 20% as despesas com cargos em comissão e funções de confiança; exonerar servidores não estáveis; e, se insuficiente, servidor estável pode perder o cargo por ato motivado (indenização de 1 remuneração por ano de serviço; cargo extinto, vedada recriação por 4 anos).

LIMITES DA LRF (art. 20, Estados): Legislativo + TCE 3%; Judiciário 6%; MP 2%; Executivo 49% da RCL. Alerta do TC aos 90% (art. 59, §1º, II); limite prudencial 95% (art. 22, parágrafo único) — vedados aumentos, criação de cargos, horas extras (salvo exceções); excesso eliminado em 2 quadrimestres, 1/3 no primeiro (art. 23).

LEI 4.320/1964: normas gerais de direito financeiro para elaboração e controle dos orçamentos e balanços da União, Estados, Municípios e DF; recepcionada com status de lei complementar.
""", [r("cf", "arts. 165 a 169"), r("4320", "arts. 1º a 46"), r("lrf", "arts. 18 a 23 e 59")], [
    Q("A chamada \"regra de ouro\" das finanças públicas (CF, art. 167, III) veda:",
      ["despesas de pessoal acima de 60% da RCL.", "operações de crédito que excedam o montante das despesas de capital, ressalvadas exceções aprovadas por maioria absoluta.", "a vinculação de taxas.", "o pagamento de juros.", "o déficit primário."], 1,
      "Art. 167, III.",
      ["É limite da LRF.", "Taxas não são o objeto.", "Não há essa vedação.", "Não é a regra de ouro."], r("cf", "art. 167, III"), 2),
    Q("Os recursos correspondentes às dotações orçamentárias do Legislativo, do Judiciário, do MP e da Defensoria são entregues:",
      ["anualmente, em parcela única.", "até o dia 20 de cada mês, em duodécimos.", "trimestralmente.", "conforme a vontade do Executivo.", "apenas mediante decisão judicial."], 1,
      "CF, art. 168.",
      ["Não é parcela única.", "Periodicidade incorreta.", "É obrigatório, não discricionário.", "Não depende de ordem judicial."], r("cf", "art. 168"), 1),
    Q("Para cumprir os limites de despesa com pessoal, a CF prevê, como primeira providência, a:",
      ["exoneração de servidores estáveis.", "redução em pelo menos 20% das despesas com cargos em comissão e funções de confiança.", "privatização de autarquias.", "suspensão de aposentadorias.", "redução do salário mínimo."], 1,
      "Art. 169, §3º, I.",
      ["É a última medida (§4º).", "Não prevista.", "Não prevista.", "Não prevista."], r("cf", "art. 169, §3º"), 2),
    Q("Nos Estados, o limite de despesa total com pessoal do Poder Judiciário, pela LRF, é de:",
      ["3% da RCL.", "6% da RCL.", "2% da RCL.", "49% da RCL.", "60% da RCL."], 1,
      "LRF, art. 20, II, b.",
      ["Legislativo + TCE.", "Ministério Público.", "Executivo.", "Limite global do Estado."], r("lrf", "art. 20"), 1),
])
