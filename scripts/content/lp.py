from common import T, Q, r

E = lambda loc: r("edital", f"Anexo V, p. 58 — {loc}")

T("lp-01", "Interpretação de texto: o que a FURB cobra", """
COMPREENDER x INTERPRETAR
• Compreensão: o que o texto DIZ (informação explícita). Comandos típicos: "segundo o texto", "de acordo com o autor".
• Interpretação: o que se CONCLUI a partir do texto (informação implícita). Comandos: "infere-se", "depreende-se", "o texto sugere".

IMPLÍCITOS
• Pressuposto: informação que decorre de palavras do próprio enunciado. "Ana voltou a estudar" pressupõe que ela já estudava antes e parou. Marcadores: voltar a, deixar de, continuar, ainda, já, até, agora.
• Subentendido: insinuação que depende do contexto; o falante pode negar. "Está calor aqui, não?" pode sugerir que alguém abra a janela.
• Inferência: conclusão lógica autorizada pelo texto. Cuidado com extrapolação (ir além do texto), redução (ficar só com parte) e contradição.

TIPOS x GÊNEROS
• Tipos textuais (estrutura): narração, descrição, dissertação/argumentação, exposição, injunção (instrução).
• Gêneros (uso social): notícia, editorial, crônica, artigo de opinião, ofício, edital, manual, charge, tirinha. Um gênero pode misturar tipos.
• Editorial e artigo de opinião = argumentativos; notícia = predominantemente narrativo/expositivo; manual e receita = injuntivos.

MÉTODO DE PROVA
1. Leia o comando e sublinhe o verbo (afirma, infere, sugere, contradiz).
2. Volte ao trecho citado; não responda de memória.
3. Desconfie de alternativas com "sempre", "nunca", "somente", "todos" — costumam extrapolar.
4. A correta costuma ser uma paráfrase fiel do texto.
""", [E("Compreensão e interpretação")], [
    Q("Em \"O servidor deixou de responder aos e-mails depois da mudança de setor\", há o pressuposto de que o servidor:",
      ["nunca respondeu e-mails.", "respondia e-mails antes da mudança.", "foi transferido contra a vontade.", "não gosta do novo setor.", "passará a responder e-mails em breve."], 1,
      "\"Deixar de\" pressupõe que a ação acontecia antes. Logo, ele respondia e-mails antes da mudança.",
      ["Contradiz o pressuposto: ele respondia antes.", "Extrapolação: o texto não fala da vontade dele.", "Subentendido possível, mas não autorizado pelo enunciado.", "Previsão sem base no texto."], E("pressupostos"), 1),
    Q("Leia: \"Embora o orçamento tenha crescido, o número de vistorias caiu.\" Infere-se corretamente que:",
      ["o orçamento maior causou a queda das vistorias.", "não há relação necessária entre mais recursos e mais vistorias no caso.", "as vistorias foram extintas.", "o orçamento diminuiu.", "o número de vistorias aumentou."], 1,
      "A concessiva \"embora\" indica que o fato esperado (mais orçamento → mais vistorias) não ocorreu; não se afirma causa.",
      ["Extrapola: o texto não aponta causa, só contraste.", "Exagero: caiu, não foi extinto.", "Contradiz o texto: o orçamento cresceu.", "Contradiz o texto: o número caiu."], E("inferências")),
    Q("Assinale o gênero textual predominantemente injuntivo:",
      ["Editorial de jornal.", "Crônica.", "Manual de procedimentos de um sistema.", "Notícia.", "Biografia."], 2,
      "Manuais orientam o leitor a agir (verbos no imperativo, passo a passo): tipo injuntivo.",
      ["Editorial é argumentativo.", "Crônica tende ao narrativo/reflexivo.", "Notícia é narrativo-expositiva.", "Biografia é narrativa."], E("tipos e gêneros"), 1),
    Q("\"Até o diretor compareceu ao treinamento.\" A palavra \"até\" sugere que:",
      ["o diretor foi o último a chegar.", "a presença do diretor era pouco esperada.", "o treinamento terminou com o diretor.", "só o diretor compareceu.", "o diretor organizou o treinamento."], 1,
      "\"Até\" como operador argumentativo inclui algo inesperado, o argumento mais forte da escala.",
      ["Sentido temporal não se aplica aqui.", "Não há ideia de fim do evento.", "\"Até\" inclui, não exclui os outros.", "Não há informação sobre organização."], E("operadores argumentativos")),
    Q("Leia: \"A licença foi concedida, mas a obra só poderá começar após a vistoria.\" É correto afirmar que, segundo o texto:",
      ["a obra já começou.", "a vistoria é condição para o início da obra.", "a licença foi negada.", "a vistoria já ocorreu.", "a obra dispensa vistoria."], 1,
      "\"Só poderá começar após a vistoria\" estabelece a vistoria como condição prévia.",
      ["O texto diz que ainda poderá começar.", "A licença foi concedida.", "Não se afirma que ocorreu; ao contrário, é futura.", "Contradiz o texto."], E("compreensão"), 1),
])

