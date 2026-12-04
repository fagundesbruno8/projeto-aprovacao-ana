from common import T, Q, r

T("ce-01", "Direito Constitucional: aplicabilidade, direitos, organização do Estado e dos Poderes", """
APLICABILIDADE DAS NORMAS (José Afonso da Silva)
• Eficácia PLENA: aplicabilidade direta, imediata e integral; não depende de lei (ex.: art. 2º, separação dos Poderes).
• Eficácia CONTIDA: direta e imediata, mas a lei pode RESTRINGIR (ex.: art. 5º, XIII — livre exercício de profissão, "atendidas as qualificações que a lei estabelecer").
• Eficácia LIMITADA: indireta e mediata; depende de lei para produzir todos os efeitos. Subdivide-se em de princípio institutivo/organizativo (ex.: criação de órgãos "na forma da lei") e PROGRAMÁTICAS (metas do Estado, ex.: art. 196, saúde).

DIREITOS E GARANTIAS
• Individuais e coletivos (art. 5º), sociais (arts. 6º a 11), nacionalidade (12 e 13), políticos (14 a 16), partidos (17).
• Nacionalidade — cargos privativos de brasileiro NATO (art. 12, §3º): Presidente e Vice; Presidente da Câmara e do Senado; Ministro do STF; carreira diplomática; oficial das Forças Armadas; Ministro de Estado da Defesa.
• Direitos políticos (art. 14): voto obrigatório dos 18 aos 70 anos; facultativo para analfabetos, maiores de 70 e entre 16 e 18. Inelegíveis: inalistáveis e analfabetos.

ORGANIZAÇÃO DO ESTADO
• Federação: União, Estados, DF e Municípios, autônomos (art. 18).
• Competências: União — administrativa exclusiva (art. 21) e legislativa privativa (art. 22; ex.: direito civil, penal, trabalho, licitação — normas gerais); COMUM a todos (art. 23; ex.: proteger meio ambiente); CONCORRENTE União/Estados/DF (art. 24; ex.: direito financeiro, florestas, meio ambiente) — União edita normas gerais; Estados suplementam; inexistindo lei federal, o Estado exerce competência plena.
• Servidores públicos: arts. 39 a 41 (estabilidade após 3 anos).

PODERES E FUNÇÕES ESSENCIAIS
• Legislativo federal bicameral: Câmara (representantes do povo, sistema proporcional, mandato 4 anos) e Senado (representantes dos Estados, majoritário, 3 por Estado, mandato 8 anos).
• Executivo: Presidente (eleição majoritária em dois turnos). Judiciário: STF guarda a Constituição.
• Funções essenciais à Justiça: Ministério Público, Advocacia Pública, Advocacia e Defensoria Pública.

ORDEM ECONÔMICA E SOCIAL
• Art. 170: valorização do trabalho e livre iniciativa; princípios incluem soberania, propriedade privada e sua função social, livre concorrência, defesa do consumidor, DEFESA DO MEIO AMBIENTE (inclusive tratamento diferenciado conforme impacto), redução de desigualdades, busca do pleno emprego, tratamento favorecido a pequenas empresas.
• Política urbana (art. 182): plano diretor obrigatório para cidades com mais de 20 mil habitantes.
• Seguridade social (art. 194): saúde (direito de todos e dever do Estado), previdência (contributiva) e assistência social (a quem dela necessitar, independentemente de contribuição).
""", [r("cf", "arts. 1º a 24, 37 a 41, 44 a 135, 170 a 183, 194 a 204, 225")], [
    Q("A norma constitucional que assegura o livre exercício de qualquer trabalho, ofício ou profissão, \"atendidas as qualificações profissionais que a lei estabelecer\", é de eficácia:",
      ["plena.", "contida.", "limitada de princípio institutivo.", "limitada programática.", "exaurida."], 1,
      "Produz efeitos imediatos, mas a lei pode restringir: eficácia contida (art. 5º, XIII).",
      ["Plena não admite restrição por lei.", "Não depende de lei para ter efeitos.", "Não traça programa de governo.", "Eficácia exaurida refere-se a normas transitórias já aplicadas."], r("cf", "art. 5º, XIII"), 2),
    Q("É cargo privativo de brasileiro nato:",
      ["Senador da República.", "Ministro do Superior Tribunal de Justiça.", "Ministro do Supremo Tribunal Federal.", "Governador de Estado.", "Deputado Federal."], 2,
      "Art. 12, §3º, IV.",
      ["Só o Presidente do Senado é privativo.", "Não consta do rol.", "Não consta do rol.", "Só o Presidente da Câmara é privativo."], r("cf", "art. 12, §3º"), 1),
    Q("Legislar sobre florestas, caça, pesca, fauna, conservação da natureza, proteção do meio ambiente e controle da poluição é competência:",
      ["privativa da União.", "exclusiva dos Estados.", "concorrente da União, dos Estados e do DF.", "comum de todos os entes, sem normas gerais.", "exclusiva dos Municípios."], 2,
      "Art. 24, VI. A União edita normas gerais; os Estados suplementam (Municípios suplementam no interesse local, art. 30).",
      ["Não está no art. 22.", "Não é exclusiva.", "Comum (art. 23) é competência administrativa.", "Municípios suplementam no interesse local."], r("cf", "art. 24, VI"), 2),
    Q("Segundo a CF/88, a defesa do meio ambiente, inclusive mediante tratamento diferenciado conforme o impacto ambiental, é:",
      ["princípio da ordem econômica.", "objetivo exclusivo da política urbana.", "direito social do art. 6º.", "competência privativa dos Municípios.", "matéria vedada à iniciativa privada."], 0,
      "Art. 170, VI.",
      ["Não é só da política urbana.", "Não consta do art. 6º.", "É tarefa de todos os entes.", "Não há vedação."], r("cf", "art. 170, VI"), 2),
    Q("Sobre a seguridade social na CF/88, é correto afirmar:",
      ["a assistência social depende de contribuição.", "compreende saúde, previdência e assistência social; a assistência é prestada a quem dela necessitar, independentemente de contribuição.", "a saúde é restrita a contribuintes.", "a previdência é gratuita e universal.", "não inclui a saúde."], 1,
      "Arts. 194 e 203.",
      ["Independe de contribuição.", "Saúde é direito de todos.", "Previdência é contributiva.", "Inclui a saúde."], r("cf", "arts. 194 e 203"), 1),
])

