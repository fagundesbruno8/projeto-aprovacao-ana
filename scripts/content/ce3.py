from common import T, Q, r

T("ce-25", "Lei 14.133/2021: aplicação, princípios, definições e agentes", """
APLICAÇÃO (art. 1º): administração direta, autárquica e fundacional da União, Estados, DF e Municípios (inclusive o IMA). Empresas estatais seguem a Lei 13.303/2016 (aplicando-se a elas os crimes da Lei 14.133).

PRINCÍPIOS (art. 5º): legalidade, impessoalidade, moralidade, publicidade, eficiência, interesse público, probidade administrativa, igualdade, PLANEJAMENTO, transparência, eficácia, SEGREGAÇÃO DE FUNÇÕES, motivação, vinculação ao edital, julgamento objetivo, segurança jurídica, razoabilidade, competitividade, proporcionalidade, celeridade, economicidade, desenvolvimento nacional sustentável + disposições da LINDB.

DEFINIÇÕES (art. 6º) — principais
• Bens e serviços COMUNS: padrões de desempenho e qualidade objetivamente definidos pelo edital, com especificações usuais de mercado (→ pregão).
• Estudo Técnico Preliminar (ETP): primeira etapa do planejamento; caracteriza o interesse público e a melhor solução.
• Termo de referência (bens e serviços) e projeto básico (obras e serviços de engenharia).
• Sobrepreço (preço orçado/contratado acima do de mercado) x superfaturamento (dano efetivo na execução: medição a maior, qualidade inferior etc.).
• Obras, serviços e fornecimentos de grande vulto: acima de valor definido na lei e atualizado anualmente.

AGENTES (arts. 7º e 8º)
• A autoridade designa agentes preferencialmente servidores efetivos ou empregados públicos dos quadros permanentes, com atribuições relacionadas a licitações, formação compatível ou qualificação certificada, e sem parentesco ou vínculo com licitantes/contratados.
• AGENTE DE CONTRATAÇÃO: servidor efetivo ou empregado público designado para tomar decisões, acompanhar o trâmite e conduzir a licitação. No pregão, chama-se PREGOEIRO.
• COMISSÃO DE CONTRATAÇÃO: no mínimo 3 membros, para bens ou serviços especiais (pode substituir o agente).
• Segregação de funções: vedado designar o mesmo agente para funções suscetíveis a riscos (ex.: quem elabora não fiscaliza) — art. 7º, §1º.
• Gestão por competências e assessoramento jurídico e de controle interno aos agentes.
""", [r("14133", "arts. 1º a 8º")], [
    Q("Na Lei 14.133/2021, o agente de contratação deve ser, como regra:",
      ["qualquer pessoa indicada pela autoridade, inclusive terceirizado.", "servidor efetivo ou empregado público dos quadros permanentes da Administração.", "obrigatoriamente um advogado.", "membro do Tribunal de Contas.", "empresa contratada para conduzir licitações."], 1,
      "Art. 8º.",
      ["Não é permitido como regra.", "Não se exige formação jurídica.", "TC não conduz licitação.", "Não é permitido."], r("14133", "art. 8º"), 1),
    Q("Bens e serviços cujos padrões de desempenho e qualidade podem ser objetivamente definidos pelo edital, por meio de especificações usuais de mercado, são chamados:",
      ["especiais.", "comuns.", "de grande vulto.", "de engenharia.", "estratégicos."], 1,
      "Art. 6º, XIII.",
      ["São os que não podem ser assim definidos.", "Refere-se ao valor.", "Categoria específica.", "Não é definição legal."], r("14133", "art. 6º"), 1),
    Q("NÃO é princípio expresso no art. 5º da Lei 14.133/2021:",
      ["planejamento.", "segregação de funções.", "vinculação ao edital.", "desenvolvimento nacional sustentável.", "sigilo das propostas após a homologação."], 4,
      "Não consta; a regra é a publicidade.",
      ["Expresso.", "Expresso.", "Expresso.", "Expresso."], r("14133", "art. 5º"), 2),
    Q("A comissão de contratação prevista na Lei 14.133/2021, quando utilizada, é composta de, no mínimo:",
      ["2 membros.", "3 membros.", "5 membros.", "7 membros.", "1 membro."], 1,
      "Art. 8º, §2º.",
      ["Número incorreto.", "Número incorreto.", "Número incorreto.", "Isso é o agente de contratação."], r("14133", "art. 8º, §2º"), 1),
])

