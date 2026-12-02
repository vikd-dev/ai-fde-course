#!/bin/bash
# Join the part files into the 7 course files.
set -e
P="$(cd "$(dirname "$0")" && pwd)"
C="$(dirname "$P")"

cp "$P/p1.md" "$C/01-role-and-gaps.md"
cat "$P/p2a.md" <(printf '\n\n') "$P/p2b.md" > "$C/02-six-week-plan.md"

{
  printf '# Part 3: Full Study Notes\n\n'
  printf 'Sixteen lessons. Each lesson has: simple explanation, frontend analogy, key concepts, working code, common mistakes, a hands-on exercise, and 5 interview questions. Exercise solutions are in the "Solutions" section at the end of this file.\n\n'
  printf '| # | Lesson | Week |\n|---|---|---|\n'
  printf '| 1 | How Backends Work | 1 |\n| 2 | Authentication | 1 |\n| 3 | Databases and SQL | 1 |\n'
  printf '| 4 | Calling LLM APIs | 2 |\n| 5 | Prompt Engineering for Production | 2 |\n| 6 | Structured Output and Validation | 2 |\n| 7 | Tool / Function Calling | 2 |\n'
  printf '| 8 | Embeddings and Vector Search | 3 |\n| 9 | RAG End to End | 3 |\n| 10 | Agents and When Not to Use Them | 4 |\n| 11 | MCP | 4 |\n| 12 | Evals | 3 |\n'
  printf '| 13 | Docker and Deployment | 5 |\n| 14 | Production Reliability | 5 |\n| 15 | AI Security | 5 |\n| 16 | Customer Skills | 1-6 |\n\n'
  for f in L01-02 L03 L04-06 L07-09 L10-12 L13-16; do cat "$P/p3-$f.md"; printf '\n\n---\n\n'; done
  printf '# Solutions\n\n'
  for f in S01-02 S03 S04-06 S07-09 S10-12 S13-16; do cat "$P/p3-$f.md"; printf '\n\n'; done
} > "$C/03-study-notes.md"

cat "$P/p4a.md" <(printf '\n\n---\n\n') "$P/p4b.md" > "$C/04-portfolio-projects.md"
cat "$P/p5a.md" <(printf '\n\n') "$P/p5b.md" > "$C/05-interview-prep.md"
cp "$P/p6.md" "$C/06-job-search-kit.md"
cp "$P/p7.md" "$C/07-revision.md"
wc -l "$C"/0*.md
