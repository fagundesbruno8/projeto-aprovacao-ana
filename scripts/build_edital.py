"""Gera data/edital.json a partir do texto extraído (pdftotext -layout) do edital consolidado.

Cada tópico é recortado literalmente do Anexo V por marcadores sequenciais; o script
falha se algum marcador não for encontrado. Página = rodapé "Página N de 71" do PDF.
Uso: python3 -I scripts/build_edital.py <projeto>
"""
import hashlib, json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
src = root / "sources"
EDITAL_PDF = "2026-11-04_edital-001-2026_consolidado-errata.pdf"
ERRATA_PDF = "2026-11-12_errata-01.pdf"
IMPUG_PDF = "2026-11-12_resposta-impugnacoes.pdf"
ISENC_PDF = "2026-11-30_resultado-isencoes.pdf"
BASE = "https://anexos-r2.selecao.net.br/uploads/342/concursos/584/anexos/"

def sha(p): return hashlib.sha256((src / p).read_bytes()).hexdigest()

lines = (src / EDITAL_PDF.replace(".pdf", ".txt")).read_text(encoding="utf-8").splitlines()
# texto corrido do Anexo V com mapa offset -> página
buf, pages, page = [], [], None
start = next(i for i, l in enumerate(lines) if l.strip() == "ANEXO V")
footer = re.compile(r"UNIVERSIDADE REGIONAL DE BLUMENAU\s+Página (\d+) de 71")
# página inicial = rodapé anterior + 1
prev = [int(m.group(1)) for l in lines[:start] if (m := footer.search(l))]
page = prev[-1] + 1
for l in lines[start:]:
    m = footer.search(l)
    if m:
        page = int(m.group(1)) + 1
        continue
    if re.match(r"^\s*\d{3}\s*$", l) or "Documento assinado" in l:
        continue
    t = l.strip()
    if not t:
        continue
    seg = t + " "
    buf.append(seg); pages.extend([page] * len(seg))
text = "".join(buf)
def page_at(off): return pages[off]

SUBJECTS = [
    {"id": "lp", "name": "Língua Portuguesa", "module": "CG", "officialQuestions": 6},
    {"id": "rlm", "name": "Raciocínio Lógico-Matemático", "module": "CG", "officialQuestions": 6},
    {"id": "nap", "name": "Noções de Administração Pública", "module": "CG", "officialQuestions": 6},
    {"id": "lea", "name": "Legislação Ambiental Aplicada (ANA)", "module": "CE", "officialQuestions": 6},
    {"id": "ce", "name": "Conhecimentos Específicos — Analista Administrativo", "module": "CE", "officialQuestions": 36},
]

