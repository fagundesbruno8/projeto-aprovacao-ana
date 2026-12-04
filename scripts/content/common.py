"""Helpers do conteúdo pronto por tópico (teoria + questões). Tudo entra como rascunho/pendente."""
PL = "https://www.planalto.gov.br/ccivil_03/"
URL = {
    "cf": PL + "constituicao/constituicao.htm", "9784": PL + "leis/l9784.htm", "12527": PL + "_ato2011-2014/2011/lei/l12527.htm",
    "13709": PL + "_ato2015-2018/2018/lei/l13709.htm", "8429": PL + "leis/l8429.htm", "12846": PL + "_ato2011-2014/2013/lei/l12846.htm",
    "4320": PL + "leis/l4320.htm", "lrf": PL + "leis/lcp/lcp101.htm", "14133": PL + "_ato2019-2022/2021/lei/l14133.htm",
    "9637": PL + "leis/l9637.htm", "9790": PL + "leis/l9790.htm", "13019": PL + "_ato2011-2014/2014/lei/l13019.htm",
    "lindb": PL + "decreto-lei/del4657compilado.htm", "cp": PL + "decreto-lei/del2848compilado.htm", "6938": PL + "leis/l6938.htm",
    "lc140": PL + "leis/lcp/lcp140.htm", "sc14675": "https://leis.alesc.sc.gov.br/html/2009/14675_2009_lei.html",
    "sc17354": "https://leis.alesc.sc.gov.br/html/2017/17354_2017_lei.html", "sc6745": "https://leis.alesc.sc.gov.br/html/1985/6745_1985_lei.html",
    "sc741": "https://leis.alesc.sc.gov.br/html/2019/741_2019_lei_complementar.html",
    "edital": "https://anexos-r2.selecao.net.br/uploads/342/concursos/584/anexos/6e92d322-854e-4590-8338-b953838877ff.pdf",
}
TOPICS = []

def r(src, loc):
    return {"url": URL[src], "locator": loc}

def Q(stem, opts, correct, expl, distr, ref=None, diff=2):
    assert len(opts) == 5 and len(set(opts)) == 5, stem
    assert len(distr) == 4 and 0 <= correct <= 4, stem
    return {"stem": stem, "options": opts, "correctOption": correct, "explanation": expl, "distractors": distr, "ref": ref, "difficulty": diff}

def T(topic, title, body, refs, questions):
    assert len(questions) >= 4, topic
    TOPICS.append({"topic": topic, "title": title, "body": body.strip(), "refs": refs, "questions": questions})