T("ce-02", "Direito Administrativo: Estado, governo, conceito, fontes e regime", """
• Estado: povo, território e governo soberano; pessoa jurídica de direito público. Funções: legislativa, executiva (administrativa) e jurisdicional — exercidas de forma típica e atípica por cada Poder.
• Governo: atividade política de direção (fixa objetivos). Administração: aparelho e atividade que executa (neutra, hierarquizada, vinculada à lei).
• Direito Administrativo: ramo do direito público que disciplina a função administrativa, os órgãos, entidades e agentes que a exercem, e a relação com os administrados.
• No Brasil não é codificado: leis esparsas (9.784, 14.133, 8.429...).

FONTES
• Primária: LEI (em sentido amplo, incluindo a Constituição).
• Secundárias: doutrina, jurisprudência (súmulas vinculantes obrigam a Administração — art. 103-A CF), costumes (praxe administrativa) e princípios gerais.

REGIME JURÍDICO-ADMINISTRATIVO
• Prerrogativas (supremacia do interesse público): presunção de legitimidade, autoexecutoriedade, cláusulas exorbitantes, poder de polícia, prazos maiores em juízo.
• Sujeições (indisponibilidade): concurso, licitação, motivação, controle, publicidade.

PRINCÍPIOS — além do LIMPE: razoabilidade/proporcionalidade (adequação, necessidade, proporcionalidade em sentido estrito), motivação, segurança jurídica e proteção da confiança, autotutela (Súmula 473 STF), continuidade, especialidade (entidades presas à finalidade da lei que as criou), tutela/controle, hierarquia.
""", [r("cf", "arts. 2º, 37 e 103-A"), r("9784", "art. 2º")], [
    Q("É considerada fonte primária do Direito Administrativo:",
      ["a doutrina.", "a jurisprudência não vinculante.", "a lei.", "os costumes.", "os pareceres jurídicos."], 2,
      "A lei (inclusive a Constituição) é a fonte principal.",
      ["Fonte secundária.", "Fonte secundária.", "Fonte secundária.", "Não são fonte primária."], r("cf", "art. 37"), 1),
    Q("A súmula vinculante aprovada pelo STF:",
      ["vincula apenas o Poder Judiciário.", "vincula os demais órgãos do Judiciário e a Administração Pública direta e indireta, nas esferas federal, estadual e municipal.", "não se aplica à Administração estadual.", "tem efeito meramente recomendatório.", "só vincula o Legislativo."], 1,
      "Art. 103-A da CF.",
      ["Também vincula a Administração.", "Aplica-se a todas as esferas.", "É vinculante.", "Não vincula o Legislativo na função legislativa."], r("cf", "art. 103-A"), 2),
    Q("O princípio segundo o qual as entidades da administração indireta ficam vinculadas às finalidades definidas na lei que as criou é o da:",
      ["especialidade.", "hierarquia.", "continuidade.", "autotutela.", "publicidade."], 0,
      "Especialidade: a entidade não pode desviar-se da finalidade legal.",
      ["Hierarquia é relação interna de subordinação.", "Continuidade é dos serviços públicos.", "Autotutela é rever os próprios atos.", "Publicidade é transparência."], r("cf", "art. 37, XIX"), 2),
    Q("Na distinção doutrinária entre Governo e Administração, é correto dizer que a Administração:",
      ["fixa as diretrizes políticas do Estado com ampla discricionariedade.", "é o instrumental que executa as decisões, de forma neutra e vinculada à lei.", "exerce função jurisdicional típica.", "não está sujeita a controle.", "é exercida apenas pelo Legislativo."], 1,
      "Governo dirige (político); Administração executa (técnica, subordinada à lei).",
      ["Isso é Governo.", "Função jurisdicional é do Judiciário.", "Está sujeita a controle.", "Todos os Poderes administram."], r("cf", "art. 37"), 2),
])

