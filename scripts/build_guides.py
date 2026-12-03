"""Gera data/guides.json: roteiro de estudo por tópico (leituras oficiais + vídeos do YouTube).

Leituras: links para a fonte oficial (Planalto/ALESC), com âncora do artigo quando existe.
Vídeos: buscados na página pública de resultados do YouTube; só entram canais de cursos/professores
reconhecidos (lista CHANNELS) e vídeos que aceitam incorporação (oEmbed 200). Nada é inventado:
se nenhum vídeo passar no filtro, o tópico fica sem vídeo e o app mostra a pendência.
Uso: python3 -I scripts/build_guides.py <projeto> <dir_cache>
"""
import json, re, subprocess, sys, time
from pathlib import Path

root, cache = Path(sys.argv[1]), Path(sys.argv[2])
PL = "https://www.planalto.gov.br/ccivil_03/"
CF = PL + "constituicao/constituicao.htm"
L = {
    "9784": PL + "leis/l9784.htm", "12527": PL + "_ato2011-2014/2011/lei/l12527.htm", "13709": PL + "_ato2015-2018/2018/lei/l13709.htm",
    "8429": PL + "leis/l8429.htm", "12846": PL + "_ato2011-2014/2013/lei/l12846.htm", "4320": PL + "leis/l4320.htm",
    "lrf": PL + "leis/lcp/lcp101.htm", "14133": PL + "_ato2019-2022/2021/lei/l14133.htm", "9637": PL + "leis/l9637.htm",
    "9790": PL + "leis/l9790.htm", "13019": PL + "_ato2011-2014/2014/lei/l13019.htm", "lindb": PL + "decreto-lei/del4657compilado.htm",
    "cp": PL + "decreto-lei/del2848compilado.htm", "6938": PL + "leis/l6938.htm", "lc140": PL + "leis/lcp/lcp140.htm",
    "sc14675": "https://leis.alesc.sc.gov.br/html/2009/14675_2009_lei.html", "sc17354": "https://leis.alesc.sc.gov.br/html/2017/17354_2017_lei.html",
    "sc6745": "https://leis.alesc.sc.gov.br/html/1985/6745_1985_lei.html", "sc741": "https://leis.alesc.sc.gov.br/html/2019/741_2019_lei_complementar.html",
    "edital": "https://anexos-r2.selecao.net.br/uploads/342/concursos/584/anexos/6e92d322-854e-4590-8338-b953838877ff.pdf",
}
def rd(title, url, locator, art=None):
    return {"title": title, "url": url + (f"#art{art}" if art else ""), "locator": locator}

def cf(title, art, loc): return rd(title, CF, loc, art)

