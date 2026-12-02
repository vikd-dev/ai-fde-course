#!/usr/bin/env python3
"""Build site/course.json from the course markdown files."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "course.json"

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8").split("\n")


def heading_map(lines):
    """Return list of (index, level, text) for headings outside code fences."""
    out, fence = [], None
    for i, line in enumerate(lines):
        m = FENCE_RE.match(line)
        if m:
            tok = m.group(1)
            if fence is None:
                fence = tok
            elif tok[0] == fence[0] and len(tok) >= len(fence) and line.strip() == tok:
                fence = None
            continue
        if fence is None:
            h = HEAD_RE.match(line)
            if h:
                out.append((i, len(h.group(1)), h.group(2)))
    return out


def split(lines, level):
    """Split lines at headings of exactly `level`. Returns [(title|None, lines)]."""
    heads = [(i, t) for i, l, t in heading_map(lines) if l == level]
    parts = []
    start = 0
    title = None
    for i, t in heads:
        if i > start or title is not None:
            parts.append((title, lines[start:i]))
        start, title = i, t
    parts.append((title, lines[start:]))
    return [(t, ls) for t, ls in parts if t is not None or "".join(ls).strip()]


def body(lines):
    """Drop the first heading line and trailing rules/blank lines."""
    ls = list(lines)
    if ls and HEAD_RE.match(ls[0]):
        ls = ls[1:]
    text = "\n".join(ls).strip()
    text = re.sub(r"(\n\s*---\s*)+$", "", text).strip()
    return text


def strip_h1(lines):
    return [l for i, l in enumerate(lines) if not (l.startswith("# ") and i < 3)]


def inline(md):
    """Tiny inline markdown -> HTML for <summary> text."""
    s = html.escape(md.strip())
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\w)\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", s)
    return s


def slug(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].strip("-") or "x"


def words(md):
    return len(re.findall(r"\w+", md))


QA_Q = re.compile(r"^\*\*(?:Q\s*)?(\d+)[.)]\s*(.+?)\*\*\s*$")


def qa_transform(md):
    """Turn '**N. Question**' + answer blocks into <details> cards."""
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        m = QA_Q.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        num, q = m.group(1), m.group(2)
        j = i + 1
        ans = []
        while j < n and not QA_Q.match(lines[j]) and not HEAD_RE.match(lines[j]):
            ans.append(lines[j])
            j += 1
        a = "\n".join(ans).strip()
        a = re.sub(r"^(\*\*)?Model answer:?(\*\*)?:?\s*", "", a)
        a = re.sub(r"(\n\s*---\s*)+$", "", a).strip()
        out += [
            "",
            f'<details class="qa"><summary><span class="qn">{num}</span><span class="qt">{inline(q)}</span></summary>',
            "",
            a,
            "",
            "</details>",
            "",
        ]
        i = j
    return "\n".join(out)


def transform_qa_sections(md, pattern=r"interview questions|talking points|questions to ask"):
    """Apply qa_transform inside sections whose heading matches pattern."""
    lines = md.split("\n")
    heads = heading_map(lines)
    spans = []
    for k, (i, lvl, t) in enumerate(heads):
        if re.search(pattern, t, re.I):
            end = next((i2 for i2, l2, _ in heads[k + 1:] if l2 <= lvl), len(lines))
            spans.append((i + 1, end))
    for a, b in reversed(spans):
        lines[a:b] = qa_transform("\n".join(lines[a:b])).split("\n")
    return "\n".join(lines)


PAGES = []
NAV = []  # [{part, title, groups:[{title, ids}]}]


def add(pid, part, title, md, kind="doc", group=None, **extra):
    md = md.strip()
    rec = {"id": pid, "part": part, "title": title, "md": md, "kind": kind,
           "group": group, "min": max(1, round(words(md) / 200))}
    rec.update(extra)
    PAGES.append(rec)
    return pid


# ---------- About (README) ----------
readme = read("README.md")
add("about", "start", "About this course", body(strip_h1(readme)))

# ---------- Part 1 ----------
p1 = strip_h1(read("01-role-and-gaps.md"))
ids = []
for t, ls in split(p1, 2):
    if t is None:
        continue
    ids.append(add("p1-" + slug(t), "p1", re.sub(r"^\d+\.\s*", "", t), body(ls)))
NAV.append({"part": "p1", "num": 1, "title": "Role and gaps", "groups": [{"title": None, "ids": ids}]})

# ---------- Part 2: plan ----------
p2 = strip_h1(read("02-six-week-plan.md"))
QUIZ_HEAD = re.compile(r"^\*\*Self-check quiz:?\*\*:?\s*$")
NUM = re.compile(r"^(\d+)\.\s+(.*)$")


def numbered(lines):
    items = []
    for l in lines:
        m = NUM.match(l)
        if m:
            items.append(m.group(2))
        elif items and l.strip() and not l.startswith("**"):
            items[-1] += " " + l.strip()
    return items


plan_groups = []
intro_ids = []
pending_answers = {}
day_pages = {}
for t, ls in split(p2, 2):
    if t is None:
        continue
    wk = re.match(r"Week (\d+)", t)
    if not wk:
        pid = add("plan-" + slug(t), "p2", t, body(ls))
        if t.lower().startswith("after"):
            plan_groups.append({"title": None, "ids": [pid], "tail": True})
        else:
            intro_ids.append(pid)
        continue
    w = int(wk.group(1))
    gids = []
    week_other = [body(split(ls, 3)[0][1]) if split(ls, 3)[0][0] is None else ""]
    for t3, l3 in split(ls, 3):
        if t3 is None:
            continue
        dm = re.match(r"Day (\d+)\b\s*[—-]?\s*(.*)", t3)
        if dm:
            d = int(dm.group(1))
            text = body(l3).split("\n")
            qi = next((k for k, l in enumerate(text) if QUIZ_HEAD.match(l.strip())), None)
            quiz = []
            if qi is not None:
                quiz = numbered(text[qi + 1:])
                text = text[:qi]
            pid = add(f"day-{d}", "p2", f"Day {d}", "\n".join(text), kind="day",
                      group=f"Week {w}", day=d, week=w, topic=dm.group(2).strip(), quiz=[{"q": q} for q in quiz])
            day_pages[d] = PAGES[-1]
            gids.append(pid)
        elif "quiz answers" in t3.lower():
            cur = None
            buf = {}
            for l in l3[1:]:
                m = re.match(r"^\*\*Day (\d+)\*\*", l.strip())
                if m:
                    cur = int(m.group(1))
                    buf[cur] = []
                elif cur is not None:
                    buf[cur].append(l)
            for d, bl in buf.items():
                pending_answers[d] = numbered(bl)
        else:
            week_other.append(f"## {t3}\n\n" + body(l3))
    wid = add(f"week-{w}", "p2", f"Week {w} overview", "\n\n".join(x for x in week_other if x.strip()),
              group=f"Week {w}", week=w, weektitle=t)
    plan_groups.append({"title": t, "ids": [wid] + gids, "week": w})

for d, ans in pending_answers.items():
    pg = day_pages.get(d)
    if pg:
        for k, a in enumerate(ans):
            if k < len(pg["quiz"]):
                pg["quiz"][k]["a"] = a

NAV.append({"part": "p2", "num": 2, "title": "6-week plan",
            "groups": [{"title": None, "ids": intro_ids}] + plan_groups})

# ---------- Part 3: lessons ----------
p3 = read("03-study-notes.md")
heads = heading_map(p3)
sol_idx = next(i for i, l, t in heads if l == 1 and t.strip() == "Solutions")
lessons_part, sol_part = p3[:sol_idx], p3[sol_idx + 1:]
solutions = {}
for t, ls in split(sol_part, 3):
    if t is None:
        continue
    m = re.match(r"Solution\s*[—-]\s*Lesson (\d+):?\s*(.*)", t)
    if m:
        solutions.setdefault(int(m.group(1)), []).append({"t": m.group(2).strip(), "md": body(ls)})
lesson_ids = []
first = True
for t, ls in split(strip_h1(lessons_part), 2):
    if t is None:
        add("lessons", "p3", "How the lessons work", body(ls))
        lesson_ids.append("lessons")
        continue
    m = re.match(r"Lesson (\d+):\s*(.*)", t)
    n = int(m.group(1))
    md = transform_qa_sections(body(ls))
    lesson_ids.append(add(f"lesson-{n}", "p3", f"Lesson {n}", md, kind="lesson", lesson=n,
                          topic=m.group(2).strip(), solutions=solutions.get(n, [])))
NAV.append({"part": "p3", "num": 3, "title": "Study notes", "groups": [{"title": None, "ids": lesson_ids}]})

# ---------- Part 4: projects ----------
p4 = strip_h1(read("04-portfolio-projects.md"))
g4 = []
intro = []
for t, ls in split(p4, 2):
    if t is None:
        intro.append(body(ls))
        continue
    pm = re.match(r"Project (\d+):\s*(\w+)", t)
    if not pm:
        intro.append(f"## {t}\n\n" + body(ls))
        continue
    pn, pname = int(pm.group(1)), pm.group(2)
    secs = split(ls, 3)
    pre = ""
    ids = []
    for t3, l3 in secs:
        if t3 is None:
            pre = body(l3)
            continue
        md = body(l3)
        if pre:
            md = pre + "\n\n" + md
            pre = ""
        md = transform_qa_sections(f"### {t3}\n\n{md}") if re.search(r"interview|talking", t3, re.I) else md
        if md.startswith("### "):
            md = "\n".join(md.split("\n")[1:]).strip()
        clean = re.sub(r"^\d+\.\s*", "", t3)
        ids.append(add(f"proj{pn}-{slug(clean)}", "p4", clean, md, group=pname, project=pname, sec=t3))
    g4.append({"title": t, "ids": ids})
add("projects", "p4", "Projects overview", "\n\n".join(intro))
NAV.append({"part": "p4", "num": 4, "title": "Portfolio projects", "groups": [{"title": None, "ids": ["projects"]}] + g4})


# ---------- generic: split by H2, long H2 by H3 ----------
def generic(fname, part, num, title, long_lines=380):
    ls_all = strip_h1(read(fname))
    groups = [{"title": None, "ids": []}]
    for t, ls in split(ls_all, 2):
        if t is None:
            groups[0]["ids"].append(add(f"{part}-intro", part, "Overview", body(ls)))
            continue
        h3 = split(ls, 3)
        if len(ls) <= long_lines or len([1 for x in h3 if x[0]]) < 2:
            groups[0]["ids"].append(add(f"{part}-{slug(t)}", part, t, transform_qa_sections(body(ls))))
            continue
        g = {"title": t, "ids": []}
        # tiny sections are grouped; H2 intro text goes on the first page
        merged, carry, ctitle, intro = [], "", None, ""
        def flush():
            nonlocal carry, ctitle
            if ctitle is not None:
                merged.append((ctitle, carry, None))
            carry, ctitle = "", None
        for t3, l3 in h3:
            b = body(l3)
            if t3 is None:
                intro = b
                continue
            if intro:
                b, intro = intro + "\n\n" + b, ""
            if len(b.split("\n")) >= 40:
                flush()
                merged.append((t3, b, None))
            elif ctitle is None:
                carry, ctitle = b, t3
            else:
                carry += f"\n\n## {t3}\n\n{b}"
                if len(carry.split("\n")) >= 40:
                    flush()
        if ctitle is not None:
            if merged and len(carry.split("\n")) < 15:
                t0, m0, _ = merged[-1]
                merged[-1] = (t0, m0 + f"\n\n## {ctitle}\n\n{carry}", None)
            else:
                flush()
        for t3, md, l3 in merged:
            h4 = [x for x in split(md.split("\n"), 4)]
            if len(md.split("\n")) > 400 and len([1 for x in h4 if x[0]]) > 2:
                pre = ""
                for t4, l4 in h4:
                    if t4 is None:
                        pre = "\n".join(l4).strip()
                        continue
                    b4 = body(l4)
                    if pre:
                        b4, pre = pre + "\n\n" + b4, ""
                    g["ids"].append(add(f"{part}-{slug(t)[:12]}-{slug(t4)}", part, t4, b4, group=t))
            else:
                md = transform_qa_sections(md)
                g["ids"].append(add(f"{part}-{slug(t)[:20]}-{slug(t3)}", part, t3, md, group=t))
        groups.append(g)
    NAV.append({"part": part, "num": num, "title": title, "groups": groups})


generic("05-interview-prep.md", "p5", 5, "Interview prep")

p6 = strip_h1(read("06-job-search-kit.md"))
ids6, pre6 = [], ""
for t, ls in split(p6, 2):
    if t is None:
        pre6 = body(ls)
        continue
    b = body(ls)
    if pre6:
        b, pre6 = pre6 + "\n\n" + b, ""
    ids6.append(add("p6-" + slug(t), "p6", re.sub(r"^\d+\.\s*", "", t), b))
NAV.append({"part": "p6", "num": 6, "title": "Job search kit", "groups": [{"title": None, "ids": ids6}]})

# ---------- Part 7: revision + flashcards ----------
p7 = strip_h1(read("07-revision.md"))
cards = []
ids7 = []
for t, ls in split(p7, 2):
    if t is None:
        continue
    if t.startswith("7.2"):
        topic = None
        cur = None
        for l in ls[1:]:
            h = HEAD_RE.match(l)
            if h:
                topic = re.sub(r"\s*\(.*\)\s*$", "", h.group(2)).strip()
                continue
            m = re.match(r"^\*\*(\d+)\.\s*(.+?)\*\*\s*$", l)
            if m:
                cur = {"n": int(m.group(1)), "topic": topic, "q": m.group(2), "a": ""}
                cards.append(cur)
            elif cur is not None and l.strip() and l.strip() != "---":
                cur["a"] = (cur["a"] + "\n" + l).strip()
        ids7.append(add("flashcards", "p7", "Flashcards", "", kind="flashcards"))
    elif t.startswith("7.1"):
        for t3, l3 in split(ls, 3):
            if t3 is None:
                continue
            ids7.append(add("cheat-" + slug(t3), "p7", t3, body(l3), kind="cheat"))
    else:
        ids7.append(add("p7-" + slug(t), "p7", t, body(ls)))
NAV.append({"part": "p7", "num": 7, "title": "Quick revision", "groups": [{"title": None, "ids": ids7}]})

# ---------- checks ----------
seen = set()
for p in PAGES:
    assert p["id"] not in seen, p["id"]
    seen.add(p["id"])
days = [p for p in PAGES if p["kind"] == "day"]
noans = sum(1 for p in days for q in p["quiz"] if "a" not in q)
qa_count = sum(p["md"].count('class="qa"') for p in PAGES)
print(f"pages={len(PAGES)} days={len(days)} quizQ={sum(len(p['quiz']) for p in days)} missingAns={noans} "
      f"lessons={sum(1 for p in PAGES if p['kind']=='lesson')} solutions={sum(len(v) for v in solutions.values())} "
      f"cards={len(cards)} qaCards={qa_count}")
for p in PAGES:
    if p["kind"] == "lesson":
        print("  lesson", p["lesson"], "qa", p["md"].count('class="qa"'), "sol", len(p["solutions"]))

pocket = {}
for f in sorted((Path(__file__).resolve().parent / "pocket").glob("L*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    pocket[d["lesson"]] = d
print("pocket packs:", sorted(pocket))

OUT.write_text(json.dumps({"pages": PAGES, "nav": NAV, "cards": cards, "pocket": pocket}, ensure_ascii=False), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size // 1024, "KB")