T("ce-03", "Organização administrativa: órgãos, entidades e formas de atuação", """
TEORIA DO ÓRGÃO (imputação): a atuação do agente é atribuída ao órgão e, por meio dele, à pessoa jurídica. Órgãos NÃO têm personalidade jurídica (alguns têm capacidade processual para defender prerrogativas).

CLASSIFICAÇÃO DOS ÓRGÃOS (Hely Lopes Meirelles)
• Posição: independentes (cúpula dos Poderes: Presidência, Casas Legislativas, Tribunais), autônomos (Ministérios, Secretarias), superiores (direção, sem autonomia financeira: gabinetes, coordenadorias), subalternos (execução).
• Estrutura: simples (um só centro) x compostos (outros órgãos em sua estrutura).
• Atuação: singulares (um titular) x colegiados (decisão conjunta, ex.: CONSEMA, JARIA).

CENTRALIZAÇÃO, DESCENTRALIZAÇÃO, DESCONCENTRAÇÃO
• Descentralização política (entes federativos) x administrativa (outorga a entidades; delegação a particulares).
• Desconcentração: órgãos dentro da mesma pessoa; pode ser territorial (regionais do IMA), material (por assunto) ou hierárquica.

ADMINISTRAÇÃO INDIRETA (ver também NAP)
• Autarquias: de regime especial (agências reguladoras — dirigentes com mandato fixo); agências executivas (qualificação por contrato de gestão/plano estratégico).
• Consórcios públicos (Lei 11.107/2005): associação pública (direito público, integra a indireta de todos os consorciados) ou pessoa de direito privado.
• Em SC, a LC 741/2019 organiza a estrutura: administração direta (Gabinete do Governador, do Vice e Secretarias) e indireta (autarquias, fundações, empresas públicas e sociedades de economia mista).
""", [r("cf", "art. 37, XIX"), r("sc741", "arts. 2º a 4º")], [
    Q("Segundo a classificação de Hely Lopes Meirelles, as Secretarias de Estado são órgãos:",
      ["independentes.", "autônomos.", "superiores.", "subalternos.", "entidades autárquicas."], 1,
      "Órgãos autônomos: logo abaixo dos independentes, com autonomia administrativa e financeira.",
      ["Independentes são a cúpula dos Poderes.", "Superiores não têm autonomia financeira.", "Subalternos executam.", "Secretaria não é entidade."], r("sc741", "art. 3º"), 2),
    Q("Um conselho cujas decisões são tomadas pela manifestação conjunta de seus membros é classificado como órgão:",
      ["singular.", "colegiado.", "simples.", "independente.", "subalterno."], 1,
      "Órgão colegiado (ex.: CONSEMA, JARIA).",
      ["Singular tem um titular decidindo.", "Simples refere-se à estrutura.", "Independente refere-se à posição.", "Subalterno refere-se à posição."], r("sc14675", "art. 11"), 1),
    Q("A teoria que explica a atribuição dos atos do agente público à pessoa jurídica a que pertence é a teoria:",
      ["do mandato.", "da representação.", "do órgão (imputação volitiva).", "da culpa administrativa.", "do risco integral."], 2,
      "Teoria do órgão (Otto Gierke): vontade do agente imputada ao Estado.",
      ["Superada: o Estado não outorgaria mandato a si mesmo.", "Superada: equipara o Estado a incapaz.", "Teoria de responsabilidade.", "Teoria de responsabilidade."], r("cf", "art. 37, §6º"), 2),
    Q("Segundo a LC estadual 741/2019, integram a Administração Pública Estadual Indireta:",
      ["as Secretarias de Estado.", "autarquias, fundações públicas, empresas públicas e sociedades de economia mista.", "o Gabinete do Governador.", "os órgãos colegiados.", "as organizações sociais."], 1,
      "Art. 4º da LC 741/2019.",
      ["Integram a direta.", "Integra a direta.", "São órgãos.", "Pertencem ao terceiro setor."], r("sc741", "art. 4º"), 1),
])

T("ce-04", "Terceiro setor: OS, OSCIP, MROSC e entidades paraestatais", """
SERVIÇOS SOCIAIS AUTÔNOMOS (Sistema S: SESI, SENAI, SESC, SENAC, SEBRAE...)
• Pessoas jurídicas de direito privado, sem fins lucrativos, criadas com autorização legal, mantidas por contribuições parafiscais. Não integram a administração indireta.
• Sujeitos ao controle do Tribunal de Contas; segundo o STF, não precisam de concurso público, mas devem seguir processo seletivo objetivo.

ORGANIZAÇÕES SOCIAIS — OS (Lei 9.637/1998)
• Qualificação DISCRICIONÁRIA pelo Poder Executivo (conveniência e oportunidade).
• Áreas: ensino, pesquisa científica, desenvolvimento tecnológico, PROTEÇÃO E PRESERVAÇÃO DO MEIO AMBIENTE, cultura e saúde.
• Vínculo: CONTRATO DE GESTÃO. Conselho de administração com 20% a 40% de representantes do Poder Público.
• Pode receber recursos, bens públicos (permissão de uso) e servidores cedidos.

OSCIP (Lei 9.790/1999)
• Qualificação VINCULADA, concedida pelo Ministério da Justiça, preenchidos os requisitos.
• Vínculo: TERMO DE PARCERIA. Não podem ser OSCIP: sociedades comerciais, sindicatos, instituições religiosas, partidos políticos, OS, entre outras.

MROSC — Marco Regulatório das OSCs (Lei 13.019/2014)
• Termo de COLABORAÇÃO: proposta da Administração, com transferência de recursos.
• Termo de FOMENTO: proposta da OSC, com transferência de recursos.
• Acordo de COOPERAÇÃO: sem transferência de recursos financeiros.
• Seleção em regra por CHAMAMENTO PÚBLICO (com hipóteses de dispensa e inexigibilidade).

ENTIDADES DE APOIO: fundações, associações ou cooperativas de direito privado que apoiam hospitais e universidades públicas por convênio.
""", [r("9637", "arts. 1º a 7º"), r("9790", "arts. 1º a 10"), r("13019", "arts. 2º, 16, 17 e 24")], [
    Q("O instrumento que formaliza a parceria entre o Poder Público e uma Organização Social (Lei 9.637/1998) é o:",
      ["termo de parceria.", "contrato de gestão.", "termo de fomento.", "convênio de cooperação técnica.", "contrato de concessão."], 1,
      "OS → contrato de gestão.",
      ["É da OSCIP.", "É do MROSC.", "Não é o instrumento da OS.", "É de serviços públicos delegados."], r("9637", "art. 5º"), 1),
    Q("Sobre a qualificação como OSCIP, é correto afirmar:",
      ["é ato discricionário do Ministro da área.", "é ato vinculado, concedido pelo Ministério da Justiça a quem preencher os requisitos legais.", "pode ser concedida a sociedades comerciais.", "depende de contrato de gestão.", "é concedida a partidos políticos."], 1,
      "Lei 9.790/1999, arts. 1º, 2º, 5º e 6º.",
      ["Discricionária é a qualificação de OS.", "Sociedades comerciais são vedadas.", "Instrumento é termo de parceria.", "Partidos são vedados."], r("9790", "arts. 2º e 6º"), 2),
    Q("No MROSC (Lei 13.019/2014), a parceria proposta pela organização da sociedade civil, com transferência de recursos, é formalizada por:",
      ["termo de colaboração.", "termo de fomento.", "acordo de cooperação.", "contrato de gestão.", "termo de parceria."], 1,
      "Termo de fomento: iniciativa da OSC.",
      ["Colaboração é proposta da Administração.", "Acordo de cooperação não envolve recursos financeiros.", "É de OS.", "É de OSCIP."], r("13019", "art. 2º"), 2),
    Q("Entre as áreas em que uma entidade pode ser qualificada como Organização Social está:",
      ["comércio varejista.", "proteção e preservação do meio ambiente.", "atividade partidária.", "segurança privada armada.", "exploração de jogos."], 1,
      "Lei 9.637/1998, art. 1º.",
      ["Atividade lucrativa.", "Vedada.", "Não prevista.", "Não prevista."], r("9637", "art. 1º"), 1),
])

