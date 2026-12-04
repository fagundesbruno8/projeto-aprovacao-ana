from common import T, Q, r

T("lea-01", "CF/88, art. 225 — Do Meio Ambiente", """
CAPUT: todos têm direito ao meio ambiente ecologicamente equilibrado, bem de uso comum do povo e essencial à sadia qualidade de vida, impondo-se ao PODER PÚBLICO e à COLETIVIDADE o dever de defendê-lo e preservá-lo para as presentes e futuras gerações (solidariedade intergeracional).

§1º — INCUMBÊNCIAS DO PODER PÚBLICO (resumo)
I – preservar e restaurar processos ecológicos essenciais e prover o manejo ecológico;
II – preservar a diversidade e a integridade do patrimônio genético;
III – definir espaços territoriais especialmente protegidos — alteração e supressão SOMENTE por LEI;
IV – exigir, na forma da lei, estudo prévio de impacto ambiental (EIA), a que se dará PUBLICIDADE, para obra ou atividade potencialmente causadora de SIGNIFICATIVA degradação;
V – controlar produção, comercialização e emprego de técnicas, métodos e substâncias de risco;
VI – promover a educação ambiental em todos os níveis de ensino e a conscientização pública;
VII – proteger fauna e flora, vedadas práticas que coloquem em risco sua função ecológica, provoquem extinção ou submetam animais a crueldade.

DEMAIS PARÁGRAFOS
• §2º: quem explora recursos minerais deve recuperar o meio ambiente degradado.
• §3º: condutas lesivas sujeitam pessoas físicas ou JURÍDICAS a sanções PENAIS e ADMINISTRATIVAS, independentemente da obrigação de reparar (tríplice responsabilidade).
• §4º: patrimônio nacional — Floresta Amazônica brasileira, Mata Atlântica, Serra do Mar, Pantanal Mato-Grossense e Zona Costeira (Cerrado e Caatinga NÃO constam).
• §5º: são indisponíveis as terras devolutas ou arrecadadas pelos Estados necessárias à proteção dos ecossistemas naturais.
• §6º: usinas nucleares devem ter localização definida em lei federal.
• §7º (EC 96/2017): não se consideram cruéis práticas desportivas com animais que sejam manifestações culturais registradas como patrimônio, regulamentadas por lei.

COMPETÊNCIAS: proteger o meio ambiente e combater a poluição é competência COMUM (art. 23, VI e VII); legislar sobre florestas, fauna, proteção ambiental e controle da poluição é CONCORRENTE (art. 24, VI).
""", [r("cf", "art. 225; arts. 23 e 24")], [
    Q("Segundo o art. 225 da CF/88, o dever de defender e preservar o meio ambiente para as presentes e futuras gerações cabe:",
      ["exclusivamente à União.", "ao Poder Público e à coletividade.", "apenas aos órgãos do SISNAMA.", "somente aos Estados e Municípios.", "apenas aos proprietários rurais."], 1,
      "Caput do art. 225.",
      ["Não é exclusivo da União.", "O dever é amplo, não só do SISNAMA.", "Todos os entes e a coletividade.", "O dever é de todos."], r("cf", "art. 225"), 1),
    Q("Conforme a CF/88, a alteração e a supressão de espaços territoriais especialmente protegidos são permitidas somente por meio de:",
      ["decreto do Executivo.", "resolução do CONAMA.", "lei.", "portaria do órgão ambiental.", "licença ambiental."], 2,
      "Art. 225, §1º, III.",
      ["Decreto pode criar, mas não alterar/suprimir.", "Resolução não basta.", "Portaria não basta.", "Licença não altera espaço protegido."], r("cf", "art. 225, §1º, III"), 2),
    Q("O estudo prévio de impacto ambiental, segundo a CF/88, é exigido para obra ou atividade:",
      ["de qualquer porte.", "potencialmente causadora de significativa degradação do meio ambiente, e a ele se dará publicidade.", "apenas pública.", "somente em áreas urbanas.", "apenas na Amazônia."], 1,
      "Art. 225, §1º, IV.",
      ["Exige-se para significativa degradação.", "Aplica-se a públicas e privadas.", "Não há essa restrição.", "Não há essa restrição."], r("cf", "art. 225, §1º, IV"), 1),
    Q("NÃO está listado no §4º do art. 225 como patrimônio nacional:",
      ["a Mata Atlântica.", "a Serra do Mar.", "a Zona Costeira.", "o Pantanal Mato-Grossense.", "a Caatinga."], 4,
      "O §4º não menciona Caatinga nem Cerrado.",
      ["Consta do §4º.", "Consta do §4º.", "Consta do §4º.", "Consta do §4º."], r("cf", "art. 225, §4º"), 1),
    Q("Uma empresa que causa dano ambiental pode, pela mesma conduta, sofrer:",
      ["apenas sanção administrativa, por ser pessoa jurídica.", "sanções penais e administrativas, independentemente da obrigação de reparar o dano.", "somente obrigação de reparar.", "apenas sanção penal, se houver dolo.", "nenhuma sanção, se tiver licença."], 1,
      "Art. 225, §3º: tríplice responsabilidade, inclusive da pessoa jurídica.",
      ["Pessoa jurídica responde penalmente.", "A reparação não exclui as sanções.", "Há sanção administrativa também.", "Licença não afasta responsabilidade por dano."], r("cf", "art. 225, §3º"), 1),
])

