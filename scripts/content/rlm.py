from common import T, Q, r

E = lambda loc: r("edital", f"Anexo V, p. 58 — {loc}")

T("rlm-01", "Estruturas lógicas e associação", """
PROBLEMAS DE ASSOCIAÇÃO (pessoas × cargos × cidades...)
1. Monte uma tabela cruzando as categorias.
2. Marque primeiro as NEGATIVAS (X) — elas eliminam mais rápido.
3. Cada linha e cada coluna têm exatamente um "sim": quando sobrar uma única opção, ela é a certa.
4. Releia todas as pistas ao final para conferir.

CONDIÇÃO NECESSÁRIA x SUFICIENTE
• Em "Se P, então Q": P é suficiente para Q; Q é necessária para P.
• "Ser aprovada é necessário para tomar posse": tomar posse → foi aprovada (a recíproca não vale).

VERDADES E MENTIRAS
• Suponha que um personagem diz a verdade e veja se as falas se contradizem. Se houver contradição, a suposição é falsa.
• Procure falas que se contradizem diretamente: exatamente uma delas é verdadeira.

ORDENAÇÃO
• Desenhe uma linha (posições) e encaixe as pistas mais "fixas" primeiro (ex.: "C é o terceiro").
""", [E("Estruturas lógicas e dedução")], [
    Q("Ana, Bia e Caio trabalham, cada um, em um setor diferente: Licitações, Pessoal e Orçamento. Bia não trabalha em Licitações nem em Orçamento. Caio não trabalha em Licitações. Logo:",
      ["Ana trabalha em Orçamento.", "Caio trabalha em Pessoal.", "Ana trabalha em Licitações.", "Bia trabalha em Orçamento.", "Caio trabalha em Licitações."], 2,
      "Bia só pode estar em Pessoal. Caio não está em Licitações, então está em Orçamento. Sobra Licitações para Ana.",
      ["Orçamento ficou com Caio.", "Pessoal ficou com Bia.", "Bia está em Pessoal.", "Contradiz a pista sobre Caio."], E("associação"), 1),
    Q("\"Se a licença for emitida, a obra começará.\" A partir dessa afirmação, é correto concluir que:",
      ["a obra começar é condição suficiente para a licença.", "emitir a licença é condição suficiente para a obra começar.", "emitir a licença é condição necessária para a obra começar.", "se a obra começou, a licença foi emitida.", "se a licença não for emitida, a obra não começará."], 1,
      "Em P → Q, o antecedente (licença) é suficiente para o consequente (obra).",
      ["Inverte a relação.", "A afirmação não diz que só a licença permite a obra.", "É a recíproca, que não é garantida.", "É a inversa, que não é garantida."], E("condições necessárias e suficientes")),
    Q("Três servidores fazem afirmações: X: \"Y mente.\" Y: \"Z mente.\" Z: \"X e Y mentem.\" Sabendo que cada um mente ou diz a verdade, quem diz a verdade é:",
      ["apenas X.", "apenas Y.", "apenas Z.", "X e Z.", "Y e Z."], 1,
      "Se Z dissesse a verdade, X mentiria e então Y diria a verdade, mas Y diz que Z mente: contradição. Logo Z mente; então Y fala a verdade; X (\"Y mente\") mente. Z mente porque não é verdade que X e Y mentem. Só Y fala a verdade.",
      ["X afirma que Y mente, o que é falso.", "Z gera contradição se for verdadeiro.", "X mente.", "Z mente."], E("verdades e mentiras"), 3),
    Q("Em uma fila, Dora está à frente de Edu, Fábio está atrás de Edu e Gil está entre Dora e Edu. Quem está atrás de todos?",
      ["Dora", "Edu", "Fábio", "Gil", "Não é possível determinar."], 2,
      "Ordem: Dora, Gil, Edu, Fábio. Fábio é o último.",
      ["Dora é a primeira.", "Edu é o terceiro.", "Gil é o segundo.", "As pistas determinam a ordem."], E("ordenação"), 1),
])