T("ce-05", "Atos administrativos: classificação, vícios e extinção", """
(ver também Noções de Adm. Pública — elementos e atributos)

CLASSIFICAÇÕES
• Vinculado (sem margem de escolha) x discricionário (margem quanto a motivo/objeto, dentro da lei).
• Simples (uma vontade), complexo (duas ou mais vontades de órgãos diferentes formando UM ato — ex. clássico: aposentadoria, segundo o STF, aperfeiçoa-se com o registro no Tribunal de Contas), composto (um ato principal + outro acessório de aprovação/visto).
• Gerais (abstratos, ex.: regulamento) x individuais (destinatários determinados).
• De império (prerrogativas), de gestão e de expediente (rotina).

TEORIA DOS MOTIVOS DETERMINANTES: se a Administração declara um motivo, fica vinculada a ele; motivo falso ou inexistente invalida o ato, mesmo que não fosse obrigatório motivar (ex.: exoneração de cargo em comissão).

MOTIVAÇÃO OBRIGATÓRIA (Lei 9.784, art. 50): atos que neguem/limitem direitos, imponham sanções, decidam processos seletivos, dispensem licitação, decidam recursos, deixem de aplicar jurisprudência, anulem/revoguem/suspendam/convalidem. Pode ser por remissão a pareceres (motivação aliunde).

VÍCIOS
• Competência: excesso de poder; usurpação de função; função de fato. • Finalidade: desvio de poder (insanável). • Forma: preterição de formalidade essencial. • Motivo: inexistente ou falso. • Objeto: ilícito, impossível.

EXTINÇÃO: anulação (ilegalidade, ex tunc, 5 anos para atos favoráveis), revogação (mérito, ex nunc, não cabe em atos vinculados, consumados ou que geraram direito adquirido), cassação, caducidade, contraposição, renúncia.
""", [r("9784", "arts. 50, 53 a 55")], [
    Q("Pela teoria dos motivos determinantes, quando a Administração motiva um ato discricionário:",
      ["pode alterar livremente o motivo depois.", "fica vinculada aos motivos declarados; se forem falsos, o ato é inválido.", "o motivo é irrelevante para a validade.", "o ato vira automaticamente vinculado em todos os aspectos.", "dispensa-se o controle judicial."], 1,
      "Motivos declarados passam a condicionar a validade.",
      ["Não pode alterar.", "O motivo é relevante.", "Não se torna vinculado em tudo.", "Há controle de legalidade."], r("9784", "art. 50"), 2),
    Q("Segundo a Lei 9.784/1999, deve ser motivado o ato administrativo que:",
      ["designa servidor para comissão de sindicância por portaria simples, sempre.", "dispense ou declare a inexigibilidade de processo licitatório.", "convoque reunião interna.", "conceda férias regulamentares.", "publique edital de concurso."], 1,
      "Art. 50, IV.",
      ["Não está no rol do art. 50.", "Não está no rol.", "Não está no rol.", "Não está no rol."], r("9784", "art. 50"), 2),
    Q("O ato que resulta da manifestação de dois ou mais órgãos cujas vontades se fundem para formar um único ato é chamado:",
      ["simples.", "composto.", "complexo.", "de expediente.", "geral."], 2,
      "Ato complexo: vontades de órgãos diversos formam um só ato.",
      ["Simples: uma vontade.", "Composto: ato principal + acessório.", "Expediente: rotina.", "Geral: destinatários indeterminados."], r("9784", "art. 53"), 2),
    Q("O desvio de finalidade, como vício do ato administrativo:",
      ["pode ser sempre convalidado.", "é vício insanável, gerando a nulidade do ato.", "só ocorre em atos vinculados.", "é vício de forma.", "não pode ser apreciado pelo Judiciário."], 1,
      "Desvio de poder não admite convalidação.",
      ["Não é sanável.", "Ocorre também em atos discricionários.", "É vício de finalidade.", "O Judiciário controla legalidade."], r("9784", "art. 55"), 2),
])