T("lp-02", "Funções e figuras de linguagem", """
FUNÇÕES DA LINGUAGEM (foco em um elemento da comunicação)
• Referencial (denotativa): foco no assunto, informa. Ex.: notícia, relatório.
• Emotiva (expressiva): foco no emissor, 1ª pessoa, sentimentos.
• Apelativa (conativa): foco no receptor; imperativo, vocativo. Ex.: propaganda.
• Fática: foco no canal; testa ou mantém o contato ("Alô?", "Entendeu?").
• Metalinguística: o código explica o próprio código (dicionário, poema sobre poesia).
• Poética: foco na forma da mensagem (rima, ritmo, sonoridade).

FIGURAS MAIS COBRADAS
• Metáfora: comparação implícita ("Aquele setor é um labirinto").
• Comparação (símile): com conectivo ("como", "tal qual").
• Metonímia: troca por relação de proximidade (autor pela obra, continente pelo conteúdo: "bebeu um copo").
• Hipérbole: exagero ("já disse mil vezes").
• Eufemismo: suavização ("ele nos deixou" = morreu).
• Ironia: dizer o contrário do que se pensa.
• Antítese: ideias opostas ("riso e choro"); paradoxo: ideias opostas no mesmo ser, aparentemente absurdo ("silêncio ensurdecedor").
• Prosopopeia (personificação): características humanas a seres inanimados.
• Pleonasmo: repetição para reforço (vicioso quando inútil: "subir para cima").
• Aliteração (consoantes) e assonância (vogais): figuras sonoras.
• Gradação: sequência crescente ou decrescente.
""", [E("Funções e figuras de linguagem")], [
    Q("\"Servidor, confira seus dados no portal até sexta-feira!\" Predomina a função:",
      ["referencial.", "emotiva.", "apelativa.", "fática.", "metalinguística."], 2,
      "Imperativo e vocativo dirigidos ao receptor caracterizam a função apelativa (conativa).",
      ["A referencial apenas informa, sem ordem ao leitor.", "A emotiva expressaria sentimentos do emissor.", "A fática testaria o canal.", "Não há explicação do código."], E("funções da linguagem"), 1),
    Q("Em \"O silêncio da sala era ensurdecedor\", identifica-se:",
      ["eufemismo.", "paradoxo.", "metonímia.", "hipérbole.", "aliteração."], 1,
      "Silêncio que ensurdece une ideias contraditórias no mesmo ser: paradoxo (oxímoro).",
      ["Eufemismo suaviza algo desagradável.", "Metonímia troca termos por proximidade.", "Hipérbole é exagero, não contradição.", "Aliteração é repetição de consoantes."], E("figuras")),
    Q("\"O Planalto decidiu vetar o projeto.\" A figura presente é:",
      ["metáfora.", "metonímia.", "antítese.", "ironia.", "prosopopeia."], 1,
      "O lugar (Planalto) substitui quem decide (Presidência): metonímia.",
      ["Não há comparação implícita.", "Não há oposição de ideias.", "Não se diz o contrário do que se pensa.", "Embora pareça personificação, trata-se de troca lugar → instituição."], E("figuras")),
    Q("A função metalinguística predomina em:",
      ["um verbete de dicionário que define \"ato administrativo\".", "um anúncio de curso preparatório.", "um poema com rimas ricas.", "uma notícia sobre o concurso.", "um diário pessoal."], 0,
      "Definir palavras usando a língua é usar o código para falar do código.",
      ["Anúncio é apelativo.", "Rimas apontam para a função poética.", "Notícia é referencial.", "Diário é emotivo."], E("funções da linguagem"), 1),
    Q("\"Ele faltou com a verdade\" no lugar de \"ele mentiu\" exemplifica:",
      ["hipérbole.", "eufemismo.", "pleonasmo.", "gradação.", "antítese."], 1,
      "Suavizar uma expressão desagradável é eufemismo.",
      ["Hipérbole exagera.", "Pleonasmo repete ideia.", "Gradação é sequência crescente/decrescente.", "Antítese opõe ideias."], E("figuras"), 1),
])