T("ce-26", "Licitações: fases, modalidades, contratação direta e instrumentos auxiliares", """
FASES (art. 17), em sequência: preparatória → divulgação do edital → propostas e lances → JULGAMENTO → HABILITAÇÃO → recursal → homologação.
• A habilitação pode vir antes do julgamento, com ato motivado e previsão no edital (§1º).
• Forma ELETRÔNICA preferencial; a presencial deve ser motivada e gravada (§2º).

MODALIDADES (art. 28) — vedado criar outras ou combinar
• PREGÃO: bens e serviços COMUNS (inclusive serviços comuns de engenharia); critério menor preço ou maior desconto.
• CONCORRÊNCIA: bens e serviços especiais, obras e serviços de engenharia; critérios: menor preço, melhor técnica ou conteúdo artístico, técnica e preço, maior retorno econômico, maior desconto.
• CONCURSO: trabalho técnico, científico ou artístico, com prêmio ou remuneração.
• LEILÃO: alienação de imóveis ou de móveis inservíveis/legalmente apreendidos; maior lance.
• DIÁLOGO COMPETITIVO: obras, serviços e compras com inovação tecnológica, quando a Administração não consegue definir a solução sozinha; diálogo com licitantes pré-selecionados.

CONTRATAÇÃO DIRETA
• INEXIGIBILIDADE (art. 74) — competição INVIÁVEL: fornecedor exclusivo; artista consagrado; serviços técnicos especializados de natureza predominantemente intelectual com profissional/empresa de notória especialização (vedado para publicidade); credenciamento; aquisição/locação de imóvel cujas características tornem necessária a escolha.
• DISPENSA (art. 75) — competição viável, mas a lei dispensa: pequeno valor (incisos I e II, com valores atualizados anualmente por decreto; na redação original R$ 100 mil para obras/serviços de engenharia e R$ 50 mil para outros); licitação deserta ou fracassada há menos de 1 ano; emergência ou calamidade (contrato de até 1 ANO, vedadas prorrogação e recontratação da mesma empresa); entre outras.
• Processo de contratação direta deve ser instruído com DFD, estimativa de despesa, parecer jurídico/técnico, demonstração de recursos, razão da escolha e justificativa de preço (art. 72).

INSTRUMENTOS AUXILIARES (art. 78): credenciamento, pré-qualificação, procedimento de manifestação de interesse (PMI), sistema de registro de preços (ata válida por 1 ano, prorrogável por igual período — art. 84) e registro cadastral.
""", [r("14133", "arts. 17, 28 a 33, 72 a 86")], [
    Q("A modalidade de licitação obrigatória para aquisição de bens e serviços comuns é o:",
      ["concurso.", "leilão.", "pregão.", "diálogo competitivo.", "convite."], 2,
      "Art. 6º, XLI, e art. 29.",
      ["Concurso: trabalho técnico/artístico.", "Leilão: alienação.", "Para inovação/solução indefinida.", "Não existe na lei nova."], r("14133", "arts. 6º e 29"), 1),
    Q("A contratação de profissional de notória especialização para serviço técnico de natureza predominantemente intelectual, como regra, enquadra-se em:",
      ["dispensa por valor.", "inexigibilidade de licitação.", "licitação na modalidade concurso, obrigatoriamente.", "licitação dispensada.", "pregão."], 1,
      "Art. 74, III (vedada para serviços de publicidade e divulgação).",
      ["Não depende de valor.", "Não é obrigatório o concurso.", "Licitação dispensada é para alienações (art. 76).", "Não é bem comum."], r("14133", "art. 74"), 2),
    Q("Na contratação direta por emergência ou calamidade pública (art. 75, VIII), o contrato:",
      ["pode durar até 5 anos.", "tem prazo máximo de 1 ano, vedadas a prorrogação e a recontratação da mesma empresa com base no mesmo dispositivo.", "pode ser prorrogado indefinidamente.", "dispensa justificativa de preço.", "só pode ser firmado com órgãos públicos."], 1,
      "Art. 75, VIII.",
      ["Prazo incorreto.", "Vedada a prorrogação.", "Justificativa é obrigatória (art. 72).", "Não há essa restrição."], r("14133", "art. 75, VIII"), 2),
    Q("Na Lei 14.133/2021, em regra, a fase de habilitação ocorre:",
      ["antes da divulgação do edital.", "depois do julgamento das propostas, podendo ser antecipada por ato motivado com previsão no edital.", "depois da homologação.", "somente na contratação direta.", "na fase preparatória."], 1,
      "Art. 17 e §1º.",
      ["Não.", "Homologação é a última.", "Ocorre na licitação.", "Preparatória é o planejamento."], r("14133", "art. 17"), 1),
    Q("A ata de registro de preços tem prazo de vigência de:",
      ["6 meses, improrrogável.", "1 ano, prorrogável por igual período, desde que comprovado que o preço é vantajoso.", "5 anos.", "indeterminado.", "2 anos, improrrogável."], 1,
      "Art. 84.",
      ["Prazo incorreto.", "Prazo incorreto.", "Há prazo.", "Prazo incorreto."], r("14133", "art. 84"), 2),
])