# (subject, anchor que abre o bloco, [(título, marcador)], marcador final)
BLOCKS = [
    ("lp", "LÍNGUA PORTUGUESA (para todos os cargos)", [
        ("Compreensão, interpretação e gêneros textuais", "Compreensão, interpretação e gêneros textuais:"),
        ("Funções e figuras de linguagem", "Funções da linguagem e figuras de linguagem:"),
        ("Coesão e coerência textual", "Coesão e coerência textual:"),
        ("Ortografia e acentuação", "Ortografia e acentuação:"),
        ("Morfologia", "Morfologia:"),
        ("Sintaxe", "Sintaxe:"),
        ("Semântica", "Semântica:"),
        ("Reescrita textual", "Reescrita textual:"),
        ("Variação linguística", "Variação linguística:"),
    ], "RACIOCÍNIO LÓGICO-MATEMÁTICO (para todos os cargos)"),
    ("rlm", "RACIOCÍNIO LÓGICO-MATEMÁTICO (para todos os cargos)", [
        ("Estruturas lógicas e dedução", "Estruturas lógicas e dedução:"),
        ("Tipos de raciocínio e resolução matemática", "Tipos de raciocínio e resolução matemática:"),
        ("Contagem, probabilidade e combinatória", "Contagem, probabilidade e análise combinatória:"),
        ("Sistema métrico", "Sistema métrico:"),
        ("Gráficos, tabelas e médias", "Gráficos, tabelas e médias:"),
        ("Sequências, padrões e regularidades", "Sequências, padrões e regularidades:"),
        ("Lógica proposicional e argumentação", "Lógica proposicional e argumentação:"),
        ("Formação e classificação de conceitos", "Formação e classificação de conceitos:"),
        ("Resolução de problemas", "Resolução de problemas:"),
    ], "NOÇÕES DE ADMINISTRAÇÃO PÚBLICA (para todos os cargos)"),
    ("nap", "NOÇÕES DE ADMINISTRAÇÃO PÚBLICA (para todos os cargos)", [
        ("CF/88: princípios, direitos e Administração Pública", "Constituição da República Federativa do Brasil de 1988:"),
        ("Administração Pública: conceitos e princípios", "Administração Pública: conceitos, fundamentos"),
        ("Organização administrativa", "Organização administrativa:"),
        ("Atos administrativos", "Atos administrativos:"),
        ("Processo administrativo (Lei 9.784/1999)", "Processo administrativo:"),
        ("Orçamento público: PPA, LDO e LOA", "Orçamento público:"),
        ("Transparência e acesso à informação (Lei 12.527/2011)", "Transparência e acesso à informação"),
        ("Ética e integridade no setor público", "Ética, moral e integridade"),
        ("Improbidade administrativa (Lei 8.429/1992)", "Improbidade administrativa:"),
        ("IA, automação e transformação digital", "Inteligência Artificial, automação"),
        ("Proteção de dados no setor público (LGPD)", "Proteção de dados pessoais no setor público:"),
    ], "CONHECIMENTOS ESPECÍFICOS"),
    ("lea", "LEGISLAÇÃO AMBIENTAL APLICADA – Analista de Controle Administrativo (ANA)", [
        ("CF/88 — Do Meio Ambiente (art. 225)", "Legislação ambiental federal:"),
        ("LC 140/2011 — competências ambientais", "Lei Complementar n.º 140/2011"),
        ("Lei 6.938/1981 — PNMA e SISNAMA", "Lei n.º 6.938/1981"),
        ("Lei estadual 14.675/2009 — Código Ambiental de SC (Títulos I e II)", "Legislação ambiental estadual:"),
        ("Lei estadual 17.354/2017 — criação do IMA", "Lei n.º 17.354/2017"),
    ], "ANALISTA DE INFORMÁTICA"),
    ("ce", "ANALISTA ADMINISTRATIVO", [
        ("Direito Constitucional", "Direito Constitucional:"),
        ("Direito Administrativo: conceitos, fontes e princípios", "Direito Administrativo: Estado, governo"),
        ("Organização administrativa", "Organização administrativa:"),
        ("Terceiro setor (Leis 9.637, 9.790 e 13.019)", "Entidades paraestatais"),
        ("Atos administrativos", "Atos administrativos:"),
        ("Agentes públicos e Lei estadual 6.745/1985", "Agentes públicos:"),
        ("Poderes administrativos e abuso de poder", "Poderes administrativos"),
        ("Controle da Administração Pública", "Controle da Administração Pública"),
        ("Responsabilidade civil do Estado", "Responsabilidade civil do Estado"),
        ("Serviços públicos", "Serviços públicos:"),
        ("LINDB (Decreto-Lei 4.657/1942)", "Lei de Introdução às Normas"),
        ("Improbidade administrativa (Lei 8.429/1992)", "Improbidade Administrativa (Lei"),
        ("Acesso à Informação (Lei 12.527/2011)", "Acesso à Informação (Lei"),
        ("LGPD (Lei 13.709/2018)", "Lei Geral de Proteção de Dados Pessoais (Lei"),
        ("Lei Anticorrupção (Lei 12.846/2013)", "Lei Anticorrupção"),
        ("Processo Administrativo (Lei 9.784/1999)", "Processo Administrativo (Lei"),
        ("Organização administrativa estadual (LC 741/2019)", "Organização administrativa estadual"),
        ("AFO: conceitos, funções e princípios orçamentários", "Administração Financeira e Orçamentária:"),
        ("Planejamento orçamentário: PPA, LDO e LOA", "Planejamento orçamentário:"),
        ("Créditos adicionais, emendas, metas e riscos fiscais", "Créditos adicionais"),
        ("Classificações orçamentárias", "Classificações orçamentárias:"),
        ("Ciclo e execução orçamentária e financeira", "Ciclo e execução orçamentária"),
        ("Responsabilidade fiscal", "Responsabilidade fiscal:"),
        ("CF arts. 165–169, Lei 4.320/1964 e LRF (LC 101/2000)", "Constituição Federal, arts. 165"),
        ("Lei 14.133/2021: aplicação, princípios, definições e agentes", "Licitações e Contratos Administrativos:"),
        ("Licitações: fases, contratação direta e instrumentos auxiliares", "Licitações: fases"),
        ("Contratos administrativos", "Contratos administrativos:"),
        ("Infrações, sanções, recursos, controle e PNCP", "Infrações, sanções"),
        ("Crimes em licitações e contratos", "Crimes em licitações"),
        ("Conhecimentos pertinentes à área de atuação", "Conhecimentos pertinentes"),
        ("Relações humanas e ética profissional no serviço público", "Relações humanas no trabalho"),
    ], "ADMINISTRADOR"),
]

def find(marker, frm):
    i = text.find(marker, frm)
    if i < 0:
        raise SystemExit(f"Marcador não encontrado: {marker!r} a partir de {frm}")
    return i

def sentences(s):
    parts = re.split(r"(?<=[.;])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ])", s.strip())
    return [p.strip() for p in parts if p.strip()]