# tópico → (consultas no YouTube, leituras oficiais, dica de estudo)
G = {
 # ---------------- Língua Portuguesa ----------------
 "lp-01": (["interpretação de texto para concursos aula", "inferência pressuposto subentendido aula concurso"], [], "Leia o enunciado antes do texto e grife a palavra que define o que a questão pede (inferir, afirmar, sugerir)."),
 "lp-02": (["funções da linguagem aula concurso", "figuras de linguagem para concursos aula"], [], "Associe cada função ao elemento da comunicação (emissor → emotiva, receptor → apelativa...)."),
 "lp-03": (["coesão e coerência textual aula concurso", "conectivos e operadores argumentativos concurso aula"], [], "Monte uma tabela conectivo → relação (adição, oposição, causa, conclusão, concessão)."),
 "lp-04": (["acentuação gráfica regras concurso aula", "uso dos porquês aula concurso"], [], "Pratique com listas curtas; acentuação cai em detalhes do Novo Acordo."),
 "lp-05": (["classes de palavras aula completa concurso", "formação de palavras derivação composição concurso"], [], "Foque no valor da palavra no contexto (ex.: 'que' pronome x conjunção)."),
 "lp-06": (["concordância verbal e nominal concurso aula", "regência verbal e nominal concurso aula", "crase para concursos aula", "pontuação vírgula para concursos aula", "colocação pronominal concurso aula"], [], "Tópico mais cobrado: estude em blocos (concordância → regência → crase → pontuação → colocação)."),
 "lp-07": (["semântica para concursos aula", "polissemia ambiguidade sinônimos aula português"], [], "Treine substituições de palavras mantendo o sentido — padrão de questão FURB."),
 "lp-08": (["reescrita de frases questões concurso aula"], [], "Ao reescrever, cheque: sentido mantido? correção gramatical mantida?"),
 "lp-09": (["variação linguística aula concurso"], [], "Saiba diferenciar adequação (contexto) de correção (norma-padrão)."),
 # ---------------- Raciocínio Lógico ----------------
 "rlm-01": (["associação lógica raciocínio lógico concurso aula"], [], "Use tabela de associação e marque o que é impossível primeiro."),
 "rlm-02": (["razão e proporção regra de três concurso aula", "porcentagem para concursos aula"], [], "Porcentagens sucessivas multiplicam fatores (1,15 × 0,90)."),
 "rlm-03": (["análise combinatória para concursos aula", "probabilidade para concursos aula"], [], "Pergunte sempre: a ordem importa? (arranjo x combinação)."),
 "rlm-04": (["sistema métrico decimal unidades de medida concurso aula"], [], "Converta tudo para a mesma unidade antes de calcular."),
 "rlm-05": (["média aritmética e ponderada concurso aula", "interpretação de gráficos e tabelas concurso"], [], "Leia títulos e unidades dos gráficos antes dos números."),
 "rlm-06": (["sequências lógicas raciocínio lógico concurso", "sequência numérica e de letras raciocínio lógico aula"], [], "Procure diferença constante, razão, alternância ou padrão de letras."),
 "rlm-07": (["lógica proposicional para concursos aula", "negação de proposições equivalências lógicas concurso"], [], "Decore: ~(p→q) ≡ p ∧ ~q; p→q ≡ ~q→~p ≡ ~p ∨ q."),
 "rlm-08": (["raciocínio lógico verbal analogias concurso aula"], [], "Classificação de conceitos: identifique o critério que separa os grupos."),
 "rlm-09": (["problemas de raciocínio lógico matemático resolução questões concurso"], [], "Resolva muitas questões; anote o 'truque' de cada erro no caderno."),
 # ---------------- Noções de Administração Pública ----------------
 "nap-01": (["direitos e garantias fundamentais art 5 aula concurso", "princípios fundamentais constituição art 1 ao 4 aula"],
            [cf("CF/88 — Princípios fundamentais (arts. 1º a 4º)", 1, "arts. 1º a 4º"), cf("CF/88 — Direitos e deveres individuais e coletivos (art. 5º)", 5, "art. 5º"),
             cf("CF/88 — Direitos sociais (arts. 6º a 11)", 6, "arts. 6º a 11"), cf("CF/88 — Administração Pública (arts. 37 a 41)", 37, "arts. 37 a 41")], "Leia o art. 5º em partes; a FURB cobra literalidade."),
 "nap-02": (["princípios da administração pública LIMPE aula concurso", "regime jurídico administrativo supremacia indisponibilidade interesse público aula"],
            [cf("CF/88 — art. 37, caput (LIMPE)", 37, "art. 37"), rd("Lei 9.784/1999 — art. 2º (princípios)", L["9784"], "art. 2º", 2)], "Diferencie princípios expressos (art. 37) dos implícitos."),
 "nap-03": (["organização administrativa administração direta e indireta aula concurso", "autarquias fundações empresas públicas sociedades de economia mista aula"],
            [cf("CF/88 — art. 37, XIX e XX (criação de entidades)", 37, "art. 37, XIX e XX")], "Monte um quadro: criação, regime, personalidade de cada entidade."),
 "nap-04": (["atos administrativos aula completa concurso", "anulação revogação convalidação atos administrativos aula"],
            [rd("Lei 9.784/1999 — arts. 53 a 55 (anulação, revogação, convalidação)", L["9784"], "arts. 53 a 55", 53)], "Elementos: COMFORMOB (competência, finalidade, forma, motivo, objeto)."),
 "nap-05": (["lei 9784 processo administrativo aula concurso"], [rd("Lei 9.784/1999 — texto integral", L["9784"], "arts. 1º a 69")], "Faça a tabela de prazos da lei (5, 10, 30 dias; 5 anos)."),
 "nap-06": (["PPA LDO LOA orçamento público aula concurso", "princípios orçamentários aula concurso"],
            [cf("CF/88 — arts. 165 a 169 (orçamentos)", 165, "arts. 165 a 169")], "PPA = 4 anos; LDO = metas e prioridades; LOA = orçamento anual."),
 "nap-07": (["lei de acesso à informação aula concurso", "lei 12527 LAI resumo concurso"], [rd("Lei 12.527/2011 (LAI)", L["12527"], "arts. 3º, 8º, 10 a 15, 23 e 24")], "Prazos: 20+10 dias; recurso em 10 dias; sigilo 25/15/5 anos."),
 "nap-08": (["ética no serviço público aula concurso", "conflito de interesses integridade administração pública aula"], [], "Relacione ética com improbidade e com deveres do servidor (Lei 6.745/1985)."),
 "nap-09": (["lei de improbidade administrativa 14230 aula concurso"], [rd("Lei 8.429/1992 (com Lei 14.230/2021)", L["8429"], "arts. 1º, 9º a 12 e 23")], "Após 2021: só dolo; art. 11 é rol taxativo; prescrição 8 anos."),
 "nap-10": (["inteligência artificial no setor público governo digital aula", "transformação digital no serviço público concurso"], [], "Tema novo: foque em riscos (vieses, transparência, supervisão humana) e benefícios."),
 "nap-11": (["LGPD para concursos aula completa", "LGPD tratamento de dados pelo poder público aula"], [rd("Lei 13.709/2018 (LGPD)", L["13709"], "arts. 5º a 7º, 17 a 18 e 23 a 32")], "Capítulo IV (arts. 23 a 32) é o do poder público."),
 # ---------------- Legislação Ambiental (ANA) ----------------
 "lea-01": (["artigo 225 constituição meio ambiente aula concurso"], [cf("CF/88 — art. 225 (Do Meio Ambiente)", 225, "art. 225")], "Leia o art. 225 inteiro três vezes; cai literal."),
 "lea-02": (["lei complementar 140 2011 aula competências ambientais"], [rd("LC 140/2011", L["lc140"], "arts. 1º a 17")], "Foque nos arts. 7º a 9º (competências) e 13 a 17 (licenciamento e fiscalização)."),
 "lea-03": (["lei 6938 política nacional do meio ambiente aula concurso", "SISNAMA estrutura aula concurso"], [rd("Lei 6.938/1981 (PNMA)", L["6938"], "arts. 2º a 10")], "Decore a estrutura do SISNAMA e os instrumentos do art. 9º."),
 "lea-04": (["código estadual do meio ambiente santa catarina", "lei 14675 santa catarina", "código ambiental de santa catarina aula"], [rd("Lei estadual 14.675/2009 — Código Estadual do Meio Ambiente (só Títulos I e II)", L["sc14675"], "Títulos I e II")], "O edital pede só os Títulos I e II: princípios, objetivos e instrumentos da política estadual."),
 "lea-05": (["IMA instituto do meio ambiente santa catarina concurso lei 17354", "lei 17354 2017 IMA santa catarina"], [rd("Lei estadual 17.354/2017 — criação do IMA", L["sc17354"], "texto integral")], "Lei curta: leia toda (natureza autárquica, finalidade, competências)."),
 # ---------------- Conhecimentos Específicos ----------------
 "ce-01": (["direito constitucional para concursos do zero aula", "aplicabilidade das normas constitucionais eficácia plena contida limitada aula", "organização do estado constituição aula concurso"],
           [cf("CF/88 — Princípios fundamentais (arts. 1º a 4º)", 1, "arts. 1º a 4º"), cf("CF/88 — Direitos e garantias (arts. 5º a 17)", 5, "arts. 5º a 17"),
            cf("CF/88 — Organização do Estado (arts. 18 a 43)", 18, "arts. 18 a 43"), cf("CF/88 — Organização dos Poderes e funções essenciais (arts. 44 a 135)", 44, "arts. 44 a 135"),
            cf("CF/88 — Ordem econômica e política urbana (arts. 170 a 183)", 170, "arts. 170 a 183"), cf("CF/88 — Seguridade social (arts. 194 a 204)", 194, "arts. 194 a 204")],
           "Tópico extenso: comece pela aplicabilidade e direitos fundamentais; poderes e ordem social nas sessões seguintes."),
 "ce-02": (["direito administrativo conceito fontes regime jurídico aula concurso", "princípios do direito administrativo aula concurso"], [cf("CF/88 — art. 37", 37, "art. 37")], "Fontes: lei, doutrina, jurisprudência, costumes."),
 "ce-03": (["organização administrativa centralização descentralização desconcentração aula"], [cf("CF/88 — art. 37, XIX e XX", 37, "art. 37, XIX e XX")], "Descentralização cria pessoa; desconcentração cria órgão."),
 "ce-04": (["terceiro setor OS OSCIP organizações sociais aula concurso", "lei 13019 marco regulatório organizações da sociedade civil aula"],
           [rd("Lei 9.637/1998 (Organizações Sociais)", L["9637"], "arts. 1º a 7º"), rd("Lei 9.790/1999 (OSCIP)", L["9790"], "arts. 1º a 10"), rd("Lei 13.019/2014 (MROSC)", L["13019"], "arts. 1º, 2º, 16, 17 e 29")],
           "OS = contrato de gestão; OSCIP = termo de parceria; MROSC = termo de colaboração/fomento e acordo de cooperação."),
 "ce-05": (["atos administrativos aula completa concurso", "atributos do ato administrativo aula"], [rd("Lei 9.784/1999 — arts. 50 e 53 a 55", L["9784"], "arts. 50, 53 a 55", 50)], "Atributos: PATI (presunção, autoexecutoriedade, tipicidade, imperatividade)."),
 "ce-06": (["agentes públicos cargos empregos funções aula concurso", "estatuto dos servidores santa catarina lei 6745 aula", "processo administrativo disciplinar aula concurso"],
           [cf("CF/88 — arts. 37 a 41 (servidores)", 37, "arts. 37 a 41"), rd("Lei estadual 6.745/1985 — Estatuto dos Servidores de SC", L["sc6745"], "provimento, vacância, direitos, deveres e processo disciplinar")],
           "Você já vive o estatuto: use casos do seu setor para fixar provimento, vacância e estabilidade."),
 "ce-07": (["poderes administrativos abuso de poder aula concurso"], [], "Poderes: vinculado, discricionário, hierárquico, disciplinar, regulamentar e de polícia."),
 "ce-08": (["controle da administração pública aula concurso"], [cf("CF/88 — arts. 70 a 75 (controle externo)", 70, "arts. 70 a 75")], "Classifique: interno/externo, prévio/concomitante/posterior, legalidade/mérito."),
 "ce-09": (["responsabilidade civil do estado aula concurso"], [cf("CF/88 — art. 37, §6º", 37, "art. 37, §6º")], "Teoria do risco administrativo; omissão → em regra subjetiva (atenção à jurisprudência)."),
 "ce-10": (["serviços públicos conceito princípios concessão permissão aula concurso"], [cf("CF/88 — art. 175", 175, "art. 175")], "Delegação: concessão (contrato, licitação) x permissão x autorização."),
 "ce-11": (["LINDB lei de introdução às normas do direito brasileiro aula concurso"], [rd("Decreto-Lei 4.657/1942 (LINDB)", L["lindb"], "arts. 1º a 6º e 20 a 30")], "Arts. 20 a 30 (incluídos em 2018) tratam de decisões na Administração."),
 "ce-12": (["lei de improbidade administrativa 14230 aula concurso"], [rd("Lei 8.429/1992 (com Lei 14.230/2021)", L["8429"], "arts. 1º, 9º a 12, 17 e 23")], "Atenção à redação nova (2021): materiais antigos estão desatualizados."),
 "ce-13": (["lei de acesso à informação aula concurso", "lei 12527 LAI resumo concurso"], [rd("Lei 12.527/2011 (LAI)", L["12527"], "texto integral")], "Transparência ativa (art. 8º) x passiva (pedidos, arts. 10 a 14)."),
 "ce-14": (["LGPD para concursos aula completa"], [rd("Lei 13.709/2018 (LGPD)", L["13709"], "arts. 1º a 18 e 23 a 32")], "Princípios (art. 6º) e bases legais (art. 7º) são os mais cobrados."),
 "ce-15": (["lei anticorrupção 12846 aula concurso"], [rd("Lei 12.846/2013 (Lei Anticorrupção)", L["12846"], "arts. 1º a 7º e 16 a 17")], "Responsabilidade objetiva da pessoa jurídica; acordo de leniência (art. 16)."),
 "ce-16": (["lei 9784 processo administrativo aula concurso"], [rd("Lei 9.784/1999 — texto integral", L["9784"], "arts. 1º a 69")], "Leia a lei inteira uma vez e depois só os prazos e o capítulo de recursos (arts. 56 a 65)."),
 "ce-17": (["lei complementar 741 2019 santa catarina estrutura administrativa", "organização administrativa santa catarina lc 741 concurso"], [rd("LC estadual 741/2019 — estrutura da Administração de SC", L["sc741"], "disposições gerais e estrutura")], "Foque na estrutura (secretarias, entidades vinculadas como o IMA)."),
 "ce-18": (["AFO orçamento público conceitos princípios orçamentários aula concurso"], [rd("Lei 4.320/1964 — art. 2º", L["4320"], "art. 2º", 2)], "Princípios: unidade, universalidade, anualidade, exclusividade, equilíbrio..."),
 "ce-19": (["PPA LDO LOA orçamento público aula concurso"], [cf("CF/88 — art. 165", 165, "art. 165")], "Prazos de envio/devolução dos projetos (ADCT art. 35, §2º) caem com frequência."),
 "ce-20": (["créditos adicionais AFO aula concurso", "créditos suplementares especiais extraordinários"], [rd("Lei 4.320/1964 — arts. 40 a 46", L["4320"], "arts. 40 a 46", 40), cf("CF/88 — arts. 166 e 167", 166, "arts. 166 e 167")], "Fontes para créditos: superávit financeiro, excesso de arrecadação, anulação, operações de crédito (art. 43)."),
 "ce-21": (["classificação da receita e despesa pública categorias econômicas aula"], [rd("Lei 4.320/1964 — arts. 11 a 13", L["4320"], "arts. 11 a 13", 11)], "Receitas/despesas correntes x de capital."),
 "ce-22": (["estágios da despesa pública AFO aula", "empenho liquidação pagamento aula concurso", "estágios da receita pública aula concurso"], [rd("Lei 4.320/1964 — arts. 35 a 39 e 58 a 70", L["4320"], "arts. 35-39 e 58-70", 58)], "Despesa: empenho → liquidação → pagamento; restos a pagar processados x não processados."),
 "ce-23": (["lei de responsabilidade fiscal aula concurso"], [rd("LC 101/2000 (LRF)", L["lrf"], "arts. 1º, 4º, 5º, 14 a 23 e 48 a 59")], "Renúncia (art. 14), despesa obrigatória continuada (art. 17), pessoal (arts. 18 a 23)."),
 "ce-24": (["lei de responsabilidade fiscal despesa com pessoal limites aula", "lei 4320 para concursos aula"],
           [cf("CF/88 — arts. 165 a 169", 165, "arts. 165 a 169"), rd("Lei 4.320/1964", L["4320"], "texto integral"), rd("LC 101/2000 (LRF) — arts. 18 a 23", L["lrf"], "arts. 18 a 23", 18)], "Limites: 50% União, 60% Estados (Executivo 49%); alerta 90%, prudencial 95%."),
 "ce-25": (["lei 14133 licitações aula completa concurso"], [rd("Lei 14.133/2021 — arts. 1º a 10", L["14133"], "arts. 1º a 10")], "Princípios do art. 5º e definições do art. 6º."),
 "ce-26": (["lei 14133 modalidades de licitação aula", "contratação direta dispensa inexigibilidade lei 14133 aula"],
           [rd("Lei 14.133/2021 — arts. 17 a 28 (fases e modalidades)", L["14133"], "arts. 17 a 28", 17), rd("Lei 14.133/2021 — arts. 72 a 81 (contratação direta e auxiliares)", L["14133"], "arts. 72 a 81", 72)],
           "Ordem das fases (art. 17) e diferenças entre dispensa (art. 75) e inexigibilidade (art. 74)."),
 "ce-27": (["contratos administrativos lei 14133 aula concurso"], [rd("Lei 14.133/2021 — arts. 89 a 154 (contratos)", L["14133"], "arts. 89 a 154", 89)], "Duração (arts. 105 a 114), alterações (art. 124 e 125), extinção (art. 137)."),
 "ce-28": (["sanções lei 14133 infrações administrativas aula", "PNCP portal nacional de contratações públicas"], [rd("Lei 14.133/2021 — arts. 155 a 174", L["14133"], "arts. 155 a 174", 155)], "Sanções: advertência, multa, impedimento (até 3 anos), inidoneidade (3 a 6 anos)."),
 "ce-29": (["crimes em licitações e contratos código penal 337 aula"], [rd("Código Penal — arts. 337-E a 337-P", L["cp"], "arts. 337-E a 337-P")], "A Lei 14.133 levou os crimes para o Código Penal."),
 "ce-30": (["rotinas administrativas para concursos aula", "gestão de documentos arquivologia concurso aula"], [], "Item genérico do edital: relacione com redação oficial, documentos e atendimento."),
 "ce-31": (["relações humanas no trabalho concurso aula", "ética no serviço público aula concurso"], [], "Use sua experiência de coordenação: comunicação, conflito, trabalho em equipe."),
}