T("ce-27", "Contratos administrativos (Lei 14.133/2021)", """
FORMALIZAÇÃO
• Contrato escrito; contrato VERBAL é nulo, salvo pequenas compras ou serviços de pronto pagamento de pequeno valor (art. 95, §2º; valor atualizado anualmente).
• A divulgação no PNCP é condição indispensável para a EFICÁCIA do contrato (art. 94).
• Matriz de riscos: aloca riscos entre as partes (art. 103).

PRERROGATIVAS (cláusulas exorbitantes — art. 104): modificar unilateralmente para melhor adequação ao interesse público; extinguir unilateralmente; fiscalizar; aplicar sanções; ocupar provisoriamente bens e pessoal em serviços essenciais.
• Cláusulas econômico-financeiras e monetárias não podem ser alteradas sem concordância do contratado; equilíbrio deve ser restabelecido.

GARANTIAS (arts. 96 a 102): caução em dinheiro ou títulos da dívida pública, seguro-garantia, fiança bancária e título de capitalização. Até 5% do valor inicial, podendo ir a 10% conforme complexidade e riscos; obras e serviços de engenharia de grande vulto: seguro-garantia com cláusula de retomada de até 30%.

DURAÇÃO (arts. 105 a 114)
• Considera a disponibilidade de créditos no exercício.
• Serviços e fornecimentos CONTÍNUOS: até 5 anos, prorrogáveis até 10 anos no total.
• Contratos que geram receita / de eficiência: até 10 anos sem investimento; até 35 anos com investimento.

ALTERAÇÕES (arts. 124 a 136)
• Unilaterais quantitativas: acréscimos ou supressões até 25% do valor inicial; até 50% para ACRÉSCIMOS em reforma de edifício ou equipamento (art. 125).
• Supressões acima dos limites só por acordo.

EXTINÇÃO (arts. 137 a 139): por ato unilateral, consensual ou decisão arbitral/judicial. O contratado pode pedir a extinção, por exemplo, por atraso de pagamento superior a 2 MESES.

RECEBIMENTO E PAGAMENTO: provisório e definitivo (art. 140); ordem cronológica de pagamentos por fonte de recursos (art. 141).
NULIDADES (arts. 147 a 150): antes de declarar nulidade, avaliar impactos; pode-se optar pela continuidade com indenização.
SOLUÇÃO DE CONTROVÉRSIAS (art. 151): conciliação, mediação, comitê de resolução de disputas (dispute board) e arbitragem (de direito, observada a publicidade).
""", [r("14133", "arts. 89 a 154")], [
    Q("Os contratos de serviços e fornecimentos contínuos podem ser celebrados por prazo de até:",
      ["1 ano, improrrogável.", "5 anos, prorrogáveis sucessivamente até o limite de 10 anos.", "2 anos.", "35 anos em qualquer caso.", "prazo indeterminado."], 1,
      "Arts. 106 e 107.",
      ["Prazo incorreto.", "Prazo incorreto.", "35 anos só para contratos de receita/eficiência com investimento.", "Vedado como regra."], r("14133", "arts. 106 e 107"), 1),
    Q("Nas alterações unilaterais, o contratado é obrigado a aceitar acréscimos ou supressões de até:",
      ["10% do valor inicial atualizado.", "25% do valor inicial atualizado, e até 50% para acréscimos em reforma de edifício ou equipamento.", "50% em qualquer caso.", "100% do valor.", "não há limite."], 1,
      "Art. 125.",
      ["Limite incorreto.", "50% só para acréscimos em reforma.", "Limite incorreto.", "Há limite legal."], r("14133", "art. 125"), 1),
    Q("A divulgação do contrato no Portal Nacional de Contratações Públicas (PNCP) é:",
      ["facultativa.", "condição indispensável para a eficácia do contrato e de seus aditamentos.", "exigida apenas para obras.", "substituída pela publicação em jornal.", "exigida somente da União."], 1,
      "Art. 94.",
      ["É obrigatória.", "Vale para todos os contratos.", "Não substitui.", "Vale para todos os entes."], r("14133", "art. 94"), 1),
    Q("Segundo a Lei 14.133/2021, o atraso no pagamento pela Administração dá ao contratado direito à extinção do contrato quando superior a:",
      ["15 dias.", "30 dias.", "2 meses.", "6 meses.", "1 ano."], 2,
      "Art. 137, §2º, IV.",
      ["Prazo incorreto.", "Prazo incorreto.", "Prazo incorreto.", "Prazo incorreto."], r("14133", "art. 137"), 2),
    Q("NÃO é modalidade de garantia prevista na Lei 14.133/2021:",
      ["caução em dinheiro ou títulos da dívida pública.", "seguro-garantia.", "fiança bancária.", "título de capitalização.", "nota promissória emitida pelo contratado."], 4,
      "Art. 96, §1º.",
      ["Prevista.", "Prevista.", "Prevista.", "Prevista."], r("14133", "art. 96"), 2),
])