topics = []
for sid, anchor, items, end in BLOCKS:
    a = find(anchor, 0) + len(anchor)
    e = find(end, a)
    offs = []
    pos = a
    for title, mk in items:
        i = find(mk, pos); offs.append((title, i)); pos = i + len(mk)
    for n, (title, i) in enumerate(offs):
        j = offs[n + 1][1] if n + 1 < len(offs) else e
        body = re.sub(r"\s+", " ", text[i:j]).strip()
        p1, p2 = page_at(i), page_at(j - 1)
        tid = f"{sid}-{n + 1:02d}"
        topics.append({"id": tid, "subjectId": sid, "parentId": None, "order": n + 1, "title": title,
                       "officialText": body, "sourceId": "edital-001-2026-consolidado",
                       "page": p1 if p1 == p2 else f"{p1}-{p2}", "locator": f"Anexo V, p. {p1 if p1 == p2 else f'{p1}-{p2}'}",
                       "status": "validated"})
        # subtópicos: frases do texto oficial (somente quando há mais de uma)
        subs = sentences(re.sub(r"^[^:]{0,80}:\s*", "", body, count=1)) if ":" in body[:90] else sentences(body)
        if len(subs) > 1:
            for k, s in enumerate(subs):
                topics.append({"id": f"{tid}-{k + 1:02d}", "subjectId": sid, "parentId": tid, "order": k + 1,
                               "title": s[:90] + ("…" if len(s) > 90 else ""), "officialText": s,
                               "sourceId": "edital-001-2026-consolidado", "page": topics[-1 - k]["page"] if False else (p1 if p1 == p2 else f"{p1}-{p2}"),
                               "locator": f"Anexo V, p. {p1 if p1 == p2 else f'{p1}-{p2}'}", "status": "validated"})

checked = "2026-12-03"
sources = [
    {"id": "edital-001-2026-consolidado", "url": BASE + "6e92d322-854e-4590-8338-b953838877ff.pdf",
     "title": "Edital n.º 001/2026 — Concurso Público IMA/SC (consolidado com Errata n.º 01)", "version": "consolidado c/ errata n.º 01",
     "publishedAt": "2026-11-04", "checkedAt": checked, "hash": "sha256:" + sha(EDITAL_PDF), "file": "sources/" + EDITAL_PDF,
     "pages": 71, "status": "validated"},
    {"id": "errata-01", "url": BASE + "b7e09599-23d2-4f39-9239-387a37b6afa3.pdf", "title": "Errata n.º 01",
     "version": "01", "publishedAt": "2026-11-12", "checkedAt": checked, "hash": "sha256:" + sha(ERRATA_PDF),
     "file": "sources/" + ERRATA_PDF, "pages": 10, "status": "validated"},
    {"id": "resposta-impugnacoes", "url": BASE + "daaf7540-9acb-4939-a9e5-9ec42dc4ee90.pdf",
     "title": "Resposta às solicitações de impugnação do edital", "version": "única", "publishedAt": "2026-11-12",
     "checkedAt": checked, "hash": "sha256:" + sha(IMPUG_PDF), "file": "sources/" + IMPUG_PDF, "pages": 5, "status": "validated"},
    {"id": "resultado-isencoes", "url": BASE + "13ab7ed3-d0ba-49ca-b284-a9a89454f8a3.pdf",
     "title": "Resultado das solicitações de isenção da taxa de inscrição", "version": "única", "publishedAt": "2026-11-30",
     "checkedAt": checked, "hash": "sha256:" + sha(ISENC_PDF), "file": "sources/" + ISENC_PDF, "pages": 96, "status": "validated",
     "distributed": False},
]