T("lp-03", "Coesão, coerência e conectivos", """
COESÃO = ligação entre as partes do texto (gramatical/lexical). COERÊNCIA = sentido lógico do conjunto.

MECANISMOS DE COESÃO
• Referenciação: retomar (anáfora) ou antecipar (catáfora) termos com pronomes, sinônimos, hiperônimos ("o IMA... a autarquia...").
• Substituição e elipse: omitir termo já dito ("Ana estudou; Pedro, não" — elipse do verbo).
• Sequenciação: conectivos que fazem o texto progredir.

CONECTIVOS POR RELAÇÃO (decore!)
• Adição: e, também, além disso, não só... mas também.
• Oposição/adversidade: mas, porém, contudo, todavia, entretanto, no entanto.
• Concessão: embora, ainda que, mesmo que, conquanto, apesar de (verbo no subjuntivo; ideia contrária que não impede).
• Causa: porque, pois (antes do verbo), visto que, já que, uma vez que.
• Consequência: tão... que, de modo que, de sorte que.
• Conclusão: logo, portanto, por isso, pois (após o verbo, entre vírgulas).
• Condição: se, caso, desde que (com subjuntivo), contanto que.
• Finalidade: para que, a fim de que.
• Proporção: à medida que, à proporção que, quanto mais... mais.
• Conformidade: conforme, segundo, consoante.
• Tempo: quando, enquanto, logo que, assim que.
• Explicação: pois, porque (após ordem/pedido), isto é, ou seja.

DICAS
• Troca de conectivo só é correta se mantiver a mesma relação e a correção gramatical ("embora" exige subjuntivo; "mas" exige indicativo).
• "À medida que" (proporção) ≠ "na medida em que" (causa).
""", [E("Coesão e coerência")], [
    Q("Em \"O prazo era curto; o setor, contudo, entregou o relatório\", o conectivo \"contudo\" pode ser substituído, sem alterar o sentido, por:",
      ["portanto", "no entanto", "porque", "à medida que", "conforme"], 1,
      "\"Contudo\" é adversativo; \"no entanto\" mantém a oposição.",
      ["\"Portanto\" é conclusivo.", "\"Porque\" é causal.", "\"À medida que\" indica proporção.", "\"Conforme\" indica conformidade."], E("conectivos"), 1),
    Q("Assinale a frase com relação de concessão:",
      ["Se houver vaga, serei chamada.", "Estudei muito, por isso passei.", "Embora estivesse cansada, terminou o simulado.", "Saiu cedo para que não se atrasasse.", "À medida que estuda, aprende mais."], 2,
      "\"Embora\" introduz fato contrário que não impede a ação principal: concessão.",
      ["Condição.", "Conclusão/consequência.", "Finalidade.", "Proporção."], E("conectivos"), 1),
    Q("\"O IMA publicou o edital. A autarquia também divulgou o cronograma.\" A expressão \"A autarquia\" é um caso de:",
      ["catáfora por pronome.", "retomada por hiperônimo/expressão equivalente (anáfora).", "elipse.", "conectivo aditivo.", "ambiguidade."], 1,
      "\"A autarquia\" retoma \"o IMA\" com expressão de sentido mais geral: coesão referencial anafórica.",
      ["Catáfora antecipa; aqui há retomada.", "Elipse é omissão.", "Conectivo liga orações, não retoma termos.", "A referência é clara."], E("referenciação")),
    Q("Reescrevendo \"Como choveu, a vistoria foi adiada\" com o mesmo sentido, tem-se:",
      ["Embora tenha chovido, a vistoria foi adiada.", "A vistoria foi adiada, visto que choveu.", "Se chover, a vistoria será adiada.", "Choveu, mas a vistoria foi adiada.", "Choveu para que a vistoria fosse adiada."], 1,
      "\"Como\" anteposto indica causa; \"visto que\" mantém a relação causal.",
      ["Concessão altera o sentido.", "Condição hipotética altera tempo e sentido.", "Adversativa cria oposição inexistente.", "Finalidade é absurda no contexto."], E("conectivos")),
    Q("Em \"Ana estudou Direito Administrativo; Pedro, Português\", a vírgula após \"Pedro\" marca:",
      ["vocativo.", "aposto.", "elipse do verbo.", "inversão do sujeito.", "adjunto adverbial deslocado."], 2,
      "A vírgula indica a omissão do verbo \"estudou\" (zeugma/elipse).",
      ["Não há chamamento.", "Não há explicação de termo.", "O sujeito está na ordem direta.", "Não há adjunto deslocado."], E("elipse")),
])