T("rlm-02", "Razão, proporção, regra de três e porcentagem", """
RAZÃO E PROPORÇÃO
• Razão a/b; proporção a/b = c/d ⇔ a·d = b·c.
• Divisão em partes diretamente proporcionais: some os "pesos", calcule a constante k = total ÷ soma, multiplique cada peso por k.
• Inversamente proporcionais: use os inversos (1/a, 1/b...) como pesos.

REGRA DE TRÊS
• Simples: monte as grandezas em colunas; diretamente proporcionais → multiplica cruzado; inversas (mais trabalhadores → menos dias) → inverta uma das colunas.
• Composta: compare cada grandeza com a da incógnita (direta ou inversa), inverta as inversas e monte uma única proporção.

PORCENTAGEM
• x% = x/100. Aumento de i%: multiplicar por (1 + i/100). Desconto de d%: (1 − d/100).
• Aumentos/descontos sucessivos MULTIPLICAM: +10% e depois −10% = 1,1 × 0,9 = 0,99 → queda de 1%.
• Variação percentual = (novo − antigo) ÷ antigo.
""", [E("razões, proporções, regra de três e porcentagem")], [
    Q("Um bônus de R$ 9.000,00 será dividido entre três equipes em partes diretamente proporcionais a 2, 3 e 4. A equipe que recebe a maior parte recebe:",
      ["R$ 3.000,00", "R$ 3.500,00", "R$ 4.000,00", "R$ 4.500,00", "R$ 2.000,00"], 2,
      "Soma dos pesos = 9; k = 9.000 ÷ 9 = 1.000. Maior parte = 4 × 1.000 = R$ 4.000,00.",
      ["É a parte do peso 3.", "Não corresponde a nenhum peso.", "Seria metade do total.", "É a parte do peso 2."], E("divisão proporcional"), 1),
    Q("Quatro analistas revisam 60 processos em 5 dias. Mantido o ritmo, 6 analistas revisam 90 processos em:",
      ["3 dias", "4 dias", "5 dias", "6 dias", "7,5 dias"], 2,
      "Cada analista revisa 60 ÷ (4 × 5) = 3 processos/dia. 6 analistas: 18/dia. 90 ÷ 18 = 5 dias.",
      ["Erro de tratar as grandezas só como inversas.", "Cálculo incompleto.", "Erro de proporção.", "Considera só o aumento de processos."], E("regra de três composta"), 2),
    Q("Uma taxa sofreu aumento de 20% e, depois, desconto de 20%. Em relação ao valor inicial, o valor final é:",
      ["igual.", "4% menor.", "4% maior.", "2% menor.", "20% menor."], 1,
      "1,2 × 0,8 = 0,96 → 4% menor.",
      ["Percentuais sucessivos não se anulam.", "O resultado é queda, não aumento.", "Cálculo incorreto.", "Ignora o aumento anterior."], E("porcentagem"), 1),
    Q("O número de licenças emitidas passou de 250 para 300. A variação percentual foi de:",
      ["5%", "16,7%", "20%", "25%", "50%"], 2,
      "(300 − 250) ÷ 250 = 50 ÷ 250 = 0,20 = 20%.",
      ["Confunde diferença absoluta com percentual.", "Divide por 300 em vez de 250.", "Cálculo incorreto.", "Cálculo incorreto."], E("porcentagem"), 1),
    Q("Se 3 impressoras imprimem um lote em 8 horas, 4 impressoras iguais imprimem o mesmo lote em:",
      ["10h40", "6 horas", "5h30", "6h20", "4 horas"], 1,
      "Grandezas inversas: 3 × 8 = 4 × t → t = 6 horas.",
      ["Tratou como diretamente proporcional.", "Cálculo incorreto.", "Cálculo incorreto.", "Dividiu pela metade sem justificativa."], E("regra de três"), 1),
])

