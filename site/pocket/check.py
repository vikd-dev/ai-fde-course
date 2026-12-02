#!/usr/bin/env python3
"""Validate pocket pack JSON files. Usage: check.py L01 L02 ... (or no args for all)."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
names = sys.argv[1:] or sorted(p.stem for p in HERE.glob("L*.json"))
bad = 0


def err(f, msg):
    global bad
    bad += 1
    print(f"{f}: {msg}")


for name in names:
    f = HERE / f"{name}.json"
    if not f.exists():
        err(name, "file missing")
        continue
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        err(name, f"invalid JSON: {e}")
        continue
    if d.get("lesson") != int(name[1:]):
        err(name, "lesson number does not match file name")
    if not isinstance(d.get("title"), str) or not d["title"]:
        err(name, "missing title")
    a = d.get("audio", "")
    wc = len(a.split())
    if not (300 <= wc <= 560):
        err(name, f"audio has {wc} words (want 350-500)")
    if re.search(r"[`*#_{}<>\[\]]|https?:", a):
        err(name, "audio contains code symbols, markdown, or URLs")
    bites = d.get("bites", [])
    if not (10 <= len(bites) <= 12):
        err(name, f"{len(bites)} bites (want 10-12)")
    an = 0
    for i, b in enumerate(bites, 1):
        if not b.get("t") or not b.get("body"):
            err(name, f"bite {i} missing t/body")
        if b.get("analogy"):
            an += 1
        if b.get("code"):
            ls = b["code"].split("\n")
            if len(ls) > 8:
                err(name, f"bite {i} code has {len(ls)} lines (max 8)")
            if max(len(l) for l in ls) > 50:
                err(name, f"bite {i} code line longer than 50 chars")
            if not b.get("lang"):
                err(name, f"bite {i} code without lang")
    if an < 8:
        err(name, f"only {an} bites have an analogy (want 8+)")
    drills = d.get("drills", [])
    if len(drills) != 15:
        err(name, f"{len(drills)} drills (want 15)")
    c = Counter(x.get("type") for x in drills)
    for t, mn in [("mcq", 5), ("bug", 3), ("order", 2), ("blank", 2), ("tf", 2)]:
        if c[t] < mn:
            err(name, f"only {c[t]} {t} drills (want {mn}+)")
    pos = Counter()
    for i, x in enumerate(drills, 1):
        t = x.get("type")
        if not x.get("q") or not x.get("why"):
            err(name, f"drill {i} missing q/why")
        code = x.get("code")
        if code:
            ls = code.split("\n")
            if max(len(l) for l in ls) > 50:
                err(name, f"drill {i} code line longer than 50 chars")
            if len(ls) > 14:
                err(name, f"drill {i} code has {len(ls)} lines (max 12)")
        if t in ("mcq", "blank"):
            o = x.get("options", [])
            if not (3 <= len(o) <= 4):
                err(name, f"drill {i} has {len(o)} options")
            if not isinstance(x.get("answer"), int) or not (0 <= x["answer"] < len(o)):
                err(name, f"drill {i} answer index out of range")
            else:
                pos[x["answer"]] += 1
            if t == "blank" and (x.get("code", "") + x["q"]).count("____") != 1:
                err(name, f"drill {i} blank must contain exactly one ____")
        elif t == "bug":
            if not code:
                err(name, f"drill {i} bug drill without code")
            elif not isinstance(x.get("answer"), int) or not (1 <= x["answer"] <= len(code.split("\n"))):
                err(name, f"drill {i} bug answer line out of range")
        elif t == "order":
            it = x.get("items", [])
            if not (4 <= len(it) <= 6):
                err(name, f"drill {i} order has {len(it)} items")
            if len(set(it)) != len(it):
                err(name, f"drill {i} order has duplicate items")
        elif t == "tf":
            if not isinstance(x.get("answer"), bool):
                err(name, f"drill {i} tf answer must be true/false")
        else:
            err(name, f"drill {i} unknown type {t}")
    if pos and max(pos.values()) > 0.6 * sum(pos.values()):
        err(name, f"right answers are not spread across positions: {dict(pos)}")
    sp = d.get("speak", [])
    if len(sp) != 3:
        err(name, f"{len(sp)} speak prompts (want 3)")
    for i, s in enumerate(sp, 1):
        if not s.get("prompt") or not (3 <= len(s.get("points", [])) <= 5):
            err(name, f"speak {i} needs prompt and 3-5 points")

print("OK" if not bad else f"{bad} problem(s)")
sys.exit(1 if bad else 0)
