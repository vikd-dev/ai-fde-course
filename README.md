# Frontend Developer to AI Forward Deployed Engineer in 6 Weeks

A self-contained study course. It takes a frontend developer (React, TypeScript, Next.js) to a job-ready AI Forward Deployed Engineer (FDE) in 42 days. It also prepares you for AI Engineer, Applied AI Engineer, Solutions Engineer, and Full-Stack Engineer (AI product) roles.

**Read it as a website:** https://vikd-dev.github.io/ai-fde-course/ (works on a phone; progress is saved in your browser).

**Use it offline:** download [`AI-FDE-Course.html`](AI-FDE-Course.html) and open it with a double-click. It needs no internet.

**Rebuild after you change the content:** edit the files in `_parts/` or `site/pocket/`, then run `bash site/publish.sh`. The script updates the `0N-*.md` files, `site/course.json`, `AI-FDE-Course.html` and the `docs/` folder that GitHub Pages serves.

## Assumptions

The prompt had blanks. The course uses these values. Change them if they are wrong for you, and adjust the plan.

| Item | Assumed value |
|---|---|
| Experience | 3 years as a frontend developer |
| Strong skills | React, TypeScript, JavaScript, Next.js, HTML/CSS, REST from the browser, Git |
| Backend | Basic: a few Next.js API routes; no production server work |
| SQL | Basic SELECT / WHERE only |
| Cloud | Deployed to Vercel; no Docker or AWS |
| AI/LLM | Used ChatGPT and Claude as a user; no API work |
| Study time | 7 hours per day, 6 days per week; Day 7 of each week is lighter |
| Location | India; open to remote (India and global) and to Bengaluru, Hyderabad, Pune, Gurugram onsite |
| Stack | TypeScript, Node 22, Express 5, Zod, PostgreSQL 16 + pgvector, Next.js, Docker, AWS (or Render/Railway for demos) |
| LLM provider | Anthropic Claude (`claude-opus-5-5` default; `claude-sonnet-5-5` and `claude-haiku-5-5` for cheaper steps). The same ideas apply to OpenAI and Gemini. |
| Embeddings | Voyage AI `voyage-3.5` (1024 dimensions) behind one `embed()` wrapper, so you can swap it |
| Prices | Taken from the provider's price list in November 2026. Prices change. Check the pricing page before you quote a number. |

## Files

| File | Part | What it contains | When to use it |
|---|---|---|---|
| [01-role-and-gaps.md](01-role-and-gaps.md) | 1 | What an AI FDE does, your skill gaps, job titles to search | Day 1 |
| [02-six-week-plan.md](02-six-week-plan.md) | 2 | 42 days: topic, goal, build task, job-search task, 5-question quiz | Every morning |
| [03-study-notes.md](03-study-notes.md) | 3 | 16 full lessons with code, mistakes, exercises, interview Q&A; Solutions at the end | Learning blocks |
| [04-portfolio-projects.md](04-portfolio-projects.md) | 4 | Project 1 DocuAsk (RAG Q&A) and Project 2 TicketPilot (support agent) | Building blocks |
| [05-interview-prep.md](05-interview-prep.md) | 5 | Decomposition framework, coding problems, system design, role-play, STAR, layoff answer | From Week 2; daily in Week 6 |
| [06-job-search-kit.md](06-job-search-kit.md) | 6 | Resume, LinkedIn, outreach templates, tracker, weekly checklist | Week 1 setup, then daily |
| [07-revision.md](07-revision.md) | 7 | One cheat sheet per week, 100 flashcards (Anki format included) | End of each day and week |

The `_parts/` folder holds the source pieces. `_parts/assemble.sh` joins them into the files above. You can ignore it.

## Daily rhythm (7 hours)

| Block | Time | Share |
|---|---|---|
| Learn (read the lesson, run the code) | about 2h50m | 40% |
| Build (project or exercise) | about 2h50m | 40% |
| Job search and interview practice | about 1h20m | 20% |

From Week 2: 5 applications and 3 outreach messages every day, Monday to Saturday.

## The 6 weeks at a glance

| Week | Theme | Lessons | Project milestone |
|---|---|---|---|
| 1 | Backend, auth, SQL | 1, 2, 3 (+16 intro) | Notes API; DocuAsk skeleton with login |
| 2 | LLM basics | 4, 5, 6, 7 | DocuAsk streaming chat |
| 3 | RAG and evals | 8, 9, 12 | DocuAsk RAG, citations, eval score |
| 4 | Agents and MCP | 10, 11 | TicketPilot: clean data, tools, approval queue, MCP server |
| 5 | Production | 13, 14, 15 | Both projects in Docker, deployed, logged, secured |
| 6 | Interview mode | Part 5, review | Demo videos, polished READMEs, mock interviews |

## Start here

1. Read this README and fix any assumption that is wrong.
2. Read `01-role-and-gaps.md` (about 45 minutes).
3. Open `02-six-week-plan.md` and do Day 1.