CHANNELS = [
    "Estratégia Concursos", "Gran Cursos Online", "Gran Jurídico", "Gran Concursos", "Direção Concursos", "Qconcursos", "AlfaCon",
    "PHD Concursos", "Prof. Herbert Almeida", "Esquadrão de Elite", "Prof. Álvaro Ferreira", "Português com Letícia", "Professora Pamba",
    "Professor Noslen", "Me Julga", "Fórmula da Aprovação", "Prof. Marcos Rafael", "Focus Concursos", "Nova Concursos", "Casa do Concurseiro",
    "Estratégia Carreira Jurídica", "Estratégia Vestibulares", "Profe Nathi", "Equaciona", "Matemática Rio", "Professor Ferretto",
    "Brunno Lima", "Prof. Guilherme Neves", "Gran Questões", "Estratégia OAB", "Damásio", "Aprova Concursos", "Prof. Renato Oliveira",
    "Monster Concursos", "IMP Concursos", "Ricardo Alexandre", "Profa. Flávia Rita", "Professor Rodrigo Rennó", "Gran Cursos Online - Concursos Públicos",
]
RECENT_TOPICS = {"nap-09", "ce-12", "ce-25", "ce-26", "ce-27", "ce-28", "ce-29", "nap-10", "nap-11", "ce-14", "lea-04", "ce-17"}