T("rlm-03", "Contagem, combinatória e probabilidade", """
PRINCÍPIO MULTIPLICATIVO: etapas independentes → multiplique as possibilidades de cada etapa.

A ORDEM IMPORTA?
• Sim → arranjo/permutação. Permutação de n: n!. Arranjo A(n,p) = n!/(n−p)!.
• Não → combinação C(n,p) = n!/[p!(n−p)!]. Ex.: comissões, grupos, escolha de pessoas sem cargo definido.
• Permutação com repetição: n!/(a!·b!...) (anagramas com letras repetidas).

PROBABILIDADE
• P = casos favoráveis ÷ casos possíveis (equiprováveis).
• Eventos independentes: P(A e B) = P(A)·P(B). Mutuamente exclusivos: P(A ou B) = P(A) + P(B).
• Complementar: P(não A) = 1 − P(A) — útil em "pelo menos um".

CONJUNTOS
• n(A ∪ B) = n(A) + n(B) − n(A ∩ B). Use diagrama de Venn começando pela interseção.
""", [E("Contagem, probabilidade e análise combinatória; conjuntos")], [
    Q("De 6 servidores, serão escolhidos 2 para uma comissão, sem distinção de função. O número de comissões possíveis é:",
      ["12", "15", "30", "36", "720"], 1,
      "Ordem não importa: C(6,2) = 6·5/2 = 15.",
      ["6 × 2 não tem sentido combinatório.", "É arranjo (ordem importa).", "6 × 6 permite repetir a pessoa.", "É 6!."], E("combinação"), 1),
    Q("Para presidente e secretário de uma comissão, há 5 candidatos. De quantas formas os cargos podem ser preenchidos?",
      ["10", "20", "25", "60", "120"], 1,
      "Ordem importa (cargos distintos): 5 × 4 = 20.",
      ["É combinação; aqui a ordem importa.", "Permite a mesma pessoa nos dois cargos.", "Cálculo incorreto.", "É 5!."], E("arranjo"), 1),
    Q("Em uma urna há 3 fichas azuis e 7 brancas. Retirando-se uma ficha ao acaso, a probabilidade de ser azul é:",
      ["3/7", "3/10", "7/10", "1/3", "1/10"], 1,
      "Favoráveis 3; possíveis 10 → 3/10.",
      ["Divide azuis por brancas.", "Probabilidade de branca.", "Cálculo incorreto.", "Desconsidera as 3 azuis."], E("probabilidade"), 1),
    Q("Em um setor de 40 servidores, 25 fizeram curso de LGPD, 18 fizeram curso de licitações e 8 fizeram os dois. Quantos não fizeram nenhum dos dois cursos?",
      ["0", "5", "7", "13", "15"], 1,
      "n(A ∪ B) = 25 + 18 − 8 = 35. Nenhum: 40 − 35 = 5.",
      ["Esquece de subtrair o total.", "Cálculo incorreto.", "Cálculo incorreto.", "Esquece a interseção."], E("conjuntos"), 2),
    Q("Uma moeda honesta é lançada 3 vezes. A probabilidade de sair pelo menos uma cara é:",
      ["1/8", "3/8", "1/2", "7/8", "3/4"], 3,
      "P(nenhuma cara) = (1/2)³ = 1/8. Pelo menos uma: 1 − 1/8 = 7/8.",
      ["É a chance de nenhuma cara.", "Exatamente uma cara.", "Cálculo incorreto.", "Cálculo incorreto."], E("probabilidade"), 2),
])