T("lp-04", "Ortografia, acentuação e porquês", """
ACENTUAÇÃO (regras gerais)
• Oxítonas: acentuam-se as terminadas em A(s), E(s), O(s), EM, ENS: sofá, você, avô, também, parabéns.
• Paroxítonas: acentuam-se as terminadas em L, N, R, X, PS, Ã(s), ÃO(s), I(s), US, UM, UNS, ditongo: fácil, hífen, caráter, tórax, bíceps, órfã, órgão, júri, vírus, álbum, história.
• Proparoxítonas: todas são acentuadas: público, técnico, lâmpada.
• Monossílabos tônicos terminados em A, E, O(s): pá, pé, nós.

NOVO ACORDO (cai muito)
• Sem acento nos ditongos abertos ÉI e ÓI de paroxítonas: ideia, assembleia, heroico, jiboia (mas: papéis, herói — oxítonas mantêm).
• Sem acento em "oo" e "ee": voo, enjoo, creem, leem, veem.
• Hiatos I/U tônicos depois de ditongo em paroxítona perdem acento: feiura, baiuca.
• Acentos diferenciais mantidos: pôde (passado) x pode; pôr (verbo) x por; têm/vêm (plural) x tem/vem.
• Trema abolido (exceto nomes próprios).

PORQUÊS
• Por que: pergunta (direta ou indireta) ou "pelo qual": "Por que atrasou?"; "o motivo por que saí".
• Por quê: fim de frase/antes de pausa: "Atrasou por quê?"
• Porque: explicação/causa (= pois): "Atrasei porque choveu."
• Porquê: substantivo, com artigo: "Não sei o porquê da decisão."

ORTOGRAFIA ÚTIL
• Mal (oposto de bem) x mau (oposto de bom). • Há (tempo passado) x a (futuro/distância). • Senão (caso contrário) x se não (se + não). • Afim (afinidade) x a fim de (finalidade).
""", [E("Ortografia e acentuação; uso dos porquês")], [
    Q("Assinale a alternativa em que todas as palavras estão corretamente grafadas segundo o Novo Acordo:",
      ["idéia, vôo, heróico", "ideia, voo, heroico", "ideia, vôo, heróico", "idéia, voo, heroico", "ideia, voo, heróico"], 1,
      "Paroxítonas com ditongo aberto (ideia, heroico) e o hiato \"oo\" (voo) perderam o acento.",
      ["Todas com acento já abolido.", "\"Vôo\" e \"heróico\" perderam o acento.", "\"Idéia\" perdeu o acento.", "\"Heróico\" perdeu o acento (paroxítona)."], E("acentuação"), 1),
    Q("Complete: \"Ninguém explicou ____ o processo parou; queremos saber o ____ da demora.\"",
      ["porque / porquê", "por que / porquê", "porquê / por que", "por quê / porque", "por que / por quê"], 1,
      "Pergunta indireta = \"por que\"; substantivo com artigo = \"porquê\".",
      ["\"Porque\" é explicativo, não cabe em pergunta indireta.", "Inverte os usos.", "\"Por quê\" só no fim de frase.", "\"Por quê\" com artigo não existe; é \"o porquê\"."], E("porquês"), 1),
    Q("Está corretamente acentuada a palavra:",
      ["hífen", "juíz", "ítem", "caráteres", "rúbrica"], 0,
      "Paroxítona terminada em N é acentuada: hífen.",
      ["Juiz é oxítona terminada em Z: sem acento.", "Item é paroxítona terminada em EM: sem acento.", "O plural é \"caracteres\", sem acento.", "\"Rubrica\" é paroxítona, sem acento."], E("acentuação")),
    Q("Assinale a frase correta:",
      ["Eles tem direito ao recurso.", "Ele pôde recorrer ontem, mas hoje não pode mais.", "Ninguém pode por o processo de lado.", "Elas vem amanhã para a reunião.", "Os servidores lêem o edital."], 1,
      "\"Pôde\" (passado) x \"pode\" (presente): acento diferencial mantido.",
      ["Plural: \"têm\".", "Verbo \"pôr\" leva acento.", "Plural: \"vêm\".", "\"Leem\" perdeu o acento."], E("acentuação")),
    Q("Assinale a alternativa correta quanto à grafia:",
      ["Ele chegou a dois anos no setor.", "O servidor estava de mau humor.", "Faça o relatório, se não haverá atraso.", "Estudou afim de passar.", "O sistema funcionou mau."], 1,
      "\"Mau\" opõe-se a \"bom\": mau humor.",
      ["Tempo passado: \"há dois anos\".", "Caso contrário: \"senão\".", "Finalidade: \"a fim de\".", "Advérbio oposto a \"bem\": \"mal\"."], E("ortografia"), 1),
])