T("ce-28", "Infrações, sanções, impugnações, recursos, controle e PNCP", """
INFRAÇÕES (art. 155): dar causa à inexecução; deixar de entregar documentação; não manter a proposta; não assinar o contrato; apresentar declaração/documento falso; fraudar a licitação; comportamento inidôneo; atos lesivos da Lei Anticorrupção, entre outras.

SANÇÕES (art. 156)
• Advertência (inexecução parcial leve).
• Multa: de 0,5% a 30% do valor do contrato licitado ou celebrado.
• IMPEDIMENTO de licitar e contratar: até 3 ANOS, no âmbito do ente que aplicou.
• Declaração de INIDONEIDADE: de 3 a 6 ANOS, em TODOS os entes federativos.
• Defesa: 15 dias úteis. Impedimento e inidoneidade exigem processo conduzido por comissão de 2 ou mais servidores estáveis (art. 158). Prescrição: 5 anos da ciência (art. 158, §4º).
• Reabilitação (art. 163): reparação do dano, multa paga, prazo mínimo de 1 ano (impedimento) ou 3 anos (inidoneidade), cumprimento das condições e análise jurídica.
• Sanções registradas no CEIS e no CNEP.

IMPUGNAÇÕES E RECURSOS
• Qualquer pessoa pode impugnar o edital ou pedir esclarecimentos até 3 DIAS ÚTEIS antes da abertura das propostas; resposta em até 3 dias úteis (art. 164).
• Recurso: 3 DIAS ÚTEIS da intimação (julgamento, habilitação, anulação/revogação, extinção unilateral); pedido de reconsideração: 3 dias úteis (art. 165).

CONTROLE (art. 169) — LINHAS DE DEFESA
• 1ª: agentes de licitação, servidores e autoridades que atuam na governança.
• 2ª: unidades de assessoramento jurídico e de controle interno do próprio órgão.
• 3ª: órgão central de controle interno e Tribunal de Contas.

PNCP (art. 174): sítio eletrônico oficial para divulgação centralizada e obrigatória dos atos (planos de contratação, editais, atas, contratos), gerido por comitê.
""", [r("14133", "arts. 155 a 174")], [
    Q("A sanção de declaração de inidoneidade para licitar ou contratar, na Lei 14.133/2021:",
      ["tem prazo de até 3 anos e vale só no ente que aplicou.", "tem prazo mínimo de 3 e máximo de 6 anos e impede licitar e contratar com todos os entes federativos.", "é aplicada sem processo.", "é sempre perpétua.", "só pode ser aplicada pelo Judiciário."], 1,
      "Art. 156, §5º.",
      ["Essa é a sanção de impedimento.", "Exige processo.", "Tem prazo.", "É administrativa."], r("14133", "art. 156"), 2),
    Q("O prazo para interposição de recurso contra o julgamento das propostas, na Lei 14.133/2021, é de:",
      ["3 dias úteis.", "5 dias úteis.", "10 dias corridos.", "15 dias úteis.", "30 dias."], 0,
      "Art. 165, I.",
      ["Prazo incorreto (era o da lei antiga).", "Prazo da Lei 9.784.", "Prazo da defesa na aplicação de sanções.", "Prazo incorreto."], r("14133", "art. 165"), 1),
    Q("A impugnação ao edital de licitação pode ser apresentada:",
      ["só por licitantes cadastrados, até a homologação.", "por qualquer pessoa, até 3 dias úteis antes da data de abertura do certame.", "apenas pelo Ministério Público.", "somente após o julgamento.", "por qualquer pessoa, até o dia da assinatura do contrato."], 1,
      "Art. 164.",
      ["Qualquer pessoa pode impugnar.", "Não é exclusiva do MP.", "É antes da abertura.", "Prazo incorreto."], r("14133", "art. 164"), 1),
    Q("Na Lei 14.133/2021, as unidades de assessoramento jurídico e de controle interno do próprio órgão integram a:",
      ["primeira linha de defesa.", "segunda linha de defesa.", "terceira linha de defesa.", "linha de defesa externa do Judiciário.", "não há linhas de defesa na lei."], 1,
      "Art. 169, II.",
      ["1ª: agentes e autoridades.", "3ª: controle interno central e TC.", "Não existe.", "Estão previstas."], r("14133", "art. 169"), 2),
])