T("rlm-04", "Sistema métrico e medidas", """
• Comprimento: km → hm → dam → m → dm → cm → mm (cada passo ×10).
• Área: cada passo ×100 (m² → dm² ×100). 1 hectare (ha) = 10.000 m²; 1 km² = 100 ha.
• Volume: cada passo ×1.000. 1 dm³ = 1 litro; 1 m³ = 1.000 litros.
• Tempo: 1 h = 60 min = 3.600 s. Cuidado: 1,5 h = 1h30min (não 1h50).
• Massa: 1 t = 1.000 kg.

Dica: converta tudo para a mesma unidade antes de calcular. Perímetro soma os lados; área do retângulo = base × altura; volume do paralelepípedo = comprimento × largura × altura.
""", [E("Sistema métrico: medidas de tempo, comprimento, área e volume")], [
    Q("Uma área de preservação tem 2,5 km². Em hectares, isso corresponde a:",
      ["25 ha", "250 ha", "2.500 ha", "25.000 ha", "0,25 ha"], 1,
      "1 km² = 100 ha → 2,5 × 100 = 250 ha.",
      ["Fator 10 em vez de 100.", "Fator 1.000.", "Fator 10.000.", "Divisão indevida."], E("área"), 1),
    Q("Um reservatório tem 2 m de comprimento, 1,5 m de largura e 1 m de altura. Sua capacidade é de:",
      ["300 litros", "3.000 litros", "30.000 litros", "4.500 litros", "450 litros"], 1,
      "Volume = 2 × 1,5 × 1 = 3 m³ = 3.000 litros.",
      ["Fator 100.", "Fator 10.000.", "Soma em vez de produto.", "Cálculo incorreto."], E("volume"), 1),
    Q("Uma vistoria durou 2,75 horas. Isso equivale a:",
      ["2h75min", "2h45min", "2h30min", "2h07min", "3h15min"], 1,
      "0,75 h × 60 = 45 min → 2h45min.",
      ["Leitura decimal incorreta.", "Seria 2,5 h.", "Cálculo incorreto.", "Cálculo incorreto."], E("tempo"), 1),
    Q("Um terreno retangular de 80 m por 125 m tem área de:",
      ["1 hectare", "10 hectares", "0,1 hectare", "100 hectares", "1.000 m²"], 0,
      "80 × 125 = 10.000 m² = 1 ha.",
      ["Fator 10 errado.", "Fator 10 errado.", "Fator 100 errado.", "Cálculo incorreto."], E("área"), 2),
])

T("rlm-05", "Gráficos, tabelas e médias", """
• Média aritmética simples = soma ÷ quantidade.
• Média ponderada = Σ(valor × peso) ÷ Σ(pesos). Ex.: provas com pesos diferentes.
• Mediana = valor central dos dados ordenados (com quantidade par: média dos dois centrais).
• Moda = valor mais frequente.
• Se somarmos uma constante a todos os valores, a média aumenta essa constante; se multiplicarmos, a média é multiplicada.

GRÁFICOS
• Leia título, eixos e unidades. Gráfico de setores (pizza) mostra partes de um todo (100% = 360°).
• Cuidado com escalas que não começam do zero e com "variação absoluta" x "variação percentual".
""", [E("Gráficos, tabelas e médias")], [
    Q("Ana obteve 6, 8 e 9 em três provas com pesos 1, 2 e 3, respectivamente. Sua média ponderada é:",
      ["7,67", "8,00", "8,17", "8,50", "7,50"], 2,
      "(6·1 + 8·2 + 9·3) ÷ 6 = (6 + 16 + 27) ÷ 6 = 49 ÷ 6 ≈ 8,17.",
      ["É a média simples.", "Cálculo incorreto.", "Cálculo incorreto.", "Cálculo incorreto."], E("média ponderada"), 2),
    Q("Os tempos (em dias) de análise de 6 processos foram: 4, 7, 7, 9, 10, 15. A mediana é:",
      ["7", "8", "8,67", "9", "7,5"], 1,
      "Quantidade par: média dos centrais (7 e 9) = 8.",
      ["É a moda.", "É a média aritmética.", "Valor central único não existe aqui.", "Cálculo incorreto."], E("medidas de tendência central"), 2),
    Q("A média salarial de 5 servidores é R$ 8.000,00. Se cada um receber aumento de R$ 500,00, a nova média será:",
      ["R$ 8.100,00", "R$ 8.500,00", "R$ 10.500,00", "R$ 8.000,00", "R$ 12.500,00"], 1,
      "Somar constante a todos os valores soma a mesma constante à média.",
      ["Divide o aumento pelos 5.", "Soma o aumento total à média.", "Ignora o aumento.", "Cálculo incorreto."], E("médias"), 1),
    Q("Em um gráfico de setores, uma categoria corresponde a 25% do total. O ângulo do seu setor é:",
      ["25°", "45°", "90°", "120°", "180°"], 2,
      "25% de 360° = 90°.",
      ["Confunde porcentagem com grau.", "Cálculo incorreto.", "Corresponderia a 33%.", "Corresponderia a 50%."], E("gráficos"), 1),
])