edital = {
    "schemaVersion": 1,
    "editalVersion": "001/2026 consolidado + errata 01 (12/11/2026)",
    "checkedAt": checked,
    "validation": {
        "status": "validated",
        "notes": [
            "Matriz da prova (item 7.1, p. 12) não foi alterada pela Errata n.º 01 nem pelas respostas às impugnações.",
            "Anexo V (conteúdo programático) não foi alterado pela Errata n.º 01.",
            "Divergência redacional sem efeito prático: o edital consolidado (Anexo II) traz 'Conclusão de Curso Superior em qualquer área. [errata n.º 01]', enquanto o 'Leia-se' da Errata n.º 01 (p. 9) traz 'Conclusão de Curso Superior.'. Ambos admitem graduação em Gestão Pública.",
        ],
    },
    "official": {
        "orgao": "Instituto do Meio Ambiente do Estado de Santa Catarina (IMA)",
        "banca": "FURB",
        "cargo": "Analista Administrativo",
        "grupoOcupacional": "Analista de Controle Administrativo (ANA)",
        "subsidio": 12300.00,
        "lotacao": "Florianópolis/São José",
        "vagas": "1+CR (ampla) / CR (PcD)",
        "requisito": "Conclusão de curso superior (em qualquer área)",
        "refs": {"vagas": "Anexo II (p. 31) e Errata n.º 01, item 5 (p. 9)", "subsidio": "Anexo II / Errata n.º 01 (p. 8)"},
        "exam": {"date": "2027-02-14", "durationMinutes": 240, "opens": "13:15", "gatesClose": "14:00", "starts": "14:15",
                  "earliestExit": "16:15", "ends": "18:15", "ref": "item 7.7, p. 12", "city": "Florianópolis/SC (preferencialmente) — item 7.5",
                  "locationsPublishedAt": "2027-02-04"},
        "matrix": {"totalQuestions": 60, "optionsPerQuestion": 5, "pointsPerQuestion": 1.0, "ref": "item 7.1, p. 12",
                    "blocks": [{"subjectId": s["id"], "questions": s["officialQuestions"], "module": s["module"]} for s in SUBJECTS]},
        "minimums": [{"module": "CG", "label": "Conhecimentos Gerais", "subjectIds": ["lp", "rlm", "nap"], "minRatio": 0.5, "ref": "item 7.3.1 a, p. 12"},
                      {"module": "CE", "label": "Conhecimentos Específicos", "subjectIds": ["lea", "ce"], "minRatio": 0.5, "ref": "item 7.3.1 b, p. 12"}],
        "annulledRule": "Questão anulada é considerada respondida corretamente por todos os candidatos (item 17.7).",
        "tieBreak": ["Conhecimentos Específicos", "Legislação Ambiental Aplicada", "Noções de Administração Pública", "Língua Portuguesa", "Raciocínio Lógico-Matemático", "função de jurado", "maior idade"],
        "finalScore": "NF = NPO + NPT (0 a 66) — item 16.1",
        "titles": {
            "ref": "item 14, p. 18-20 (com Errata n.º 01)", "submission": {"from": "2027-02-18T08:00", "to": "2027-02-24T23:59"},
            "max": 6.0,
            "items": [{"title": "Doutorado", "value": 1.8, "max": 1.8}, {"title": "Mestrado", "value": 1.2, "max": 1.2},
                      {"title": "Pós-graduação (especialização ≥ 360 h)", "value": 0.6, "max": 0.6},
                      {"title": "Experiência profissional de nível superior na área de formação do cargo", "value": 0.6, "per": "ano completo", "max": 2.4}],
            "areasANA": "Ciências Sociais Aplicadas; Ciências Exatas e da Terra; Ciência da Computação; Tecnologia da Informação; Administração Pública; Gestão Pública; Gestão Ambiental; Sustentabilidade.",
            "condition": "Título deve estar nas áreas do grupo ANA E ter relação direta com as atribuições do cargo (Anexo III). Experiência deve demonstrar relação com as atribuições e ser de nível superior (item 14.3.2, Errata n.º 01).",
        },
        "timeline": [
            {"date": "2026-12-14", "event": "Último dia de inscrições (13/11 a 14/12/2026)"},
            {"date": "2026-12-15", "event": "Último dia para pagamento da taxa de inscrição"},
            {"date": "2027-01-20", "event": "Publicação das inscrições deferidas"},
            {"date": "2027-02-03", "event": "Homologação das inscrições"},
            {"date": "2027-02-04", "event": "Publicação dos locais e salas da prova"},
            {"date": "2027-02-14", "event": "Prova objetiva (portões 13h15–14h; prova 14h15–18h15)"},
            {"date": "2027-02-15", "event": "Gabarito preliminar e caderno de questões"},
            {"date": "2027-02-16", "event": "Recursos contra o gabarito (16 e 17/02)"},
            {"date": "2027-02-18", "event": "Início do envio da Prova de Títulos (até 24/02, 23h59)"},
            {"date": "2027-03-01", "event": "Gabarito oficial e resultado da prova objetiva"},
            {"date": "2027-03-10", "event": "Resultado preliminar da prova de títulos"},
            {"date": "2027-03-18", "event": "Resultado preliminar do concurso"},
            {"date": "2027-03-26", "event": "Resultado final"},
        ],
        "timelineRef": "Anexo I, p. 30",
    },
    "subjects": [{**s, "officialWeight": s["officialQuestions"] / 60} for s in SUBJECTS],
    "topics": topics,
    "sources": sources,
}
out = root / "data" / "edital.json"
out.write_text(json.dumps(edital, ensure_ascii=False, indent=1), encoding="utf-8")
lvl1 = [t for t in topics if t["parentId"] is None]
print(f"{len(lvl1)} tópicos, {len(topics) - len(lvl1)} subtópicos ->", out)
for s in SUBJECTS:
    print(s["id"], sum(1 for t in lvl1 if t["subjectId"] == s["id"]))
