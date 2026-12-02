#!/usr/bin/env python3
"""Build one self-contained HTML file that opens with a double-click and needs no internet."""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
html = (here / "index.html").read_text(encoding="utf-8")
data = json.loads((here / "course.json").read_text(encoding="utf-8"))

def inline(js):
    return "<script>\n" + js.replace("</script", "<\\/script") + "\n</script>"

for name, url in [("marked.min.js", "https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.2/marked.min.js"),
                  ("highlight.min.js", "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js")]:
    tag = f'<script src="{url}"></script>'
    assert html.count(tag) == 1, tag
    html = html.replace(tag, inline((here / "vendor" / name).read_text(encoding="utf-8")))

payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
old = 'fetch("course.json").then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })'
assert html.count(old) == 1
html = html.replace(old, "Promise.resolve(window.__COURSE)")
html = html.replace("<script>\n", "<script>window.__COURSE=" + payload + ";</script>\n<script>\n", 1)

out = here.parent / "AI-FDE-Course.html"
out.write_text(html, encoding="utf-8")
print(out, round(out.stat().st_size / 1024), "KB")