T("lp-05", "Morfologia: classes e formação de palavras", """
FORMAÇÃO DE PALAVRAS
• Derivação prefixal (in-feliz), sufixal (feliz-mente), prefixal e sufixal (des-leal-dade: existem "desleal" e "lealdade"), parassintética (prefixo e sufixo ao mesmo tempo, sem existir só um: en-tard-ecer, a-manh-ecer), regressiva (substantivo a partir do verbo: lutar → luta; debater → debate), imprópria (mudança de classe: "o não", "o jantar").
• Composição por justaposição (girassol, passatempo — sem perda de som) e por aglutinação (planalto, embora — com perda).
• Hibridismo (televisão: grego + latim), onomatopeia, sigla, abreviação.

CLASSES DE PALAVRAS (10)
Variáveis: substantivo, artigo, adjetivo, numeral, pronome, verbo. Invariáveis: advérbio, preposição, conjunção, interjeição.

O "QUE" (campeão de prova)
• Pronome relativo: retoma antecedente, troca por "o qual": "O edital que saiu".
• Conjunção integrante: inicia oração substantiva, troca por "isso": "Sei que passarei".
• Conjunção consecutiva: "tão... que". • Advérbio de intensidade: "Que difícil!". • Substantivo (quê): "um quê de mistério".

"SE"
• Pronome apassivador (partícula apassivadora): verbo transitivo direto + se: "Vendem-se casas".
• Índice de indeterminação do sujeito: VTI/VI + se: "Precisa-se de servidores".
• Conjunção condicional ("se houver") ou integrante ("não sei se vou").
• Pronome reflexivo ("ela se feriu").

TEMPOS E MODOS
• Indicativo = certeza; subjuntivo = hipótese/desejo; imperativo = ordem.
• Pretérito imperfeito = ação habitual/contínua no passado; perfeito = ação concluída; mais-que-perfeito = passado anterior a outro passado (\"fizera\").
""", [E("Morfologia")], [
    Q("A palavra \"entardecer\" é formada por:",
      ["derivação prefixal.", "derivação sufixal.", "derivação parassintética.", "composição por aglutinação.", "derivação regressiva."], 2,
      "Prefixo \"en-\" e sufixo \"-ecer\" entram juntos; não existem \"entarde\" nem \"tardecer\".",
      ["Só prefixo não forma palavra existente.", "Só sufixo não forma palavra existente.", "Não há junção de radicais.", "Regressiva reduz a palavra."], E("formação de palavras")),
    Q("Em \"O relatório que a comissão aprovou será publicado\", o \"que\" é:",
      ["conjunção integrante.", "pronome relativo.", "conjunção consecutiva.", "advérbio de intensidade.", "preposição."], 1,
      "Retoma \"relatório\" e pode ser trocado por \"o qual\": pronome relativo.",
      ["Integrante não tem antecedente e equivale a \"isso\".", "Consecutiva exige \"tão/tanto... que\".", "Não intensifica.", "\"Que\" não é preposição nesse uso."], E("classes de palavras"), 1),
    Q("Assinale a frase em que o \"se\" é índice de indeterminação do sujeito:",
      ["Vendem-se terrenos.", "Precisa-se de analistas.", "Ela se preparou bem.", "Se chover, adiaremos.", "Não sei se irei."], 1,
      "\"Precisar\" é transitivo indireto (precisar de): \"se\" indetermina o sujeito e o verbo fica no singular.",
      ["Com VTD, o \"se\" é apassivador.", "Pronome reflexivo.", "Conjunção condicional.", "Conjunção integrante."], E("classes de palavras")),
    Q("A palavra \"debate\" (de \"debater\") é formada por:",
      ["derivação regressiva.", "derivação imprópria.", "composição.", "derivação sufixal.", "hibridismo."], 0,
      "Substantivo formado pela redução do verbo: derivação regressiva.",
      ["Imprópria é mudança de classe sem alterar a forma.", "Não há dois radicais.", "Não houve acréscimo de sufixo.", "Hibridismo mistura línguas."], E("formação de palavras")),
    Q("Em \"Quando cheguei, o processo já fora arquivado\", o verbo destacado \"fora\" está no:",
      ["pretérito perfeito do indicativo.", "pretérito mais-que-perfeito do indicativo.", "futuro do subjuntivo.", "pretérito imperfeito do subjuntivo.", "presente do indicativo."], 1,
      "\"Fora\" (= tinha sido) indica fato anterior a outro fato passado: mais-que-perfeito.",
      ["O perfeito seria \"foi\".", "Futuro do subjuntivo seria \"for\".", "Imperfeito do subjuntivo seria \"fosse\".", "Presente seria \"é\"."], E("tempos verbais")),
])