T("rlm-06", "Sequências e padrões", """
ESTRATÉGIAS
1. Diferenças entre termos consecutivos (e diferenças das diferenças).
2. Razão (multiplica/divide pelo mesmo número).
3. Alternância: duas sequências intercaladas (posições ímpares x pares).
4. Letras: converta para posição no alfabeto (A=1, B=2...); atenção se a banca inclui K, W, Y.
5. Padrões cíclicos: o termo n de um ciclo de tamanho k é o termo da posição (resto de n ÷ k).

PA: an = a1 + (n−1)r; soma = (a1 + an)·n/2. PG: an = a1·q^(n−1).
""", [E("Sequências, padrões e regularidades")], [
    Q("Qual o próximo termo: 2, 5, 11, 23, 47, ...?",
      ["71", "94", "95", "96", "93"], 2,
      "Cada termo = anterior × 2 + 1: 47 × 2 + 1 = 95.",
      ["Somou 24.", "Só dobrou.", "Somou 2 ao dobro.", "Subtraiu 1 do dobro."], E("sequências"), 2),
    Q("Na sequência cíclica A, B, C, D, A, B, C, D, ..., a letra na 102ª posição é:",
      ["A", "B", "C", "D", "Não é possível determinar."], 1,
      "Ciclo de 4: 102 = 4 × 25 + 2 → resto 2 → B.",
      ["Resto 1.", "Resto 3.", "Resto 0 (múltiplo de 4).", "O padrão é determinado."], E("padrões cíclicos"), 1),
    Q("O 20º termo da progressão aritmética 3, 7, 11, ... é:",
      ["75", "79", "80", "83", "87"], 1,
      "a20 = 3 + 19 × 4 = 79.",
      ["Usou 18 razões.", "Cálculo incorreto.", "Usou 20 razões.", "Cálculo incorreto."], E("progressões"), 1),
    Q("Complete: 1, 4, 9, 16, 25, ...",
      ["30", "34", "36", "49", "32"], 2,
      "Quadrados perfeitos: 6² = 36.",
      ["Somou 5.", "Cálculo incorreto.", "É 7².", "Cálculo incorreto."], E("sequências"), 1),
])