def years(pub):
    m = re.search(r"há (\d+) ano", pub)
    return int(m.group(1)) if m else 0

def trusted(ch):
    c = ch.lower()
    return any(t.lower() in c for t in CHANNELS)

def search(q):
    for attempt in range(3):
        out = subprocess.run([sys.executable, "-I", str(root / "scripts" / "yt_search.py"), str(cache), q], capture_output=True, text=True, timeout=60)
        try:
            res = json.loads(out.stdout or "[]")
        except json.JSONDecodeError:
            res = []
        if res:
            return res
        # resposta sem resultados (bloqueio momentâneo): apaga o cache e tenta de novo
        import hashlib
        (cache / (hashlib.md5(q.encode()).hexdigest() + ".html")).unlink(missing_ok=True)
        time.sleep(2 + attempt * 3)
    return []

BIG = ["Estratégia", "Gran ", "Gran Cursos", "Gran Jurídico", "AlfaCon", "Qconcursos", "Direção Concursos", "Nova Concursos", "Focus Concursos", "PHD Concursos", "Herbert Almeida", "Monster Concursos", "Aprova Concursos"]

def score(v, first):
    mins = v["seconds"] / 60
    s = v["views"] ** 0.5
    if any(b.lower() in v["channel"].lower() for b in BIG): s *= 1.6
    if first:  # aula principal: completa, mas assistível
        s *= 1.5 if 20 <= mins <= 120 else 0.6
    else:      # complementar: revisão mais curta
        s *= 1.3 if mins <= 45 else 0.8
    return s