T("lp-06", "Sintaxe: concordância, regência, crase, pontuação e colocação", """
CONCORDÂNCIA VERBAL
• Verbo concorda com o sujeito, mesmo posposto: "Faltaram documentos".
• Haver (= existir/ocorrer) e fazer (tempo) são impessoais: "Houve problemas"; "Faz dois anos". O auxiliar também fica no singular: "Deve haver recursos".
• Partícula apassivadora: "Alugam-se salas" (plural). Índice de indeterminação: "Precisa-se de técnicos" (singular).
• "A maioria dos servidores votou/votaram" (ambos aceitos). "Mais de um" → singular. Porcentagem concorda com o numeral ou o especificador.

CONCORDÂNCIA NOMINAL
• "Anexo/incluso/obrigado/mesmo" concordam: "Seguem anexas as certidões". "Em anexo" é invariável.
• "É proibido entrada" x "É proibida a entrada" (com artigo, concorda). "Meio" advérbio é invariável: "meio cansada". "Bastante" adjetivo varia ("bastantes provas").

REGÊNCIA
• Assistir (ver) a; aspirar (desejar) a; visar (pretender) a; obedecer a; preferir X a Y (não "do que"); implicar (acarretar) é transitivo direto: "implica mudanças"; chegar/ir a (não "em"); simpatizar com (não é pronominal).
• Pronome relativo leva a preposição exigida: "o cargo a que aspiro"; "a lei de que precisamos".

CRASE (a + a)
• Ocorre antes de palavra feminina que admite artigo, quando o termo regente pede "a": "Refiro-me à servidora".
• Não ocorre antes de: masculino, verbo, pronomes pessoais e a maioria dos de tratamento, "uma", palavras repetidas (cara a cara).
• Obrigatória em locuções femininas: às vezes, à medida que, à noite. Facultativa: antes de possessivo feminino ("à/a sua sala"), nomes de mulher e "até a".

PONTUAÇÃO
• Não se separa sujeito de verbo nem verbo de complemento com vírgula.
• Vírgula obrigatória: aposto explicativo, vocativo, adjunto adverbial deslocado longo, orações adjetivas explicativas, conjunções intercaladas ("pois, porém, portanto" deslocados).
• Adjetiva restritiva (sem vírgula) limita; explicativa (com vírgula) generaliza: "Os servidores que estudaram passaram" ≠ "Os servidores, que estudaram, passaram".

COLOCAÇÃO PRONOMINAL
• Próclise obrigatória com palavras atrativas: negativas, pronomes relativos/indefinidos, conjunções subordinativas, advérbios sem vírgula: "Não se sabe"; "que me disseram".
• Não se inicia frase com pronome oblíquo átono (norma-padrão): "Disseram-me".
• Mesóclise com futuro do presente/pretérito sem atrativo: "Far-se-á".
""", [E("Sintaxe")], [
    Q("Assinale a frase correta quanto à concordância:",
      ["Houveram muitas inscrições.", "Fazem três anos que estudo.", "Devem haver erros no edital.", "Seguem anexas as certidões solicitadas.", "Precisam-se de analistas."], 3,
      "\"Anexo\" concorda com o substantivo: anexas as certidões.",
      ["\"Haver\" = existir é impessoal: houve.", "\"Fazer\" (tempo) é impessoal: faz.", "O auxiliar de verbo impessoal fica no singular: deve haver.", "Com VTI, o verbo fica no singular: precisa-se."], E("concordância"), 1),
    Q("Está correta quanto à regência:",
      ["Prefiro estudar de manhã do que à noite.", "Assisti o vídeo da aula.", "A mudança implica novos custos.", "Chegamos no IMA às 13h.", "O cargo que aspiro exige graduação."], 2,
      "\"Implicar\" (acarretar) é transitivo direto: implica novos custos.",
      ["\"Preferir\" rege \"a\": prefiro X a Y.", "\"Assistir\" (ver) rege \"a\": assisti ao vídeo.", "\"Chegar\" rege \"a\": chegamos ao IMA.", "Faltou a preposição: o cargo a que aspiro."], E("regência")),
    Q("O sinal de crase está correto em:",
      ["Entregou o processo à ele.", "Compareceu à audiência pública.", "Começou à estudar cedo.", "Dirigiu-se à Vossa Senhoria.", "Ficaram frente à frente."], 1,
      "\"Comparecer\" rege \"a\" e \"audiência\" admite artigo: a + a = à.",
      ["Não há crase antes de pronome pessoal.", "Não há crase antes de verbo.", "Não há crase antes de pronome de tratamento.", "Não há crase entre palavras repetidas."], E("crase")),
    Q("Assinale a frase pontuada corretamente:",
      ["Os candidatos, devem chegar às 13h15.", "O IMA, autarquia estadual, publicou o edital.", "A comissão analisou, os recursos.", "Ana Gisele estudou e, passou.", "Durante a prova é proibido, usar celular."], 1,
      "O aposto explicativo \"autarquia estadual\" deve ficar entre vírgulas.",
      ["Vírgula separando sujeito e verbo.", "Vírgula separando verbo e complemento.", "Vírgula indevida depois do \"e\".", "Vírgula separando verbo de seu sujeito oracional."], E("pontuação"), 1),
    Q("A colocação pronominal está de acordo com a norma-padrão em:",
      ["Me disseram que o resultado saiu.", "Não informaram-me o prazo.", "Tudo se resolveu na reunião.", "Quando avisaram-nos, já era tarde.", "Lhe entregaram o recurso."], 2,
      "O pronome indefinido \"tudo\" atrai o pronome átono: próclise.",
      ["Não se inicia frase com pronome átono.", "\"Não\" exige próclise: não me informaram.", "Conjunção subordinativa exige próclise: quando nos avisaram.", "Não se inicia frase com pronome átono."], E("colocação pronominal")),
])

