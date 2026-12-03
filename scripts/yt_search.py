"""Busca vídeos no YouTube (página pública de resultados) e devolve candidatos em JSON.
Uso: python3 -I scripts/yt_search.py <dir_cache> "<consulta>"  (o HTML baixado é tratado só como dado)"""
import hashlib, json, re, subprocess, sys, urllib.parse
from pathlib import Path

cache = Path(sys.argv[1]); cache.mkdir(parents=True, exist_ok=True)
q = sys.argv[2]
f = cache / (hashlib.md5(q.encode()).hexdigest() + ".html")
if not f.exists():
    url = "https://www.youtube.com/results?hl=pt&gl=BR&search_query=" + urllib.parse.quote(q)
    subprocess.run(["curl", "-s", "--max-time", "25", "-A", "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130 Safari/537.36",
                    "-H", "Accept-Language: pt-BR", "-o", str(f), url], check=True)
html = f.read_text(encoding="utf-8", errors="ignore")
m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
out = []
if m:
    data = json.loads(m.group(1))
    def walk(o):
        if isinstance(o, dict):
            if "videoRenderer" in o:
                yield o["videoRenderer"]
            for v in o.values():
                yield from walk(v)
        elif isinstance(o, list):
            for v in o:
                yield from walk(v)
    def txt(x):
        if not x: return ""
        if "simpleText" in x: return x["simpleText"]
        return "".join(r.get("text", "") for r in x.get("runs", []))
    for v in walk(data):
        length = txt(v.get("lengthText"))
        secs = 0
        for p in length.split(":"):
            if p.isdigit(): secs = secs * 60 + int(p)
        views = re.sub(r"\D", "", txt(v.get("viewCountText")) or "0") or "0"
        out.append({"id": v.get("videoId"), "title": txt(v.get("title")), "channel": txt(v.get("ownerText")),
                    "seconds": secs, "views": int(views), "published": txt(v.get("publishedTimeText"))})
print(json.dumps(out, ensure_ascii=False))