T("ce-06", "Agentes públicos e o Estatuto dos Servidores de SC (Lei 6.745/1985)", """
ESPÉCIES DE AGENTES
• Políticos (mandatários e Secretários), servidores estatutários (cargo), empregados públicos (CLT, emprego), temporários (art. 37, IX — necessidade temporária de excepcional interesse público), particulares em colaboração (mesários, jurados, delegatários).
• Cargo: conjunto de atribuições criado por lei, com denominação e vencimento. Função de confiança: só para efetivos. Cargo em comissão: livre nomeação (direção, chefia, assessoramento).

PROVIMENTO
• Originário: nomeação (efetivo exige concurso). • Derivado: promoção, readaptação, reversão (retorno do aposentado), aproveitamento (retorno do disponível), reintegração (retorno após invalidação da demissão), recondução.
• No Estatuto de SC: readaptação ocorre quando a saúde do servidor recomenda atribuições compatíveis, NÃO implica mudança de cargo e tem prazo certo (art. 35, §1º), sem decesso nem aumento de remuneração (art. 36). Recondução é a volta ao cargo anterior por reintegração de outrem ou, sendo estável, inabilitação em estágio probatório de outro cargo (art. 37).

ESTÁGIO PROBATÓRIO E ESTABILIDADE
• CF art. 41: estável após 3 anos de efetivo exercício, com avaliação especial de desempenho por comissão.
• Estatuto SC (art. 15, redação da LC 605/2013): estágio probatório de 3 anos; requisitos incluem idoneidade moral, assiduidade e pontualidade, disciplina, entre outros.
• Perda do cargo do estável: sentença transitada em julgado; processo administrativo com ampla defesa; avaliação periódica de desempenho (na forma de lei complementar); excesso de despesa com pessoal (art. 169, §4º).
• Vitaliciedade (magistrados, membros do MP e dos Tribunais de Contas): perda só por sentença judicial.
• Acumulação (art. 37, XVI): vedada, salvo com compatibilidade de horários: dois de professor; um de professor + um técnico ou científico; dois de profissionais de saúde regulamentados.

REGIME DISCIPLINAR (Lei 6.745/1985)
• Penas (art. 136): repreensão verbal; repreensão escrita; suspensão; destituição de cargo de confiança; demissão simples; demissão qualificada; cassação de aposentadoria; cassação de disponibilidade.
• Demissão e cassação são aplicadas pela autoridade competente para nomear ou aposentar (art. 148).
• Prescrição (art. 150): 2 anos (repreensão, suspensão, destituição de cargo de confiança); 5 anos (demissão, cassação). Conta da data em que o fato se tornou conhecido pela autoridade; interrompe-se com a instauração e com o julgamento do processo disciplinar. Se também for crime e a prescrição penal for maior que 5 anos, aplica-se a penal (art. 151).
• Sindicância prévia quando a autoria/materialidade não estiverem claras; o processo disciplinar é conduzido por comissão e tem fases de instalação, instrução, defesa e relatório/julgamento.
""", [r("cf", "arts. 37 a 41"), r("sc6745", "arts. 15, 35 a 37, 136, 148, 150 e 151")], [
    Q("Segundo o Estatuto dos Servidores de SC (redação dada pela LC 605/2013), o estágio probatório tem duração de:",
      ["1 ano.", "2 anos.", "3 anos de efetivo exercício.", "4 anos.", "5 anos."], 2,
      "Art. 15 da Lei 6.745/1985, com a redação da LC 605/2013 — alinhado ao art. 41 da CF.",
      ["Prazo incorreto.", "Era a redação original, já alterada.", "Prazo incorreto.", "Prazo incorreto."], r("sc6745", "art. 15"), 2),
    Q("NÃO é pena disciplinar prevista no art. 136 da Lei 6.745/1985:",
      ["repreensão escrita.", "suspensão.", "demissão qualificada.", "advertência pecuniária.", "cassação de disponibilidade."], 3,
      "O rol traz repreensão verbal e escrita, suspensão, destituição de cargo de confiança, demissão simples e qualificada, cassação de aposentadoria e de disponibilidade.",
      ["Está no rol.", "Está no rol.", "Está no rol.", "Está no rol."], r("sc6745", "art. 136"), 2),
    Q("No Estatuto de SC, a ação disciplinar quanto aos fatos punidos com demissão prescreve em:",
      ["2 anos.", "3 anos.", "5 anos, ressalvada a hipótese de o fato também ser crime com prescrição penal maior.", "8 anos.", "nunca prescreve."], 2,
      "Art. 150, II, e art. 151.",
      ["Prazo das penas mais leves.", "Prazo incorreto.", "É prescritível.", "Prazo da improbidade."], r("sc6745", "arts. 150 e 151"), 2),
    Q("O retorno do servidor estável ao cargo anteriormente ocupado, por ter sido inabilitado em estágio probatório de outro cargo, denomina-se:",
      ["reversão.", "reintegração.", "recondução.", "aproveitamento.", "readaptação."], 2,
      "Art. 37 da Lei 6.745/1985 (e art. 41, §2º, CF para o caso de reintegração de outrem).",
      ["Reversão é retorno do aposentado.", "Reintegração é retorno após anulação da demissão.", "Aproveitamento é retorno do disponível.", "Readaptação é por limitação de saúde."], r("sc6745", "art. 37"), 1),
    Q("Segundo a CF/88, é permitida a acumulação remunerada, com compatibilidade de horários, de:",
      ["dois cargos técnicos quaisquer.", "um cargo de professor com outro técnico ou científico.", "três cargos de professor.", "cargo de analista com qualquer emprego privado incompatível.", "dois cargos em comissão."], 1,
      "Art. 37, XVI, b.",
      ["Exige-se que um seja de professor.", "Máximo de dois.", "Emprego privado não é o tema da norma.", "Não está nas exceções."], r("cf", "art. 37, XVI"), 1),
])