T("ce-29", "Crimes em licitações e contratos (Código Penal, arts. 337-E a 337-P)", """
A Lei 14.133/2021 levou os crimes de licitação para o CÓDIGO PENAL (Capítulo II-B do Título XI). Principais tipos:
• 337-E — CONTRATAÇÃO DIRETA ILEGAL: admitir, possibilitar ou dar causa à contratação direta fora das hipóteses legais (reclusão de 4 a 8 anos e multa).
• 337-F — FRUSTRAÇÃO DO CARÁTER COMPETITIVO de licitação (ajuste, combinação) — reclusão de 4 a 8 anos e multa.
• 337-G — Patrocínio de contratação indevida (patrocinar interesse privado perante a Administração, dando causa a licitação/contrato invalidado).
• 337-H — Modificação ou pagamento irregular em contrato.
• 337-I — Perturbação de processo licitatório.
• 337-J — Violação de sigilo em licitação (devassar o sigilo de proposta).
• 337-K — Afastamento de licitante (por violência, grave ameaça, fraude ou oferta de vantagem).
• 337-L — Fraude em licitação ou contrato (entregar mercadoria falsificada, alterar qualidade, tornar mais onerosa a proposta etc.) — reclusão de 4 a 8 anos e multa.
• 337-M — Contratação inidônea (admitir à licitação ou contratar empresa declarada inidônea).
• 337-N — Impedimento indevido (obstar inscrição em cadastro).
• 337-O — Omissão grave de dado ou de informação por projetista.
• 337-P — A pena de MULTA nesses crimes não pode ser inferior a 2% do valor do contrato licitado ou celebrado com contratação direta.
• Crimes de ação penal pública incondicionada.
""", [r("cp", "arts. 337-E a 337-P")], [
    Q("Com a Lei 14.133/2021, os crimes em licitações e contratos administrativos passaram a ser previstos:",
      ["na própria Lei 14.133, em capítulo específico.", "no Código Penal.", "na Lei de Improbidade.", "na Lei Anticorrupção.", "no Código de Processo Penal."], 1,
      "CP, arts. 337-E a 337-P.",
      ["Foram inseridos no CP.", "Improbidade não é crime.", "A Lei 12.846 não é penal.", "CPP é processual."], r("cp", "art. 337-E"), 1),
    Q("Admitir, possibilitar ou dar causa à contratação direta fora das hipóteses previstas em lei configura o crime de:",
      ["frustração do caráter competitivo.", "contratação direta ilegal.", "fraude em licitação.", "patrocínio de contratação indevida.", "violação de sigilo."], 1,
      "CP, art. 337-E.",
      ["Art. 337-F.", "Art. 337-L.", "Art. 337-G.", "Art. 337-J."], r("cp", "art. 337-E"), 1),
    Q("A pena de multa cominada aos crimes em licitações e contratos não poderá ser inferior a:",
      ["1% do valor do contrato.", "2% do valor do contrato licitado ou celebrado com contratação direta.", "10 salários mínimos.", "R$ 1 milhão.", "5% do faturamento da empresa."], 1,
      "CP, art. 337-P.",
      ["Percentual incorreto.", "Não é o critério.", "Não é o critério.", "Não é o critério."], r("cp", "art. 337-P"), 2),
    Q("Afastar ou tentar afastar licitante por meio de violência, grave ameaça, fraude ou oferecimento de vantagem configura:",
      ["perturbação de processo licitatório.", "afastamento de licitante.", "impedimento indevido.", "contratação inidônea.", "omissão grave de dado."], 1,
      "CP, art. 337-K.",
      ["Art. 337-I.", "Art. 337-N.", "Art. 337-M.", "Art. 337-O."], r("cp", "art. 337-K"), 2),
])