T("lea-02", "LC 140/2011 — cooperação e competências ambientais", """
• Regulamenta o art. 23, III, VI e VII da CF: cooperação entre União, Estados, DF e Municípios nas ações administrativas de proteção ambiental.
• Objetivos (art. 3º): gestão descentralizada, democrática e eficiente; equilíbrio entre desenvolvimento e proteção; harmonizar políticas evitando sobreposição; uniformidade da política com respeito às peculiaridades.
• Instrumentos de cooperação (art. 4º): consórcios públicos; convênios e acordos de cooperação técnica (podem ter prazo indeterminado); Comissão Tripartite Nacional, Comissões Tripartites Estaduais e Bipartite do DF; fundos; delegação de atribuições; delegação de execução de ações (exige que o ente destinatário tenha órgão ambiental capacitado e conselho de meio ambiente — art. 5º).

QUEM LICENCIA (arts. 7º a 9º)
• União: empreendimentos no Brasil e em país limítrofe; no mar territorial, plataforma continental ou zona econômica exclusiva; em terras indígenas; em unidades de conservação da União (exceto APA); em 2 ou mais Estados; militares (com exceções); material radioativo/energia nuclear; tipologia definida por ato do Executivo.
• Estados: competência RESIDUAL (o que não for da União nem dos Municípios) e empreendimentos em UCs estaduais (exceto APA).
• Municípios: atividades de IMPACTO LOCAL, conforme tipologia definida pelos Conselhos Estaduais de Meio Ambiente; e em UCs municipais (exceto APA).
• APA: não se aplica o critério do ente instituidor (art. 12).

REGRAS DE OURO
• Licenciamento por UM ÚNICO ente (art. 13); os demais podem manifestar-se de forma não vinculante.
• Decurso de prazo sem decisão NÃO gera licença tácita; instaura a competência supletiva (art. 14, §3º).
• Atuação supletiva (art. 15): substitui o ente que não tem órgão capacitado ou conselho (Estado → União; Município → Estado).
• Atuação subsidiária (art. 16): apoio técnico/científico/financeiro, mediante SOLICITAÇÃO do ente originário.
• Fiscalização (art. 17): lavrar auto de infração compete ao órgão licenciador; os demais podem fiscalizar e, havendo iminência de dano, agir para evitá-lo; prevalece o auto do órgão licenciador.
""", [r("lc140", "arts. 3º a 17")], [
    Q("Segundo a LC 140/2011, os empreendimentos serão licenciados:",
      ["por todos os entes interessados, em conjunto.", "por um único ente federativo.", "sempre pela União.", "pelo Município, em qualquer caso.", "pelo CONAMA."], 1,
      "Art. 13.",
      ["Os demais só se manifestam, sem vincular.", "A União tem rol específico (art. 7º).", "Município licencia impacto local.", "CONAMA não licencia."], r("lc140", "art. 13"), 1),
    Q("A competência dos Estados para o licenciamento ambiental, na LC 140/2011, é, em regra:",
      ["exclusiva para atividades em terras indígenas.", "residual, abrangendo o que não couber à União nem aos Municípios.", "limitada ao mar territorial.", "restrita a atividades militares.", "inexistente."], 1,
      "Art. 8º, XIV.",
      ["Terras indígenas são da União.", "Mar territorial é da União.", "Militares, em regra, da União.", "Os Estados licenciam residualmente."], r("lc140", "art. 8º"), 2),
    Q("Se o órgão licenciador não decidir no prazo, a LC 140/2011 prevê que:",
      ["a licença é considerada emitida tacitamente.", "o decurso do prazo não implica emissão tácita, mas instaura a competência supletiva.", "o empreendedor pode iniciar a obra.", "o processo é arquivado.", "o Município assume automaticamente."], 1,
      "Art. 14, §3º.",
      ["Não há licença tácita.", "Não há autorização para iniciar.", "Não há arquivamento automático.", "A supletividade segue o art. 15."], r("lc140", "art. 14, §3º"), 2),
    Q("A ação do ente da Federação que visa auxiliar outro no desempenho de suas atribuições, mediante solicitação deste, é a atuação:",
      ["supletiva.", "subsidiária.", "residual.", "concorrente.", "exclusiva."], 1,
      "Art. 2º, III, e art. 16: atuação subsidiária.",
      ["Supletiva é substituição.", "Residual é critério de competência dos Estados.", "Concorrente é competência legislativa.", "Não se aplica."], r("lc140", "arts. 2º e 16"), 2),
    Q("Quanto à fiscalização, a LC 140/2011 estabelece que, havendo autos de infração de mais de um ente sobre o mesmo empreendimento:",
      ["prevalece o do ente que primeiro autuou.", "prevalece o lavrado pelo órgão que detenha a atribuição de licenciamento ou autorização.", "prevalece o federal.", "somam-se as multas.", "o conflito é decidido pelo Judiciário em todos os casos."], 1,
      "Art. 17, §3º.",
      ["Critério cronológico não é o da lei.", "Não há prevalência automática da União.", "Não há soma.", "A lei já traz o critério."], r("lc140", "art. 17"), 1),
])