T("ce-07", "Poderes administrativos e abuso de poder", """
• Poder VINCULADO: a lei define todos os elementos; não há escolha.
• Poder DISCRICIONÁRIO: margem de escolha (conveniência e oportunidade) dentro da lei; controle judicial só de legalidade, razoabilidade e proporcionalidade.
• Poder HIERÁRQUICO: ordenar, fiscalizar, rever, delegar e avocar dentro da mesma pessoa jurídica. Não existe entre administração direta e indireta.
• Poder DISCIPLINAR: apurar infrações e aplicar penalidades a servidores e a quem tem vínculo especial com a Administração (ex.: contratados).
• Poder REGULAMENTAR (normativo): editar regulamentos para fiel execução das leis (decreto regulamentar, art. 84, IV, CF); decreto autônomo apenas nas hipóteses do art. 84, VI (organização sem aumento de despesa nem criação/extinção de órgãos; extinção de cargos vagos). Não pode inovar criando obrigações não previstas em lei.
• Poder de POLÍCIA: condicionar e restringir o uso de bens, atividades e direitos em benefício do interesse coletivo (conceito no art. 78 do CTN). Atributos: discricionariedade (em regra), autoexecutoriedade, coercibilidade. Ciclo: ordem → consentimento (licença/autorização) → fiscalização → sanção. Licenciamento e fiscalização ambiental do IMA são poder de polícia.
• ABUSO DE PODER: excesso de poder (age além da competência) e desvio de poder/finalidade (age com competência, mas para fim diverso do previsto). A omissão ilegal também é abuso.
""", [r("cf", "art. 84, IV e VI")], [
    Q("Ao licenciar e fiscalizar atividades potencialmente poluidoras, o IMA exerce o poder:",
      ["hierárquico.", "disciplinar.", "de polícia.", "regulamentar autônomo.", "jurisdicional."], 2,
      "Condicionar atividades privadas ao interesse coletivo: poder de polícia.",
      ["Hierárquico é interno.", "Disciplinar alcança quem tem vínculo especial.", "Não é edição de decreto.", "Não é função do Executivo."], r("sc17354", "art. 2º"), 1),
    Q("O agente que, sendo competente, pratica o ato visando fim diverso do interesse público previsto em lei incorre em:",
      ["excesso de poder.", "desvio de finalidade.", "usurpação de função.", "poder vinculado.", "avocação."], 1,
      "Desvio de poder/finalidade.",
      ["Excesso é extrapolar a competência.", "Usurpação é exercício por quem não é agente.", "Não é vício.", "Avocação é instituto legítimo."], r("9784", "art. 2º"), 1),
    Q("São atributos do poder de polícia:",
      ["discricionariedade, autoexecutoriedade e coercibilidade.", "hierarquia, delegação e avocação.", "presunção de legitimidade apenas.", "imprescritibilidade e gratuidade.", "vitaliciedade e inamovibilidade."], 0,
      "Atributos clássicos do poder de polícia.",
      ["São prerrogativas do poder hierárquico.", "Incompleto.", "Não são atributos.", "Garantias da magistratura."], r("cf", "art. 145, II"), 1),
    Q("O decreto que regulamenta uma lei para sua fiel execução decorre do poder:",
      ["disciplinar.", "regulamentar.", "de polícia.", "hierárquico.", "vinculado."], 1,
      "Art. 84, IV, da CF.",
      ["Não se trata de punição.", "Não é restrição de direito individual.", "Não é organização interna.", "Não é uma classificação de poder normativo."], r("cf", "art. 84, IV"), 1),
])

T("ce-08", "Controle da Administração Pública", """
CLASSIFICAÇÕES
• Quanto ao órgão: administrativo (autotutela), legislativo/parlamentar (com auxílio do Tribunal de Contas), judicial (só legalidade, mediante provocação), social (cidadão, ouvidorias, LAI).
• Quanto à localização: interno (dentro do mesmo Poder) x externo (por outro Poder ou TC).
• Quanto ao momento: prévio, concomitante, posterior.
• Quanto ao aspecto: legalidade x mérito (mérito só pela própria Administração).

CONTROLE EXTERNO (arts. 70 a 75 da CF) — modelo federal aplicado aos Estados por simetria
• Fiscalização contábil, financeira, orçamentária, operacional e patrimonial: legalidade, legitimidade e ECONOMICIDADE.
• Tribunal de Contas: emite PARECER PRÉVIO sobre as contas do Chefe do Executivo (quem julga é o Legislativo); JULGA as contas dos demais administradores; aprecia a legalidade de admissões (exceto cargos em comissão) e de aposentadorias para fins de registro; aplica sanções; pode SUSTAR atos; contratos são sustados pelo Legislativo (se este não agir em 90 dias, o TC decide).
• Qualquer cidadão, partido, associação ou sindicato pode denunciar irregularidades ao TC.

CONTROLE INTERNO (art. 74): avaliar metas e programas, comprovar legalidade, apoiar o controle externo; responsáveis que souberem de irregularidade devem dar ciência ao TC, sob pena de responsabilidade solidária.

CONTROLE JUDICIAL: mandado de segurança, ação popular, ação civil pública, habeas data, ações ordinárias. Não revoga atos administrativos de outro Poder.
""", [r("cf", "arts. 70 a 75")], [
    Q("Em relação às contas anuais do Chefe do Poder Executivo, o Tribunal de Contas:",
      ["julga as contas.", "emite parecer prévio, cabendo o julgamento ao Poder Legislativo.", "não tem competência.", "aprova as contas por decreto.", "julga em conjunto com o Judiciário."], 1,
      "Art. 71, I, da CF.",
      ["O TC julga as contas dos demais administradores (art. 71, II).", "Tem competência opinativa.", "Não há essa forma.", "O Judiciário não participa."], r("cf", "art. 71"), 1),
    Q("O controle feito pela Administração sobre seus próprios atos, podendo anulá-los ou revogá-los, denomina-se:",
      ["controle externo.", "autotutela.", "controle judicial.", "tutela ministerial.", "controle social."], 1,
      "Autotutela (Súmula 473 do STF).",
      ["É de outro Poder.", "Só legalidade e por provocação.", "Tutela é sobre entidades da indireta.", "É exercido pela sociedade."], r("9784", "art. 53"), 1),
    Q("Para fins de registro, o Tribunal de Contas aprecia a legalidade dos atos de admissão de pessoal, EXCETO:",
      ["nomeações para cargos efetivos.", "nomeações para cargo de provimento em comissão.", "contratações de empregados públicos.", "admissões na administração indireta.", "aposentadorias."], 1,
      "Art. 71, III: excetuadas as nomeações para cargo em comissão.",
      ["Sujeitas a registro.", "Sujeitas a registro.", "Sujeitas a registro.", "Aposentadorias são apreciadas para registro."], r("cf", "art. 71, III"), 2),
    Q("A fiscalização exercida pelo controle externo abrange os aspectos de:",
      ["legalidade, legitimidade e economicidade.", "apenas legalidade.", "conveniência e oportunidade política.", "somente economicidade.", "apenas aspectos penais."], 0,
      "Art. 70, caput.",
      ["Incompleto.", "Mérito político não é objeto.", "Incompleto.", "Não é controle penal."], r("cf", "art. 70"), 1),
])