T("rlm-07", "Lógica proposicional", """
CONECTIVOS E TABELA-VERDADE
• Negação ~p: inverte. • Conjunção p ∧ q ("e"): V só se ambas V.
• Disjunção p ∨ q ("ou"): F só se ambas F. • Disjunção exclusiva ("ou... ou"): V se exatamente uma for V.
• Condicional p → q ("se... então"): F só quando p V e q F (Vera Fischer).
• Bicondicional p ↔ q ("se e somente se"): V quando ambas têm o mesmo valor.

NEGAÇÕES (decorar)
• ~(p ∧ q) ≡ ~p ∨ ~q. • ~(p ∨ q) ≡ ~p ∧ ~q.
• ~(p → q) ≡ p ∧ ~q (mantém o primeiro E nega o segundo).
• Todo A é B → negação: Algum A não é B. • Nenhum A é B → negação: Algum A é B. • Algum A é B → negação: Nenhum A é B.

EQUIVALÊNCIAS DO CONDICIONAL
• p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q.
• NÃO são equivalentes: recíproca (q → p) e inversa (~p → ~q).

ARGUMENTOS VÁLIDOS
• Modus ponens: p → q; p; logo q. • Modus tollens: p → q; ~q; logo ~p.
• Falácias comuns: afirmar o consequente (q, logo p) e negar o antecedente (~p, logo ~q).
• Tautologia: sempre V; contradição: sempre F; número de linhas da tabela = 2^n.
""", [E("Lógica proposicional e argumentação")], [
    Q("A negação de \"O processo foi instruído e a decisão foi publicada\" é:",
      ["O processo não foi instruído e a decisão não foi publicada.", "O processo não foi instruído ou a decisão não foi publicada.", "Se o processo não foi instruído, a decisão foi publicada.", "O processo foi instruído ou a decisão foi publicada.", "O processo foi instruído e a decisão não foi publicada."], 1,
      "~(p ∧ q) ≡ ~p ∨ ~q (Lei de De Morgan).",
      ["Nega com \"e\": erro clássico (essa é a negação de \"ou\").", "~p → q equivale a p ∨ q, não à negação.", "É uma disjunção afirmativa, não nega nada.", "Nega só a segunda parte."], E("negações"), 1),
    Q("É equivalente a \"Se Ana estuda, então é aprovada\":",
      ["Se Ana é aprovada, então estuda.", "Se Ana não estuda, então não é aprovada.", "Se Ana não é aprovada, então não estuda.", "Ana estuda e é aprovada.", "Ana estuda e não é aprovada."], 2,
      "Contrapositiva: p → q ≡ ~q → ~p.",
      ["Recíproca: não equivale.", "Inversa: não equivale.", "Conjunção não equivale ao condicional.", "É a negação do condicional."], E("equivalências"), 1),
    Q("A proposição \"Se 2 + 2 = 5, então o IMA é uma autarquia\" é:",
      ["falsa, porque 2 + 2 ≠ 5.", "verdadeira, porque o antecedente é falso.", "falsa, porque o consequente é verdadeiro.", "indeterminada.", "verdadeira somente se 2 + 2 = 5."], 1,
      "Condicional com antecedente falso é sempre verdadeiro.",
      ["Antecedente falso torna o condicional verdadeiro.", "O condicional só é falso com V → F.", "O valor lógico é determinado.", "Não depende disso."], E("tabela-verdade"), 2),
    Q("Premissas: \"Se chove, a vistoria é adiada.\" \"A vistoria não foi adiada.\" Conclusão válida:",
      ["Choveu.", "Não choveu.", "A vistoria foi adiada.", "Pode ter chovido.", "Nada se conclui."], 1,
      "Modus tollens: p → q; ~q; logo ~p.",
      ["Contradiz o modus tollens.", "Contradiz a premissa.", "Não é válido: o argumento é conclusivo.", "Há conclusão válida."], E("argumentos"), 1),
    Q("A negação de \"Todos os candidatos estudaram a LAI\" é:",
      ["Nenhum candidato estudou a LAI.", "Algum candidato não estudou a LAI.", "Todos os candidatos não estudaram a LAI.", "Algum candidato estudou a LAI.", "Nenhum candidato deixou de estudar a LAI."], 1,
      "Negação de \"todo A é B\": \"algum A não é B\".",
      ["É a contrária, não a negação.", "Equivale a \"nenhum\".", "É compatível com a frase original.", "Equivale à frase original."], E("quantificadores"), 1),
])