def embeddable(vid):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "15",
                        f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True)
    return r.stdout.strip() == "200"

guides = {}
edital = json.loads((root / "data" / "edital.json").read_text())
roots = [t for t in edital["topics"] if t["parentId"] is None]
missing = [t["id"] for t in roots if t["id"] not in G]
if missing:
    raise SystemExit(f"Tópicos sem roteiro: {missing}")
for t in roots:
    queries, readings, tip = G[t["id"]]
    vids = []
    used = set()
    for qi, q in enumerate(queries):
        cands = [v for v in search(q) if v.get("id") and trusted(v["channel"]) and 6 * 60 <= v["seconds"] <= 150 * 60 and v["id"] not in used]
        if t["id"] in RECENT_TOPICS:
            cands = [v for v in cands if years(v["published"]) <= 4]
        # aula com boa audiência e de tamanho razoável primeiro
        cands.sort(key=lambda v: -score(v, qi == 0))
        for v in cands[:6]:
            if embeddable(v["id"]):
                vids.append({"id": v["id"], "title": v["title"], "channel": v["channel"], "minutes": round(v["seconds"] / 60), "query": q})
                used.add(v["id"])
                break
        time.sleep(0.6)
    guides[t["id"]] = {"readings": readings, "videos": vids, "tip": tip}
    print(f"{t['id']:7} vídeos={len(vids)} leituras={len(readings)}", flush=True)

out = {"version": 1, "generatedAt": time.strftime("%Y-%m-%d"),
       "notice": "Vídeos selecionados automaticamente de canais de cursos/professores reconhecidos e verificados como incorporáveis; leituras apontam para Planalto/ALESC.",
       "guides": guides}
(root / "data" / "guides.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", sum(len(g["videos"]) for g in guides.values()), "vídeos")