T("lea-03", "Lei 6.938/1981 — Política Nacional do Meio Ambiente e SISNAMA", """
• Objetivo geral (art. 2º): preservação, melhoria e recuperação da qualidade ambiental propícia à vida, para assegurar desenvolvimento socioeconômico, segurança nacional e dignidade da vida humana.
• Conceitos (art. 3º): meio ambiente; degradação da qualidade ambiental (alteração adversa); poluição (degradação resultante de atividades que prejudiquem saúde, criem condições adversas, afetem biota, estética ou lancem matéria/energia em desacordo com padrões); poluidor (pessoa física ou jurídica, de direito público ou privado, responsável direta ou indiretamente); recursos ambientais.
• Objetivos (art. 4º) incluem impor ao poluidor a obrigação de recuperar e/ou indenizar e ao usuário a contribuição pelo uso com fins econômicos (poluidor-pagador e usuário-pagador).

SISNAMA (art. 6º)
• Órgão superior: Conselho de Governo. • Consultivo e deliberativo: CONAMA. • Central: órgão federal de meio ambiente (Ministério). • Executores: IBAMA e ICMBio. • SECCIONAIS: órgãos/entidades ESTADUAIS (ex.: IMA/SC). • Locais: órgãos/entidades municipais.

INSTRUMENTOS (art. 9º) — exemplos
padrões de qualidade; zoneamento ambiental; avaliação de impactos ambientais; licenciamento e revisão de atividades poluidoras; incentivos à tecnologia limpa; espaços territoriais protegidos; sistema nacional de informações (SINIMA); Cadastro Técnico Federal de atividades e instrumentos de defesa ambiental; penalidades; Relatório de Qualidade do Meio Ambiente; garantia de prestação de informações; Cadastro Técnico Federal de atividades potencialmente poluidoras; instrumentos econômicos (concessão florestal, servidão ambiental, seguro ambiental).

RESPONSABILIDADE (art. 14, §1º): o poluidor é obrigado, INDEPENDENTEMENTE DE CULPA, a indenizar ou reparar os danos — responsabilidade civil OBJETIVA; MP tem legitimidade para ação de responsabilidade civil e criminal.
""", [r("6938", "arts. 2º a 14")], [
    Q("No SISNAMA, os órgãos ou entidades estaduais responsáveis pela execução de programas e pelo controle e fiscalização de atividades capazes de degradar o meio ambiente são os órgãos:",
      ["superiores.", "centrais.", "executores.", "seccionais.", "locais."], 3,
      "Art. 6º, V. O IMA é órgão seccional.",
      ["Superior é o Conselho de Governo.", "Central é o órgão federal coordenador.", "Executores: IBAMA e ICMBio.", "Locais são municipais."], r("6938", "art. 6º"), 1),
    Q("Segundo a Lei 6.938/1981, a responsabilidade civil do poluidor pelos danos ambientais é:",
      ["subjetiva, dependendo de culpa.", "objetiva, independentemente de culpa.", "inexistente, se houver licença.", "apenas administrativa.", "solidária somente com o Estado."], 1,
      "Art. 14, §1º.",
      ["Independe de culpa.", "Licença não exclui o dever de reparar.", "É civil (reparação).", "Não é essa a regra."], r("6938", "art. 14, §1º"), 1),
    Q("O órgão consultivo e deliberativo do SISNAMA é o:",
      ["IBAMA.", "ICMBio.", "CONAMA.", "Conselho de Governo.", "Ministério Público."], 2,
      "Art. 6º, II.",
      ["Executor.", "Executor.", "Órgão superior.", "Não integra o SISNAMA."], r("6938", "art. 6º"), 1),
    Q("Para a Lei 6.938/1981, poluidor é:",
      ["apenas a pessoa jurídica de direito privado.", "a pessoa física ou jurídica, de direito público ou privado, responsável direta ou indiretamente por atividade causadora de degradação ambiental.", "somente quem age com dolo.", "apenas o proprietário do imóvel.", "somente a indústria licenciada."], 1,
      "Art. 3º, IV.",
      ["Inclui pessoas físicas e de direito público.", "Não exige dolo.", "Conceito mais amplo.", "Conceito mais amplo."], r("6938", "art. 3º"), 2),
    Q("NÃO é instrumento da Política Nacional do Meio Ambiente previsto no art. 9º da Lei 6.938/1981:",
      ["zoneamento ambiental.", "avaliação de impactos ambientais.", "licenciamento de atividades efetiva ou potencialmente poluidoras.", "seguro ambiental.", "outorga onerosa do direito de construir."], 4,
      "Outorga onerosa é instrumento urbanístico (Estatuto da Cidade).",
      ["Inciso II.", "Inciso III.", "Inciso IV.", "Instrumento econômico do inciso XIII."], r("6938", "art. 9º"), 2),
])