T("ce-30", "Conhecimentos da área: rotinas administrativas, documentos e gestão", """
Item genérico do edital ("conhecimentos pertinentes à área de atuação") — cobra o dia a dia de um analista administrativo.

GESTÃO DE DOCUMENTOS E ARQUIVO
• Teoria das três idades: arquivo CORRENTE (uso frequente, no setor), INTERMEDIÁRIO (uso eventual, aguardando destinação) e PERMANENTE (valor histórico/probatório, guarda definitiva).
• Tabela de temporalidade: define prazos de guarda e destinação (eliminação ou guarda permanente). Eliminação só após avaliação por comissão.
• Protocolo: recebimento, registro, distribuição, tramitação e expedição.

REDAÇÃO OFICIAL (Manual de Redação da Presidência da República)
• Atributos: clareza, precisão, objetividade, concisão, coesão, impessoalidade, formalidade e padronização, uso da norma-padrão.
• Padrão ofício (ofício, memorando e exposição de motivos foram unificados no "padrão ofício").
• Pronomes: Vossa Excelência para altas autoridades; "Senhor/Senhora" como vocativo para as demais; "digníssimo" e "ilustríssimo" foram abolidos.
• Fechos: "Respeitosamente" (para autoridade superior) e "Atenciosamente" (mesma hierarquia ou inferior).

GESTÃO E PLANEJAMENTO
• Ciclo PDCA (planejar, executar, verificar, agir). Análise SWOT (forças, fraquezas, oportunidades, ameaças).
• Indicadores: EFICIÊNCIA (uso de recursos), EFICÁCIA (atingir metas), EFETIVIDADE (impacto real na sociedade).
• Atendimento ao público: cortesia, clareza, prioridade legal (idosos, PcD, gestantes), ouvidoria como canal de manifestação.
""", [r("edital", "Anexo V, p. 61 — Conhecimentos pertinentes à área de atuação")], [
    Q("Documentos de uso eventual pela administração, que aguardam a destinação final (eliminação ou guarda permanente), pertencem ao arquivo:",
      ["corrente.", "intermediário.", "permanente.", "histórico.", "setorial ativo."], 1,
      "Teoria das três idades.",
      ["Corrente: uso frequente.", "Permanente: guarda definitiva.", "Sinônimo de permanente.", "Não é a classificação."], r("edital", "Anexo V, p. 61"), 1),
    Q("Segundo o Manual de Redação da Presidência da República, o fecho adequado para comunicação dirigida a autoridade de hierarquia superior é:",
      ["Atenciosamente.", "Respeitosamente.", "Cordialmente.", "Saudações.", "Abraços."], 1,
      "Fechos: Respeitosamente (superior) e Atenciosamente (mesma hierarquia ou inferior).",
      ["Para mesma hierarquia ou inferior.", "Não previsto.", "Não previsto.", "Inadequado."], r("edital", "Anexo V, p. 61"), 1),
    Q("O indicador que mede o impacto real de uma política pública na sociedade é a:",
      ["eficiência.", "eficácia.", "efetividade.", "economicidade.", "produtividade."], 2,
      "Efetividade = transformação/impacto.",
      ["Eficiência: relação recursos/resultados.", "Eficácia: atingir metas.", "Economicidade: menor custo.", "Produtividade: produção por unidade de recurso."], r("edital", "Anexo V, p. 61"), 1),
    Q("No ciclo PDCA, a etapa em que se comparam os resultados obtidos com as metas planejadas é:",
      ["Plan (planejar).", "Do (executar).", "Check (verificar).", "Act (agir).", "nenhuma."], 2,
      "Check: verificação.",
      ["Planejamento.", "Execução.", "Ação corretiva.", "Há etapa específica."], r("edital", "Anexo V, p. 61"), 1),
])