T("rlm-08", "Formação e classificação de conceitos", """
Questões de "raciocínio verbal": identificar o critério que agrupa elementos e o "intruso".
• Procure: categoria (animal, objeto), função, forma, quantidade de letras/sílabas, posição alfabética, sons.
• Analogias: "A está para B assim como C está para ?" — descubra a relação entre A e B (parte/todo, causa/efeito, instrumento/função, oposto) e aplique a C.
• Classificação: um conceito pode pertencer a várias classes; a banca quer a relação MAIS precisa (ex.: autarquia → entidade da administração indireta com personalidade de direito público).
""", [E("Formação e classificação de conceitos")], [
    Q("Não pertence ao mesmo grupo dos demais:",
      ["autarquia", "fundação pública", "empresa pública", "secretaria de Estado", "sociedade de economia mista"], 3,
      "Secretaria é órgão da administração direta; as demais são entidades da administração indireta.",
      ["Entidade da indireta.", "Entidade da indireta.", "Entidade da indireta.", "Entidade da indireta."], E("classificação"), 1),
    Q("Médico está para hospital assim como professor está para:",
      ["aluno", "escola", "livro", "aula", "diploma"], 1,
      "Relação profissional/local de trabalho.",
      ["Aluno é o público, não o local.", "Livro é instrumento.", "Aula é a atividade.", "Diploma é documento."], E("analogias"), 1),
    Q("Na série \"pera, uva, maçã, banana, couve\", o termo que não pertence ao grupo é:",
      ["pera", "uva", "maçã", "banana", "couve"], 4,
      "Couve é hortaliça; as demais são frutas.",
      ["Fruta.", "Fruta.", "Fruta.", "Fruta."], E("classificação"), 1),
    Q("\"Lei\" está para \"artigo\" assim como \"livro\" está para:",
      ["biblioteca", "autor", "capítulo", "leitura", "editora"], 2,
      "Relação todo/parte: lei é dividida em artigos; livro, em capítulos.",
      ["Biblioteca contém livros (relação inversa).", "Autor é quem escreve.", "Leitura é ação.", "Editora publica."], E("analogias"), 1),
])

T("rlm-09", "Resolução de problemas", """
ROTEIRO
1. Identifique a pergunta exata (o que se pede, em que unidade).
2. Liste os dados e transforme o texto em equação.
3. Teste as alternativas quando a equação for trabalhosa (substituição reversa).
4. Confira se o resultado faz sentido (quantidade de pessoas inteira, idade positiva).

CLÁSSICOS
• Idades: a diferença entre duas idades é sempre a mesma.
• Torneiras/trabalho conjunto: some as "taxas" (1/ta + 1/tb = 1/t).
• Lucro/prejuízo sobre o custo ou sobre a venda: veja qual é a base do percentual.
• Problemas de "quantos de cada": sistema de duas equações (ex.: carros e motos, rodas e veículos).
""", [E("Resolução de situações-problema")], [
    Q("Uma servidora tem hoje o triplo da idade do filho. Daqui a 10 anos terá o dobro. A idade atual da servidora é:",
      ["20", "30", "36", "40", "45"], 1,
      "M = 3F e M + 10 = 2(F + 10) → 3F + 10 = 2F + 20 → F = 10, M = 30.",
      ["É o dobro da idade do filho.", "Não satisfaz a segunda condição.", "Não satisfaz as condições.", "Não satisfaz as condições."], E("problemas"), 2),
    Q("Um analista sozinho conclui um relatório em 6 horas; outro, em 3 horas. Juntos, levam:",
      ["1h30", "2 horas", "2h30", "4h30", "9 horas"], 1,
      "1/6 + 1/3 = 1/6 + 2/6 = 3/6 = 1/2 → 2 horas.",
      ["Cálculo incorreto.", "Cálculo incorreto.", "É a média dos tempos.", "É a soma dos tempos."], E("problemas"), 2),
    Q("Em um estacionamento há carros e motos, num total de 20 veículos e 56 rodas. O número de carros é:",
      ["6", "8", "10", "12", "14"], 1,
      "c + m = 20 e 4c + 2m = 56 → 2c = 56 − 40 = 16 → c = 8.",
      ["Cálculo incorreto.", "Cálculo incorreto.", "É o número de motos.", "Cálculo incorreto."], E("problemas"), 2),
    Q("Um equipamento comprado por R$ 2.000,00 foi revendido com lucro de 15% sobre o custo. O preço de venda foi:",
      ["R$ 2.015,00", "R$ 2.150,00", "R$ 2.300,00", "R$ 2.350,00", "R$ 1.700,00"], 2,
      "2.000 × 1,15 = 2.300.",
      ["Somou 15 reais.", "Somou 7,5%.", "Cálculo incorreto.", "Aplicou desconto."], E("porcentagem em problemas"), 1),
])