T("lea-04", "Lei estadual 14.675/2009 — Código Estadual do Meio Ambiente (Títulos I e II)", """
TÍTULO I — DISPOSIÇÕES GERAIS
• Estabelece normas para proteção e melhoria da qualidade ambiental em SC, ressalvadas as competências da União e dos Municípios (art. 1º). As Políticas Estaduais de Recursos Hídricos e de Saneamento ficam fora do Código.
• Aos processos aplicam-se os princípios da Lei 9.784/1999 (processo administrativo).
• Compete ao Poder Público Estadual e Municipal e à coletividade promover e exigir medidas de qualidade ambiental e corrigir os efeitos da atividade degradadora (art. 2º); qualquer pessoa identificada pode comunicar atividades poluidoras.

TÍTULO II — POLÍTICA ESTADUAL DO MEIO AMBIENTE
• Princípios (art. 4º), entre outros: meio ambiente como patrimônio público; compatibilização do desenvolvimento com a proteção; racionalização do uso do solo, água e ar; controle e zoneamento de atividades poluidoras; recuperação de áreas degradadas; educação ambiental; participação social; acesso à informação; POLUIDOR-PAGADOR e USUÁRIO-PAGADOR; CONSERVADOR-RECEBEDOR; respeito ao sigilo industrial.
• Objetivos (art. 5º): proteger e melhorar a qualidade ambiental para as presentes e futuras gerações; recuperar áreas degradadas; uso sustentável; cooperação entre Municípios e Estado; padrões de qualidade.
• Instrumentos (art. 7º): licenciamento ambiental; avaliação de impactos; fiscalização e sanções; espaços territoriais protegidos; padrões de qualidade; educação ambiental; sistemas de informação; monitoramento; instrumentos econômicos; zoneamento ecológico-econômico (ZEE) e gerenciamento costeiro (GERCO); auditorias ambientais.

SISEMA — SISTEMA ESTADUAL DO MEIO AMBIENTE (art. 10)
• Consultivo e deliberativo: CONSEMA (instância superior do SISEMA).
• Central: Secretaria de Estado responsável pelo meio ambiente.
• Executores: o IMA e a Polícia Militar Ambiental (PMA).
• Julgador intermediário: Juntas Administrativas Regionais de Infrações Ambientais (JARIAs).
• Locais: órgãos municipais (inclusive consórcios).
• CONSEMA (art. 12): estabelece critérios e padrões de qualidade, expede resoluções, julga recursos e define a tipologia do licenciamento de impacto local.
• Ao IMA (art. 14): licenciar ou autorizar atividades potencialmente degradadoras (na forma da LC 140), fiscalizar condicionantes, implantar o SEUC, lavrar autos de infração, conduzir processos e inscrever em dívida ativa.
• JARIAs (arts. 16 a 21): instância recursal intermediária; uma por unidade descentralizada do IMA; quem lavrou o auto não julga o recurso; mandato de 2 anos.
• Fundos: FEPEMA (Fundo Especial de Proteção ao Meio Ambiente) e FCAD (Fundo de Compensação Ambiental e Desenvolvimento), que financia, entre outros, as unidades de conservação.
""", [r("sc14675", "arts. 1º a 27 (Títulos I e II)")], [
    Q("No Sistema Estadual do Meio Ambiente de SC (SISEMA), são órgãos executores:",
      ["o CONSEMA e a Secretaria de Estado.", "o IMA e a Polícia Militar Ambiental.", "as JARIAs e os Municípios.", "o IBAMA e o ICMBio.", "o FEPEMA e o FCAD."], 1,
      "Lei 14.675/2009, art. 10, III (redação atual).",
      ["Consultivo/deliberativo e central.", "Julgador intermediário e locais.", "Órgãos federais executores do SISNAMA.", "São fundos."], r("sc14675", "art. 10"), 1),
    Q("A instância recursal intermediária para processos de infrações ambientais em SC é:",
      ["o CONSEMA.", "a JARIA (Junta Administrativa Regional de Infrações Ambientais).", "o Tribunal de Contas.", "a Polícia Militar Ambiental.", "a Procuradoria do IMA."], 1,
      "Arts. 10, IV, e 16.",
      ["CONSEMA é instância superior.", "TC não julga autos ambientais.", "PMA é executora.", "Não é instância julgadora."], r("sc14675", "art. 16"), 1),
    Q("É princípio expresso da Política Estadual do Meio Ambiente de SC:",
      ["o conservador-recebedor.", "a anualidade.", "a exclusividade orçamentária.", "a hierarquia entre Municípios.", "o sigilo absoluto das informações ambientais."], 0,
      "Art. 4º, XVIII.",
      ["Princípio orçamentário.", "Princípio orçamentário.", "Não existe.", "O princípio é de acesso à informação, ressalvado o sigilo industrial."], r("sc14675", "art. 4º"), 2),
    Q("Segundo o Código Estadual do Meio Ambiente, o servidor que lavrou o auto de infração:",
      ["preside o julgamento do recurso na JARIA.", "não participa do julgamento do respectivo recurso na JARIA.", "vota com peso dobrado.", "decide sozinho o recurso.", "é obrigatoriamente o relator."], 1,
      "Art. 20: impedimento para garantir imparcialidade.",
      ["Contraria a lei.", "Não há previsão.", "O julgamento é colegiado.", "Contraria a lei."], r("sc14675", "art. 20"), 2),
    Q("São instrumentos da Política Estadual do Meio Ambiente, EXCETO:",
      ["licenciamento ambiental.", "zoneamento ecológico-econômico e gerenciamento costeiro.", "auditorias ambientais.", "instrumentos econômicos.", "tombamento de bens imateriais."], 4,
      "Tombamento é instrumento de proteção do patrimônio cultural; não consta do art. 7º.",
      ["Inciso I.", "Inciso X.", "Inciso XI.", "Inciso IX."], r("sc14675", "art. 7º"), 2),
])