T("ce-09", "Responsabilidade civil do Estado", """
• Art. 37, §6º, CF: pessoas jurídicas de direito público e as de direito privado PRESTADORAS DE SERVIÇO PÚBLICO respondem pelos danos que seus agentes, NESSA QUALIDADE, causarem a terceiros, assegurado o direito de REGRESSO contra o responsável nos casos de DOLO ou CULPA.
• Teoria adotada: risco administrativo → responsabilidade OBJETIVA (basta conduta, dano e nexo causal; não precisa provar culpa).
• Excludentes (rompem o nexo): culpa exclusiva da vítima, caso fortuito/força maior, fato exclusivo de terceiro. Atenuante: culpa concorrente da vítima.
• Risco integral (não admite excludentes): hipóteses excepcionais, como dano nuclear e, segundo o STJ, dano ambiental (no âmbito civil).
• Omissão: tradicionalmente subjetiva (culpa anônima/falta do serviço). O STF admite responsabilidade objetiva quando havia dever ESPECÍFICO de agir — ex.: morte de detento sob custódia (Tema 592: responde quando descumprido o dever de proteção do art. 5º, XLIX).
• Concessionárias respondem objetivamente também perante não usuários (STF, Tema 130).
• Dupla garantia (STF, Tema 940): a vítima deve acionar o Estado (ou a prestadora), não o agente diretamente; o Estado depois cobra do agente em regresso, provando dolo ou culpa.
• Prescrição da pretensão contra a Fazenda: 5 anos (Decreto 20.910/1932). Ressarcimento ao erário por ilícito doloso de improbidade é imprescritível (Tema 897).
""", [r("cf", "art. 37, §6º")], [
    Q("Segundo o art. 37, §6º, da CF, a responsabilidade civil das pessoas jurídicas de direito público pelos danos causados por seus agentes é, em regra:",
      ["subjetiva, exigindo prova de culpa.", "objetiva, baseada no risco administrativo.", "inexistente.", "integral, sem excludentes.", "exclusiva do agente."], 1,
      "Teoria do risco administrativo.",
      ["A culpa é exigida só na ação regressiva contra o agente.", "Existe.", "O risco administrativo admite excludentes.", "A vítima aciona o Estado."], r("cf", "art. 37, §6º"), 1),
    Q("É excludente da responsabilidade civil do Estado:",
      ["culpa concorrente da vítima.", "culpa exclusiva da vítima.", "dolo do agente público.", "ausência de culpa do Estado.", "dano de pequeno valor."], 1,
      "Culpa exclusiva da vítima rompe o nexo causal.",
      ["É atenuante.", "Dolo do agente não exclui a responsabilidade do Estado.", "A responsabilidade é objetiva.", "Valor não exclui."], r("cf", "art. 37, §6º"), 1),
    Q("Segundo o STF (Tema 940), a vítima de dano causado por agente público no exercício da função deve:",
      ["propor a ação diretamente contra o agente.", "propor a ação contra o Estado, que pode depois agir em regresso contra o agente culpado.", "escolher livremente entre o agente e o Estado.", "acionar ambos obrigatoriamente.", "recorrer apenas à via administrativa."], 1,
      "Tese da dupla garantia.",
      ["O STF afastou.", "O STF afastou a escolha.", "Não há litisconsórcio obrigatório.", "A via judicial é possível."], r("cf", "art. 37, §6º"), 2),
    Q("Em caso de morte de detento em estabelecimento prisional, o STF (Tema 592) entende que o Estado:",
      ["nunca responde, por se tratar de omissão.", "responde quando descumprido o dever específico de proteção previsto no art. 5º, XLIX, da CF.", "responde apenas se provada culpa individual de um agente identificado.", "responde de forma integral, sem qualquer excludente.", "transfere a responsabilidade à família."], 1,
      "Dever específico de custódia → responsabilidade objetiva, salvo quando demonstrado que a morte não poderia ser evitada.",
      ["Há responsabilidade nesse caso.", "Não exige individualizar culpa.", "Admite-se prova de que a morte era inevitável.", "Não há essa transferência."], r("cf", "arts. 5º, XLIX, e 37, §6º"), 3),
])

T("ce-10", "Serviços públicos", """
• Conceito: atividade de oferecimento de utilidade ou comodidade material à coletividade, prestada pelo Estado ou por delegados, sob regime de direito público.
• Art. 175 CF: incumbe ao Poder Público, na forma da lei, diretamente ou sob regime de concessão ou permissão, SEMPRE através de LICITAÇÃO, a prestação de serviços públicos.

PRINCÍPIOS — serviço adequado (Lei 8.987/1995, art. 6º, §1º): regularidade, continuidade, eficiência, segurança, atualidade, generalidade, cortesia na prestação e modicidade das tarifas.
• Não é descontinuidade a interrupção em situação de emergência ou, após aviso prévio, por razões técnicas/de segurança ou por inadimplemento do usuário, considerado o interesse da coletividade (art. 6º, §3º).

CLASSIFICAÇÃO
• Uti universi (gerais, indivisíveis — iluminação pública) x uti singuli (individuais, mensuráveis — água, energia).
• Próprios (o Estado presta diretamente ou delega) x impróprios.
• Delegáveis x indelegáveis.

FORMAS DE DELEGAÇÃO
• Concessão: contrato, por prazo determinado, a pessoa jurídica ou consórcio, mediante licitação (concorrência ou diálogo competitivo); concessionário assume o risco.
• Permissão: contrato de adesão, precário e revogável, a pessoa física ou jurídica, mediante licitação.
• Autorização: ato unilateral, discricionário, precário.
• PPP (Lei 11.079/2004): concessão patrocinada ou administrativa, com contraprestação do parceiro público.
""", [r("cf", "art. 175")], [
    Q("Segundo o art. 175 da CF, a prestação de serviços públicos por concessão ou permissão será feita:",
      ["livremente, por escolha do gestor.", "sempre através de licitação.", "somente a pessoas físicas.", "sem necessidade de lei.", "apenas pela União."], 1,
      "Art. 175, caput.",
      ["Exige licitação.", "Concessão é para pessoas jurídicas ou consórcios.", "Exige lei.", "Todos os entes prestam serviços."], r("cf", "art. 175"), 1),
    Q("A interrupção do fornecimento de serviço por inadimplemento do usuário, após aviso prévio e considerado o interesse da coletividade:",
      ["é sempre ilegal.", "não caracteriza descontinuidade do serviço, nos termos da Lei 8.987/1995.", "exige ordem judicial.", "é proibida em qualquer serviço.", "configura improbidade."], 1,
      "Art. 6º, §3º, II, da Lei 8.987/1995.",
      ["A lei admite.", "Não exige ordem judicial.", "Admite-se com requisitos.", "Não é improbidade."], r("cf", "art. 175"), 2),
    Q("A delegação de serviço público formalizada por contrato de adesão, de natureza precária, é a:",
      ["concessão.", "permissão.", "autorização.", "parceria público-privada.", "desapropriação."], 1,
      "Permissão: contrato de adesão, precário (Lei 8.987, art. 40).",
      ["Concessão tem prazo e mais estabilidade.", "Autorização é ato unilateral.", "PPP é espécie de concessão.", "Não é delegação."], r("cf", "art. 175"), 1),
    Q("A iluminação pública, prestada à coletividade sem possibilidade de mensurar a utilização individual, é serviço:",
      ["uti singuli.", "uti universi.", "impróprio.", "privado.", "delegado por autorização."], 1,
      "Serviço geral, indivisível.",
      ["Uti singuli é mensurável.", "Não é essa a classificação pertinente.", "É serviço público.", "Não há essa característica."], r("cf", "art. 175"), 1),
])

