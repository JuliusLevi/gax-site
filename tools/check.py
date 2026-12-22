"""Checks the built site: links, titles, headings, structured data, image sizes.   python tools/check.py"""
import json, re, sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
R = Path(__file__).parent.parent; bad = []; titles = Counter(); descs = Counter(); words = {}
locs = re.findall(r"<loc>https://guaranteedautoxpress\.com/(.*?)</loc>", (R / "sitemap.xml").read_text())
for f in [R / p / "index.html" for p in locs] + [R / "404.html"]:
    h = f.read_text(encoding="utf8"); n = f.relative_to(R).as_posix()
    if len(re.findall("<h1", h)) != 1: bad.append((n, "h1 count"))
    titles[re.search("<title>(.*?)</title>", h)[1]] += 1; descs[re.search('name="description" content="(.*?)"', h)[1]] += 1
    for u in re.findall(r'(?:href|src)="(/[^"/][^"]*|/)"', h):
        p = R / unquote(u.split("?")[0].split("#")[0]).lstrip("/")
        if not (p.is_file() or (p / "index.html").is_file()): bad.append((n, "broken link " + u))
    for j in re.findall(r'ld\+json">(.*?)</script>', h): json.loads(j)
    for i in re.findall("<img[^>]*>", h):
        if "alt=" not in i or "width=" not in i: bad.append((n, "image " + i[:60]))
    main = re.sub(r"<[^>]+>", " ", re.search(r"(?s)<main.*?</main>", h)[0]); words[n] = len(main.split())
    if "—" in main: bad.append((n, "long dash"))
for f in R.glob("*.html"):
    m = re.search(r'url=https://guaranteedautoxpress\.com/(.*?)"', f.read_text(encoding="utf8"))
    if m and not (R / m[1] / "index.html").is_file(): bad.append((f.name, "forwards nowhere"))
bad += [("duplicate", t) for c in (titles, descs) for t, k in c.items() if k > 1]
print(words); print("PROBLEMS" if bad else "ALL GOOD", bad); sys.exit(bool(bad))