T("lp-07", "Semântica: sentido das palavras", """
• Denotação: sentido literal, de dicionário. Conotação: sentido figurado, depende do contexto.
• Sinônimos: sentidos semelhantes (nem sempre intercambiáveis em qualquer contexto). Antônimos: sentidos opostos.
• Hiperônimo: termo geral (servidor público); hipônimo: termo específico (analista, técnico). Hiperônimos são ótimos para retomar termos sem repetir.
• Homônimos: mesma pronúncia e/ou grafia, sentidos diferentes: cela (prisão) x sela (arreio); seção (divisão) x sessão (reunião) x cessão (ato de ceder); concerto (musical) x conserto (reparo).
• Parônimos: palavras parecidas: descrição x discrição; eminente (ilustre) x iminente (prestes a ocorrer); ratificar (confirmar) x retificar (corrigir); deferir (atender) x diferir (adiar/divergir); infligir (aplicar pena) x infringir (violar); mandado (ordem judicial) x mandato (período).
• Polissemia: uma palavra com vários sentidos relacionados ("ponto": de ônibus, de vista, final).
• Ambiguidade: duplo sentido indesejado, geralmente por posição de termos ou pronome mal colocado: "O diretor falou com o analista sobre sua promoção" (de quem?).

FURB costuma pedir: "a palavra X pode ser substituída, sem alteração de sentido, por..." — teste a troca na frase toda.
""", [E("Semântica")], [
    Q("Assinale a alternativa em que a palavra está empregada corretamente:",
      ["A comissão retificou o resultado, confirmando-o integralmente.", "O pedido foi deferido, isto é, atendido.", "O servidor infligiu a norma de conduta.", "A posse é eminente: ocorrerá amanhã.", "O juiz expediu um mandato de segurança."], 1,
      "Deferir = atender, conceder.",
      ["Confirmar é ratificar; retificar é corrigir.", "Violar norma é infringir.", "Prestes a ocorrer é iminente.", "Ordem judicial é mandado."], E("parônimos"), 1),
    Q("Em \"A reunião da sessão plenária foi transferida para a seção de protocolo\", as palavras destacadas significam, respectivamente:",
      ["ato de ceder / reunião", "reunião / divisão de um órgão", "divisão / reunião", "reunião / ato de ceder", "cessão / divisão"], 1,
      "Sessão = reunião; seção = divisão, departamento.",
      ["Cessão é ato de ceder.", "Inverte os sentidos.", "Seção não é ato de ceder.", "Não há a palavra cessão no trecho."], E("homônimos"), 1),
    Q("A frase com ambiguidade é:",
      ["O analista entregou o relatório ao diretor.", "O diretor disse ao analista que seu projeto foi aprovado.", "A prova será às 14h15.", "Os servidores estudaram a lei.", "O edital foi retificado em novembro."], 1,
      "\"Seu projeto\" pode ser do diretor ou do analista.",
      ["Sem duplo sentido.", "Sem duplo sentido.", "Sem duplo sentido.", "Sem duplo sentido."], E("ambiguidade")),
    Q("Em \"servidor público\" e \"analista administrativo\", a relação entre os termos é de:",
      ["sinonímia.", "antonímia.", "hiperonímia/hiponímia.", "homonímia.", "paronímia."], 2,
      "\"Servidor público\" é termo geral (hiperônimo); \"analista\" é específico (hipônimo).",
      ["Não têm o mesmo sentido.", "Não são opostos.", "Não têm mesma forma.", "Não são parecidos na forma."], E("hiperônimos")),
    Q("\"A decisão foi um balde de água fria para a equipe.\" A expressão está em sentido:",
      ["denotativo.", "conotativo.", "técnico.", "literal.", "ambíguo."], 1,
      "Sentido figurado (decepção): conotação.",
      ["Denotativo é literal.", "Não é termo técnico.", "Não houve água real.", "O sentido é claro."], E("conotação"), 1),
])

T("lp-08", "Reescrita de frases", """
Na reescrita a banca pergunta: a nova versão (1) mantém o SENTIDO? (2) mantém a CORREÇÃO gramatical?

CHECKLIST
1. Conectivo trocado mantém a mesma relação? ("porém" → "no entanto" sim; "porém" → "portanto" não).
2. Modo verbal acompanha o conectivo? "Embora" + subjuntivo ("embora seja"); "apesar de" + infinitivo ("apesar de ser").
3. Voz ativa ↔ passiva: o tempo verbal deve ser mantido. "A comissão analisou os recursos" → "Os recursos foram analisados pela comissão" (pretérito perfeito → foram + particípio).
4. Mudou a posição de termo? Confira a pontuação (adjunto deslocado pede vírgula) e a concordância (verbo concorda com o novo sujeito).
5. Discurso direto ↔ indireto: ajustar pessoa, tempo (presente → pretérito imperfeito; perfeito → mais-que-perfeito) e advérbios (hoje → naquele dia; aqui → ali).
6. Oração adjetiva restritiva x explicativa: tirar ou pôr vírgulas MUDA o sentido.
7. Substituição de palavras: o sinônimo serve NAQUELE contexto?
""", [E("Reescrita textual")], [
    Q("Mantém o sentido e a correção a reescrita de \"A comissão analisou os recursos\" na voz passiva:",
      ["Os recursos analisaram a comissão.", "Os recursos foram analisados pela comissão.", "Os recursos são analisados pela comissão.", "Analisou-se os recursos pela comissão.", "Os recursos tinham sido analisados pela comissão."], 1,
      "Pretérito perfeito \"analisou\" → \"foram analisados\"; agente da passiva \"pela comissão\".",
      ["Inverte agente e paciente.", "Muda o tempo para presente.", "Concordância errada (analisaram-se) e mistura de construções.", "Muda o tempo para mais-que-perfeito."], E("reescrita")),
    Q("\"Apesar de estar cansada, Ana terminou o simulado.\" Reescrita correta e equivalente:",
      ["Embora estava cansada, Ana terminou o simulado.", "Embora estivesse cansada, Ana terminou o simulado.", "Porque estava cansada, Ana terminou o simulado.", "Ana estava cansada, portanto terminou o simulado.", "Se estivesse cansada, Ana terminaria o simulado."], 1,
      "\"Embora\" + subjuntivo mantém a concessão.",
      ["\"Embora\" exige subjuntivo.", "Muda para causa.", "Muda para conclusão.", "Muda para condição hipotética."], E("reescrita"), 1),
    Q("Discurso indireto de: O diretor disse: \"Hoje publicaremos o resultado.\"",
      ["O diretor disse que hoje publicaremos o resultado.", "O diretor disse que naquele dia publicariam o resultado.", "O diretor disse que amanhã publicarão o resultado.", "O diretor disse: publicariam hoje o resultado.", "O diretor disse que naquele dia publicaremos o resultado."], 1,
      "Futuro do presente → futuro do pretérito; \"hoje\" → \"naquele dia\"; 1ª → 3ª pessoa.",
      ["Mantém tempo, pessoa e advérbio do discurso direto.", "Muda o advérbio de tempo indevidamente.", "Mistura discurso direto e indireto.", "Mantém o tempo e a pessoa errados."], E("reescrita")),
    Q("Altera o sentido da frase \"Os candidatos que fizeram o curso foram aprovados\" a seguinte reescrita:",
      ["Foram aprovados os candidatos que fizeram o curso.", "Os candidatos, que fizeram o curso, foram aprovados.", "Os candidatos que tinham feito o curso foram aprovados.", "Foram aprovados os candidatos que haviam feito o curso.", "Os candidatos aprovados foram os que fizeram o curso."], 1,
      "Com vírgulas a oração vira explicativa: passa a dizer que TODOS fizeram o curso e foram aprovados.",
      ["Só muda a ordem; sentido mantido.", "Mais-que-perfeito composto mantém a anterioridade sem mudar o sentido essencial.", "Equivalente.", "Equivalente."], E("reescrita")),
    Q("\"O servidor chegou atrasado porque o ônibus quebrou.\" Mantém sentido e correção:",
      ["O ônibus quebrou, portanto o servidor chegou atrasado.", "O servidor chegou atrasado, embora o ônibus tenha quebrado.", "O ônibus quebrou, mas o servidor chegou atrasado.", "Se o ônibus quebrar, o servidor chega atrasado.", "O servidor chegou atrasado para que o ônibus quebrasse."], 0,
      "Causa → consequência/conclusão: a relação lógica se mantém.",
      ["Concessão inverte a lógica.", "Adversativa cria oposição inexistente.", "Hipótese muda tempo e sentido.", "Finalidade é absurda."], E("reescrita"), 1),
])