T("ce-11", "LINDB (Decreto-Lei 4.657/1942)", """
VIGÊNCIA (arts. 1º e 2º)
• Salvo disposição contrária, a lei começa a vigorar em todo o país 45 DIAS depois de oficialmente publicada; no estrangeiro, 3 MESES.
• Nova publicação do texto para correção, antes de entrar em vigor: o prazo recomeça. Correções a texto já em vigor são consideradas lei nova.
• A lei vigora até que outra a modifique ou revogue (princípio da continuidade). Revogação expressa ou tácita (incompatibilidade ou regulação inteira da matéria).
• Lei nova geral não revoga a especial, nem a especial revoga a geral (podem conviver).
• Repristinação: a lei revogada NÃO se restaura pela revogação da revogadora, salvo disposição EXPRESSA.

APLICAÇÃO E INTEGRAÇÃO
• Ninguém se escusa de cumprir a lei alegando que não a conhece (art. 3º).
• Lacuna: o juiz decide de acordo com a ANALOGIA, os COSTUMES e os PRINCÍPIOS GERAIS DE DIREITO (art. 4º).
• Na aplicação, atende-se aos fins sociais e às exigências do bem comum (art. 5º).
• A lei nova respeita o ATO JURÍDICO PERFEITO, o DIREITO ADQUIRIDO e a COISA JULGADA (art. 6º).
• Conflitos no espaço: estatuto pessoal pela lei do domicílio (art. 7º).

SEGURANÇA JURÍDICA NA ADMINISTRAÇÃO (arts. 20 a 30, Lei 13.655/2018)
• Não se decide com base em valores jurídicos abstratos sem considerar as consequências práticas (art. 20).
• A invalidação de ato deve indicar suas consequências jurídicas e administrativas (art. 21).
• Consideram-se os obstáculos e dificuldades reais do gestor (art. 22).
• Nova interpretação com novo dever: prever regime de transição (art. 23).
• Revisão de ato considera as orientações gerais da época (art. 24).
• Compromisso com interessados para eliminar irregularidade/incerteza (art. 26).
• O agente responde pessoalmente por suas decisões ou opiniões técnicas apenas em caso de DOLO ou ERRO GROSSEIRO (art. 28).
• Consulta pública prévia para atos normativos (art. 29); autoridades devem aumentar a segurança jurídica com regulamentos, súmulas e respostas a consultas (art. 30).
""", [r("lindb", "arts. 1º a 7º e 20 a 30")], [
    Q("Não havendo disposição em contrário, a lei começa a vigorar no país:",
      ["na data da publicação.", "30 dias após a publicação.", "45 dias após oficialmente publicada.", "90 dias após a publicação.", "no primeiro dia do ano seguinte."], 2,
      "LINDB, art. 1º.",
      ["Só se a lei assim dispuser.", "Prazo incorreto.", "É o prazo no estrangeiro (3 meses).", "Não há essa regra geral."], r("lindb", "art. 1º"), 1),
    Q("Quando a lei for omissa, o juiz decidirá de acordo com:",
      ["a doutrina majoritária, apenas.", "a analogia, os costumes e os princípios gerais de direito.", "a vontade das partes.", "o direito estrangeiro.", "a equidade, exclusivamente."], 1,
      "LINDB, art. 4º.",
      ["Não é a regra legal.", "Não é critério de integração.", "Não é critério de integração.", "Equidade só quando a lei autoriza."], r("lindb", "art. 4º"), 1),
    Q("Segundo a LINDB, o agente público responderá pessoalmente por suas decisões ou opiniões técnicas em caso de:",
      ["qualquer erro.", "culpa leve.", "dolo ou erro grosseiro.", "divergência com o Tribunal de Contas.", "mudança de jurisprudência posterior."], 2,
      "Art. 28 (Lei 13.655/2018).",
      ["Não basta qualquer erro.", "Culpa leve não basta.", "Divergência não gera, por si, responsabilidade.", "Mudança posterior não gera responsabilidade."], r("lindb", "art. 28"), 2),
    Q("Sobre a repristinação, a LINDB determina que:",
      ["a lei revogada se restaura automaticamente quando a revogadora perde vigência.", "salvo disposição em contrário, a lei revogada não se restaura por ter a lei revogadora perdido a vigência.", "é proibida em qualquer caso.", "depende de decisão judicial.", "só ocorre em leis penais."], 1,
      "Art. 2º, §3º.",
      ["Não há repristinação automática.", "É possível se expressa.", "Não depende do Judiciário.", "Não há essa restrição."], r("lindb", "art. 2º, §3º"), 2),
])