T("ce-31", "Relações humanas no trabalho e ética profissional", """
COMUNICAÇÃO E FEEDBACK
• Comunicação eficaz: clareza, escuta ativa, adequação ao interlocutor, verificação do entendimento. Ruídos: barreiras físicas, semânticas, emocionais.
• Feedback construtivo: específico, sobre comportamento (não a pessoa), oportuno, com sugestão de melhoria.

CONFLITOS (modelo Thomas-Kilmann)
• Competir (assertivo, pouco cooperativo), acomodar (cede), evitar (adia), comprometer/negociar (meio-termo), COLABORAR (assertivo e cooperativo — busca solução ganha-ganha).
• Conflito pode ser funcional (gera melhoria) ou disfuncional.

MOTIVAÇÃO E LIDERANÇA
• Maslow: necessidades fisiológicas → segurança → sociais → estima → autorrealização.
• Herzberg: fatores HIGIÊNICOS (salário, condições, chefia — evitam insatisfação) x MOTIVACIONAIS (reconhecimento, responsabilidade, crescimento — geram satisfação).
• Liderança situacional: o estilo (dirigir, orientar, apoiar, delegar) depende da maturidade da equipe.

ÉTICA PROFISSIONAL NO SERVIÇO PÚBLICO
• Deveres: honestidade, imparcialidade, legalidade, lealdade à instituição, sigilo, urbanidade, zelo, assiduidade.
• Assédio moral: exposição repetida a situações humilhantes; deve ser combatido e denunciado. Assédio sexual é crime (CP, art. 216-A).
• Trabalho em equipe e cortesia com colegas e cidadãos são parte da conduta funcional (Estatuto, Lei 6.745/1985).
""", [r("edital", "Anexo V, p. 61 — Relações humanas no trabalho e ética profissional")], [
    Q("Na gestão de conflitos, o estilo que combina alta assertividade e alta cooperação, buscando solução que atenda plenamente às duas partes, é:",
      ["competir.", "acomodar.", "evitar.", "colaborar.", "comprometer."], 3,
      "Colaboração: ganha-ganha.",
      ["Assertivo e pouco cooperativo.", "Cooperativo e pouco assertivo.", "Nem assertivo nem cooperativo.", "Solução intermediária, cada um cede."], r("edital", "Anexo V, p. 61"), 1),
    Q("Segundo Herzberg, salário e condições físicas de trabalho são fatores:",
      ["motivacionais, que geram satisfação duradoura.", "higiênicos, que evitam a insatisfação.", "de autorrealização.", "irrelevantes.", "de estima."], 1,
      "Fatores higiênicos (extrínsecos).",
      ["Motivacionais são intrínsecos (reconhecimento, crescimento).", "Autorrealização é de Maslow.", "São relevantes.", "Estima é de Maslow."], r("edital", "Anexo V, p. 61"), 1),
    Q("Um feedback construtivo deve ser:",
      ["genérico e sobre a personalidade do colega.", "específico, focado no comportamento observado e acompanhado de sugestão de melhoria.", "dado apenas na avaliação anual.", "feito em público para servir de exemplo.", "anônimo e sem detalhes."], 1,
      "Específico, sobre comportamento, oportuno e orientado a melhorar.",
      ["Deve focar comportamento, não pessoa.", "Deve ser oportuno.", "Correções em público constrangem.", "Feedback precisa de detalhes."], r("edital", "Anexo V, p. 61"), 1),
    Q("Na hierarquia de necessidades de Maslow, o nível mais alto é o de:",
      ["segurança.", "necessidades sociais.", "estima.", "autorrealização.", "necessidades fisiológicas."], 3,
      "Topo da pirâmide.",
      ["2º nível.", "3º nível.", "4º nível.", "Base."], r("edital", "Anexo V, p. 61"), 1),
])