T("lp-09", "Variação linguística", """
• Variação diatópica (geográfica/regional): "aipim/mandioca/macaxeira".
• Diastrática (social/grupo): gírias, jargões profissionais.
• Diafásica (situacional/estilística): formal x informal conforme o contexto.
• Diacrônica (histórica): mudanças ao longo do tempo ("vossa mercê" → "você").

PONTOS DE PROVA
• Não existe "erro" na variação em si: existe ADEQUAÇÃO ao contexto. A norma-padrão é a variedade de prestígio exigida em documentos oficiais, provas e textos formais.
• Preconceito linguístico: julgar falantes por sua variedade. A banca costuma tratar como atitude a ser evitada.
• Redação oficial exige impessoalidade, formalidade, clareza e concisão (Manual de Redação da Presidência): no serviço público, usa-se a norma-padrão.
""", [E("Variação linguística")], [
    Q("A diferença de uso entre \"mexerica\", \"bergamota\" e \"tangerina\" exemplifica variação:",
      ["histórica.", "regional.", "situacional.", "social.", "morfológica."], 1,
      "Nomes diferentes para a mesma fruta em regiões diferentes: variação diatópica.",
      ["Histórica é mudança no tempo.", "Situacional depende do contexto formal/informal.", "Social depende do grupo.", "Não é tipo de variação linguística."], E("variação"), 1),
    Q("Sobre a norma-padrão, é correto afirmar:",
      ["É a única forma correta de falar em qualquer situação.", "É a variedade de prestígio, adequada a situações formais como documentos oficiais.", "Deve ser abandonada em provas de concurso.", "É sinônimo de linguagem coloquial.", "Não sofre mudanças ao longo do tempo."], 1,
      "A norma-padrão é a referência para contextos formais; as demais variedades são adequadas a outros contextos.",
      ["Desconsidera a adequação ao contexto.", "Concursos exigem a norma-padrão.", "Coloquial é informal.", "A língua, inclusive a norma, muda com o tempo."], E("variação")),
    Q("Um ofício enviado pelo IMA a um órgão federal deve utilizar:",
      ["gírias da área ambiental para aproximar os interlocutores.", "linguagem formal, clara e impessoal, segundo a norma-padrão.", "linguagem regional de Santa Catarina.", "abreviações informais para ganhar tempo.", "linguagem poética para sensibilizar o leitor."], 1,
      "Comunicação oficial exige formalidade, clareza, concisão e impessoalidade.",
      ["Gírias são inadequadas.", "Regionalismos podem prejudicar a clareza.", "Abreviações informais são inadequadas.", "A função poética não cabe em ofício."], E("adequação"), 1),
    Q("A substituição de \"vossa mercê\" por \"você\" ao longo dos séculos é exemplo de variação:",
      ["diatópica.", "diastrática.", "diacrônica.", "diafásica.", "fonética regional."], 2,
      "Mudança ao longo do tempo: variação diacrônica (histórica).",
      ["Diatópica é regional.", "Diastrática é social.", "Diafásica é situacional.", "Não se trata de região."], E("variação")),
])