T("lea-05", "Lei estadual 17.354/2017 — criação do IMA", """
• Natureza: o IMA é AUTARQUIA estadual (art. 1º; também listado como autarquia na LC 741/2019, art. 50). Na redação original, vinculado à Secretaria de Estado do Desenvolvimento Econômico Sustentável (SDS).
• Extinção da FATMA (art. 6º): a Fundação do Meio Ambiente foi extinta; sua estrutura, pessoal, patrimônio, receitas, acervo, direitos e obrigações foram absorvidos pelo IMA. O cargo de Advogado Fundacional passou a Advogado Autárquico.

COMPETÊNCIAS (art. 2º) — principais
• Implantar e coordenar o sistema de controle ambiental (licenciamento, autuações, uso de APPs).
• Elaborar manuais e instruções normativas de licenciamento e autorização.
• LICENCIAR, AUTORIZAR e AUDITAR atividades públicas ou privadas potencialmente degradadoras.
• Fiscalizar o cumprimento das condicionantes das licenças.
• Ações, projetos e pesquisas de proteção de ecossistemas e uso sustentável de abrangência inter-regional ou estadual.
• Programas preventivos sobre transporte de produtos perigosos.
• Propor convênios com a União e Municípios para eficiência do licenciamento.
• Implantar o Sistema Estadual de Unidades de Conservação (SEUC).
• Executar a fiscalização ambiental de forma articulada.

ESTRUTURA BÁSICA (art. 3º, redação da LC 885/2025): Gabinete do Presidente; Gabinete do Vice-Presidente; Procuradoria Jurídica; Diretorias de Administração; de Engenharia e Qualidade Ambiental; de Regularização Ambiental; e de Biodiversidades e Florestas. Detalhamento em regimento interno aprovado por decreto.

RECEITAS (art. 5º): dívida ativa; dotações orçamentárias e créditos; convênios; autuações, emolumentos e taxas — especialmente a TFASC (Taxa de Fiscalização Ambiental de SC, Lei 14.601/2008); doações e legados. Valores não pagos vão para a dívida ativa própria da autarquia.
• A LC 741/2019 (art. 60) define o objetivo do IMA: promover políticas públicas e executar ações de gestão e fiscalização ambiental no Estado.
""", [r("sc17354", "arts. 1º a 6º"), r("sc741", "arts. 50 e 60")], [
    Q("Quanto à natureza jurídica, o Instituto do Meio Ambiente de Santa Catarina (IMA) é:",
      ["fundação pública de direito privado.", "autarquia.", "órgão da Secretaria, sem personalidade jurídica.", "empresa pública.", "organização social."], 1,
      "Lei 17.354/2017, art. 1º.",
      ["A FATMA era fundação e foi extinta.", "Tem personalidade jurídica própria.", "Não é estatal empresarial.", "Não é terceiro setor."], r("sc17354", "art. 1º"), 1),
    Q("Com a criação do IMA, a Fundação do Meio Ambiente (FATMA):",
      ["passou a ser órgão consultivo do IMA.", "foi extinta, e seu pessoal, patrimônio e obrigações foram absorvidos pelo IMA.", "foi privatizada.", "continuou responsável pelo licenciamento.", "transformou-se em empresa pública."], 1,
      "Art. 6º e §1º.",
      ["Foi extinta.", "Não houve privatização.", "O licenciamento passou ao IMA.", "Não houve transformação em estatal."], r("sc17354", "art. 6º"), 1),
    Q("Compete ao IMA, segundo a Lei 17.354/2017:",
      ["julgar crimes ambientais.", "licenciar, autorizar e auditar atividades potencialmente causadoras de degradação ambiental.", "editar leis ambientais estaduais.", "licenciar todas as atividades de impacto local, em substituição aos Municípios.", "aplicar penas de prisão."], 1,
      "Art. 2º, III.",
      ["Crimes são julgados pelo Judiciário.", "Leis são do Legislativo.", "Impacto local é, em regra, municipal (LC 140).", "Não aplica sanção penal."], r("sc17354", "art. 2º"), 1),
    Q("Constitui receita do IMA prevista expressamente na Lei 17.354/2017:",
      ["a Taxa de Fiscalização Ambiental do Estado de Santa Catarina (TFASC).", "o ICMS integral do Estado.", "o imposto de renda dos servidores.", "a contribuição previdenciária do IPREV.", "os royalties do petróleo da União."], 0,
      "Art. 5º, IV.",
      ["Não é receita própria do IMA.", "Não há previsão.", "É receita previdenciária do IPREV.", "Não há previsão."], r("sc17354", "art. 5º"), 2),
    Q("O detalhamento das atribuições e da estrutura organizacional do IMA será estabelecido em:",
      ["lei complementar federal.", "regimento interno aprovado por decreto do Chefe do Poder Executivo.", "resolução do CONAMA.", "portaria do Presidente do IMA, sem aprovação.", "emenda à Constituição Estadual."], 1,
      "Art. 3º, parágrafo único.",
      ["Não é matéria federal.", "Não é o CONAMA.", "Exige aprovação por decreto.", "Desnecessário."], r("sc17354", "art. 3º"), 2),
])
