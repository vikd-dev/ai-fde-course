# Part 2: 6-Week Day-by-Day Plan

This plan has 42 entries: 6 weeks of 7 days. This file covers the overview and Weeks 1–3 (Days 1–21). Weeks 4–6 (Days 22–42) follow.

## How to use this plan

### The daily split

You study 7 hours per day. Split each day into three blocks.

| Block | Share | Time | What you do |
|---|---|---|---|
| Learn | about 40% | ≈2h50m | Read the named sections of `03-study-notes.md`. Read 1–2 official doc pages. Write short notes in your own words. |
| Build | about 40% | ≈2h50m | Write code for the day's build steps. Commit to Git at the end of the block. |
| Job search + interview practice | about 20% | ≈1h20m | Applications, outreach messages, and interview practice. Use the templates in `06-job-search-kit.md`. |

Frontend analogy: treat Learn as reading the React docs, Build as building the component, and Job search as shipping it to users. You need all three every day.

### Sample timetable (Indian working day)

Recruiters and hiring managers in India are online from about 10:00 to 18:30 IST. This timetable puts job search in the late afternoon, when they answer messages.

| Time (IST) | Block | Duration |
|---|---|---|
| 08:45–09:00 | Plan the day. Read today's entry in this file. | 15m (not counted) |
| 09:00–10:25 | Learn, part 1 | 1h25m |
| 10:25–10:35 | Break | 10m |
| 10:35–12:00 | Learn, part 2 | 1h25m |
| 12:00–13:00 | Lunch | 1h |
| 13:00–14:25 | Build, part 1 | 1h25m |
| 14:25–14:35 | Break | 10m |
| 14:35–16:00 | Build, part 2 | 1h25m |
| 16:00–16:15 | Tea break | 15m |
| 16:15–17:35 | Job search + interview practice | 1h20m |
| 17:35–17:50 | Daily log: what you did, what blocked you, tomorrow's first task. Do the self-check quiz. | 15m (not counted) |

Total counted time: 2h50m + 2h50m + 1h20m = 7h.

If you have a fixed appointment, move whole blocks. Do not cut the Build block. Build is the block that gives you portfolio proof.

### The lighter seventh day of each week

Day 7 (Days 7, 14, 21, 28, 35, 42) is a lighter day of about 5 hours. Use it for:

1. Review: redo the week's self-check quizzes without notes.
2. Cheat sheet: write a one-page weekly cheat sheet in `07-revision.md`.
3. Catch-up: finish build steps that you did not finish.
4. Job search: follow-ups, tracker review, and next week's target list.

Day 7 entries use smaller time blocks (Learn ≈1h30m, Build ≈2h, Job search ≈1h30m).

### Rules

1. Week 1 job-search time goes to setup only: resume, LinkedIn, the application tracker (see `06-job-search-kit.md`), and a target-company list. Do not apply in Week 1. A weak resume wastes applications.
2. From Week 2 (Day 8), do **5 applications per day** and **3 outreach messages per day**, Monday to Saturday (Days 1–6 of each week). Day 7 has no new applications; do follow-ups only.
3. Log every application and every message in the tracker on the same day.
4. Commit code every day. Push to GitHub every day. Recruiters look at your commit history.
5. Do the self-check quiz at the end of each day. If you get fewer than 4 of 5 correct, reread the matching lesson section before the next day starts.
6. If you fall behind by more than one day, cut optional reading first. Do not cut build steps that the "done when" checklist names.
7. Use the Claude API with a spending limit. Set a monthly limit in the Anthropic Console before Day 8. Prices change; check the provider's pricing page.

### Six-week overview

| Week | Theme | Lessons (`03-study-notes.md`) | Project milestones (`04-portfolio-projects.md`) | Job-search targets |
|---|---|---|---|---|
| 1 (Days 1–7) | Backend and SQL | Lessons 1, 2, 3 (Lesson 16 intro optional) | Notes API: Express + Postgres + auth. DocuAsk skeleton: login + PDF upload. 20 SQL problems solved. | Resume v1, LinkedIn updated, tracker set up, list of 50 target companies. 0 applications. |
| 2 (Days 8–14) | LLM basics | Lessons 4, 5, 6, 7 | CLI chat, streaming chat endpoint + Next.js UI, Zod extractor, tool-calling demo. DocuAsk gets a streaming chat page. | 30 applications, 18 outreach messages (cumulative 30 / 18). |
| 3 (Days 15–21) | RAG and evals | Lessons 8, 9, 12 | DocuAsk: ingestion, retrieval, citations, 30-pair eval set, eval score, README. | 30 applications, 18 outreach (cumulative 60 / 36). First mock interview. |
| 4 (Days 22–28) | Agents and MCP | Lessons 10, 11 | TicketPilot: CSV cleaning, tools, agent loop, human approval for refunds, MCP server. | 30 applications, 18 outreach (cumulative 90 / 54). |
| 5 (Days 29–35) | Production | Lessons 13, 14, 15 | Docker for both projects. Deploy DocuAsk and TicketPilot. Logs, retries, rate limits, prompt-injection defenses. | 30 applications, 18 outreach (cumulative 120 / 72). |
| 6 (Days 36–42) | Interview mode | `05-interview-prep.md` (Part 5), Lesson 16 | Polish both projects, demo videos, fill gaps from mock interviews. | 30 applications, 18 outreach (cumulative 150 / 90). Daily mock interviews. |

## Week 1: Backend and SQL

> **Reference for DocuAsk:** "Project 1: DocuAsk" in `04-portfolio-projects.md` is the full specification, with the schema, folder structure, and starter code. If a detail in this day plan differs from Project 1, follow Project 1.

Goal of the week: you can build a small REST API with Express 5, TypeScript, PostgreSQL, and login. You can write SQL with joins, aggregates, and indexes. You start DocuAsk.

### Day 1 — How backends work, Express 5 + TypeScript

**Learning goal:** Explain the HTTP request/response cycle in 5 steps and build 5 working CRUD routes in Express 5 with Zod validation.

**Learn (≈2h50m):**

1. Lesson 1, the part on what a backend does and the HTTP request/response cycle (40m). Frontend analogy: your `fetch()` call is the request; the Express route handler is the function on the other side that builds the response.
2. Lesson 1, the part on REST design: resources, HTTP methods, status codes (40m).
3. Lesson 1, the part on Express routes, middleware, and error handling (50m). Frontend analogy: middleware is like a chain of Next.js middleware or Axios interceptors; each one can read the request, change it, or stop it.
4. Official docs (40m):
   - Express routing: https://expressjs.com/en/guide/routing.html
   - Express middleware: https://expressjs.com/en/guide/using-middleware.html

**Build (≈2h50m):** Notes API, version 1 (in memory).

1. Create a folder `notes-api`. Run `npm init -y`. Install `express@5`, `zod`, and dev dependencies `typescript`, `tsx`, `@types/express`, `@types/node`.
2. Add `tsconfig.json` with `"strict": true`, `"module": "nodenext"`, and `"target": "es2022"`.
3. Create `src/server.ts`. Add `express.json()` middleware and a `GET /health` route that returns `{ "ok": true }`.
4. Store notes in an in-memory array of `{ id, title, body, createdAt }`.
5. Add 5 routes: `GET /notes`, `GET /notes/:id`, `POST /notes`, `PATCH /notes/:id`, `DELETE /notes/:id`.
6. Validate `POST` and `PATCH` bodies with Zod. Return status 400 with the Zod error details if validation fails.
7. Return the correct status codes: 200, 201, 204, 400, 404.
8. Add one error-handling middleware at the end that logs the error and returns status 500 with `{ "error": "Internal error" }`.
9. Add an `npm run dev` script: `tsx watch src/server.ts`.
10. Test every route with `curl` or a REST client (Bruno, Postman, or the VS Code REST Client). Save the requests in a `requests.http` file.
11. Create a GitHub repo and push.

Done when: all 5 routes return the correct status codes for a valid request, an invalid body, and a missing ID, and the code is on GitHub.

**Job search (≈1h20m):**

1. Read `06-job-search-kit.md`, the sections on the tracker and the resume (20m).
2. Create the application tracker (Google Sheet or Notion) with the columns from `06-job-search-kit.md` (20m).
3. Start the target-company list: add 15 companies that hire "AI engineer", "forward deployed engineer", "solutions engineer (AI)", or "full-stack engineer (AI)" in India or global remote (40m).

**Self-check quiz:**

1. What are the 3 main parts of an HTTP request?
2. Which status code do you return after you create a resource, and which after you delete one with no response body?
3. What does `express.json()` do, and what happens to `req.body` without it?
4. Why must the error-handling middleware come after all routes?
5. What is the difference between `PUT` and `PATCH`?

### Day 2 — PostgreSQL basics and connecting from Node

**Learning goal:** Create a table in PostgreSQL 16, run 4 types of SQL statement (CREATE, INSERT, SELECT, UPDATE/DELETE), and move the Notes API from memory to Postgres with parameterized queries.

**Learn (≈2h50m):**

1. Lesson 3, the part on tables, rows, columns, data types, and primary keys (35m). Frontend analogy: a table is like a typed array of objects; the schema is like a TypeScript interface that the database enforces.
2. Lesson 3, the part on `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `INSERT`, `UPDATE`, `DELETE` (35m).
3. Lesson 1, the part on the data layer and connection pools (30m). Frontend analogy: a connection pool is like keeping a few open WebSocket connections and reusing them, instead of opening a new one for each message.
4. Lesson 3 SQL problems 1–4 (40m). Write each answer in a `sql-practice.sql` file.
5. Official docs (30m):
   - PostgreSQL tutorial: https://www.postgresql.org/docs/16/tutorial.html
   - node-postgres queries: https://node-postgres.com/features/queries

**Build (≈2h50m):** Notes API, version 2 (Postgres).

1. Start PostgreSQL 16. Use the image that already includes pgvector, so you do not reinstall in Week 3:

   ```bash
   docker run --name pg -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d pgvector/pgvector:pg16
   ```

   If you do not have Docker yet, install Postgres.app (macOS) or the official installer (Windows/Linux). Docker is taught in Lesson 13; today you only use this one command.
2. Connect with `psql` or a GUI (TablePlus, DBeaver, or pgAdmin). Create a database `notes`.
3. Create `db/001_create_notes.sql` with a `notes` table: `id bigserial primary key`, `title text not null`, `body text not null default ''`, `created_at timestamptz not null default now()`. Run it.
4. Install `pg` and `@types/pg`. Create `src/db.ts` that exports one `Pool`. Read the connection string from `DATABASE_URL` in a `.env` file. Add `.env` to `.gitignore`.
5. Rewrite the 5 routes to use SQL. Use parameters (`$1`, `$2`) in every query. Never build SQL with string concatenation.
6. Add `GET /notes?limit=20&offset=0`. Validate `limit` and `offset` with Zod (`z.coerce.number()`).
7. Restart the server. Confirm that notes stay after the restart.

Done when: notes survive a server restart, every query uses `$n` parameters, and SQL problems 1–4 are solved.

**Job search (≈1h20m):**

1. Read the resume section of `06-job-search-kit.md` again (10m).
2. Write resume v1: one page, a headline that targets AI engineer / FDE roles, and 3 bullets per job that start with a verb and include a number (60m).
3. Add 5 more companies to the target list (total 20) (10m).

**Self-check quiz:**

1. What is a primary key, and why does every table need one?
2. Why do you use `$1` parameters instead of string concatenation in SQL?
3. What does a connection pool do?
4. What is the difference between `text` and `varchar(255)` in Postgres?
5. Which SQL statement removes rows, and what happens if you forget the `WHERE` clause?

### Day 3 — SQL joins, aggregates, and relations

**Learning goal:** Write `INNER JOIN`, `LEFT JOIN`, and `GROUP BY` queries without help, and add a `users` table with a foreign key to the Notes API.

**Learn (≈2h50m):**

1. Lesson 3, the part on relations, foreign keys, and one-to-many vs many-to-many (35m). Frontend analogy: a foreign key is like storing `userId` in a Redux state object instead of copying the whole user object.
2. Lesson 3, the part on `INNER JOIN` and `LEFT JOIN` (35m).
3. Lesson 3, the part on `GROUP BY`, `COUNT`, `SUM`, `AVG`, and `HAVING` (30m). Frontend analogy: `GROUP BY` is like `Array.reduce` into an object keyed by a field.
4. Lesson 3 SQL problems 5–8 (45m).
5. Official docs (25m):
   - Joins between tables: https://www.postgresql.org/docs/16/tutorial-join.html
   - Aggregate functions: https://www.postgresql.org/docs/16/tutorial-agg.html

**Build (≈2h50m):** Notes API, version 3 (users and tags).

1. Create `db/002_users.sql`: a `users` table with `id`, `email text unique not null`, `password_hash text not null`, `created_at`.
2. Add `user_id bigint not null references users(id) on delete cascade` to `notes`. Recreate the table if you need to (there is no real data yet).
3. Create `tags` and `note_tags` (a join table for many-to-many). Add a composite primary key `(note_id, tag_id)`.
4. Write a small migration runner `src/migrate.ts` that runs every `.sql` file in `db/` in name order and records the file name in a `migrations` table, so a file never runs twice.
5. Write a seed script `src/seed.ts` that inserts 3 users, 30 notes, and 5 tags.
6. Add `GET /notes/:id` that returns the note with its tags as an array. Use one query with `LEFT JOIN` and `array_agg` (or two queries; both are acceptable).
7. Add `GET /stats` that returns the note count per user with `GROUP BY`.

Done when: `npm run migrate && npm run seed` builds the database from empty, `GET /stats` returns correct counts, and SQL problems 5–8 are solved.

**Job search (≈1h20m):**

1. Finish resume v1. Ask one friend or ex-colleague to review it (30m).
2. Add 10 more companies to the target list (total 30). For each, note the job URL, location, and one fact about their AI product (40m).
3. Write down 3 stories from your frontend work that show customer contact or debugging under pressure. You use them in Week 6 interviews (10m).

**Self-check quiz:**

1. What is the difference between `INNER JOIN` and `LEFT JOIN`?
2. What does `on delete cascade` do?
3. Why does a many-to-many relation need a join table?
4. What is the difference between `WHERE` and `HAVING`?
5. Why do you record applied migrations in a table?

### Day 4 — Authentication: passwords, sessions, cookies, JWT

**Learning goal:** Explain sessions vs JWT in 4 sentences and add signup, login, and logout with hashed passwords and an httpOnly session cookie to the Notes API.

**Learn (≈2h50m):**

1. Lesson 2, the part on authentication vs authorization (20m).
2. Lesson 2, the part on password hashing (scrypt/bcrypt/argon2) and why you never store plain passwords (30m).
3. Lesson 2, the part on sessions with httpOnly cookies (40m). Frontend analogy: you have seen cookies in the DevTools Application tab; an httpOnly cookie is one that `document.cookie` cannot read, so a script injected by XSS cannot steal it.
4. Lesson 2, the part on JWT: structure, signing, expiry, and when to use it (30m).
5. Lesson 3 SQL problems 9–11 (30m).
6. Official docs (20m):
   - MDN HTTP cookies: https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies
   - JWT introduction: https://jwt.io/introduction

**Build (≈2h50m):** Notes API, version 4 (login).

1. Create `db/003_sessions.sql`: `sessions` table with `id text primary key`, `user_id`, `expires_at timestamptz`.
2. Add `POST /auth/signup`. Validate email and password (min 8 characters) with Zod. Hash the password with Node's built-in `crypto.scrypt` and a random salt (or the `bcrypt` package).
3. Add `POST /auth/login`. Compare the hash with `crypto.timingSafeEqual`. On success, create a random session ID (`crypto.randomBytes(32).toString("hex")`), insert it into `sessions`, and set a cookie: `httpOnly: true`, `sameSite: "lax"`, `secure` in production, `maxAge` 7 days.
4. Install `cookie-parser`. Write `requireAuth` middleware: read the cookie, look up the session, check `expires_at`, and set `req.userId`. Return 401 if anything fails.
5. Add `POST /auth/logout` that deletes the session row and clears the cookie.
6. Add `GET /auth/me` that returns the current user's email.
7. Return the same error message for "wrong email" and "wrong password", so an attacker cannot learn which emails exist.

Done when: signup → login → `GET /auth/me` → logout → `GET /auth/me` returns 201, 200, 200, 204, 401 in that order, and the `users` table holds no plain-text passwords.

**Job search (≈1h20m):**

1. Read the LinkedIn section of `06-job-search-kit.md` (15m).
2. Update LinkedIn: headline, About section, and "Open to work" settings for the role titles and cities in your target list (Bengaluru, Hyderabad, Pune, Gurugram, remote) (50m).
3. Add 5 more companies to the target list (total 35) (15m).

**Self-check quiz:**

1. What is the difference between authentication and authorization?
2. Why do you hash passwords with a slow function like scrypt instead of SHA-256?
3. What do the `httpOnly`, `secure`, and `sameSite` cookie flags each protect against?
4. Name one advantage of sessions over JWT, and one advantage of JWT over sessions.
5. Why do you return the same message for a wrong email and a wrong password?

### Day 5 — Authorization, OAuth/SSO, and API hygiene

**Learning goal:** Draw the Google OAuth authorization-code flow in 6 steps, and make every Notes API route enforce "users see only their own notes".

**Learn (≈2h50m):**

1. Lesson 2, the part on authorization: ownership checks and roles (30m).
2. Lesson 2, the part on OAuth 2.0 and SSO with Google as the example (45m). Frontend analogy: "Sign in with Google" is a redirect round-trip; your app gets a short-lived code in the URL and swaps it on the server for tokens, like a server action that the browser cannot see.
3. Lesson 2, the part on CORS and CSRF (25m). You have seen CORS errors in the browser console; today you learn the server side.
4. Lesson 1, the part on logging and environment configuration (20m).
5. Lesson 3 SQL problems 12–14 (30m).
6. Official docs (20m):
   - Google OAuth 2.0 for web server apps: https://developers.google.com/identity/protocols/oauth2/web-server
   - Express error handling: https://expressjs.com/en/guide/error-handling.html

**Build (≈2h50m):** Notes API, version 5 (authorization and hygiene).

1. Put `requireAuth` on all `/notes` routes.
2. Add `user_id = $n` to every notes query. Return 404 (not 403) when a note belongs to another user, so you do not reveal that it exists.
3. Write a test script (Vitest + `supertest`, or a plain `tsx` script with `fetch`) that logs in as user A, creates a note, logs in as user B, and confirms that B gets 404 for A's note.
4. Install `pino` and `pino-http`. Log each request as one JSON line with method, path, status, and duration.
5. Install `cors`. Allow only `http://localhost:3000` with `credentials: true`.
6. Load config from env with a Zod schema (`DATABASE_URL`, `PORT`, `SESSION_TTL_DAYS`). Stop the server at startup if a value is missing.
7. Write a `README.md` with setup steps and the list of routes.

Done when: the cross-user test passes, logs are JSON lines, the server refuses to start without `DATABASE_URL`, and SQL problems 12–14 are solved.

**Job search (≈1h20m):**

1. Read the outreach section of `06-job-search-kit.md` (15m).
2. Write 3 outreach templates: one for a recruiter, one for a hiring manager, one for an engineer at the company. Keep each under 300 characters for LinkedIn connection notes (35m).
3. Add 10 more companies to the target list (total 45) (20m).
4. Clean your GitHub profile: pin the Notes API repo, add a profile README with 3 lines about your focus (10m).

**Self-check quiz:**

1. In the OAuth authorization-code flow, why does the server, not the browser, swap the code for tokens?
2. Why do you return 404 instead of 403 for another user's note?
3. What does a CORS error mean, and which side fixes it?
4. What is a CSRF attack, and how does `sameSite: "lax"` reduce it?
5. Why do you validate environment variables at startup?

### Day 6 — Advanced SQL and the DocuAsk skeleton

**Learning goal:** Use an index, a transaction, a CTE, and a window function correctly, and create the DocuAsk repo with login and PDF upload.

**Learn (≈2h50m):**

1. Lesson 3, the part on indexes and `EXPLAIN ANALYZE` (35m). Frontend analogy: an index is like a `Map` keyed by ID instead of `array.find()`; reads get fast, but every write must also update the map.
2. Lesson 3, the part on transactions and `BEGIN`/`COMMIT`/`ROLLBACK` (25m).
3. Lesson 3, the part on CTEs (`WITH`) and window functions (`ROW_NUMBER`, `RANK`, `SUM() OVER`) (35m).
4. Lesson 3 SQL problems 15–18 (45m).
5. `04-portfolio-projects.md`, Project 1: DocuAsk, the customer brief for LedgerLeaf and the architecture (20m).
6. Official docs (10m):
   - Indexes: https://www.postgresql.org/docs/16/indexes.html

**Build (≈2h50m):** DocuAsk skeleton.

1. Create a repo `docuask` with 2 folders: `api` (Express 5 + TypeScript) and `web` (Next.js App Router).
2. Copy the auth code from the Notes API into `api`: users, sessions, `requireAuth`, pino, Zod env config, migration runner.
3. Create `db/002_documents.sql`: `documents` table with `id`, `user_id`, `filename`, `mime_type`, `size_bytes`, `storage_path`, `status text not null default 'uploaded'`, `created_at`. Add an index on `user_id`.
4. Install `multer`. Add `POST /documents` that accepts one PDF up to 20 MB, stores it on disk in `uploads/`, and inserts a `documents` row. Reject other file types with 400.
5. Add `GET /documents` that lists the current user's documents.
6. In `web`, build a login page and a documents page with an upload form and a list. Call the API with `fetch(..., { credentials: "include" })`.
7. Write the document insert in a transaction: if the insert fails, delete the uploaded file.

Done when: you can log in from the Next.js page, upload a PDF, and see it in the list; a non-PDF upload returns 400; SQL problems 15–18 are solved.

**Job search (≈1h20m):**

1. Add 5 more companies to the target list (total 50). Mark the top 15 as "priority" (25m).
2. Find one recruiter or engineer at each of 5 priority companies. Save their LinkedIn URLs in the tracker (35m).
3. Read 3 job descriptions for AI engineer / FDE roles. Write down the 5 skills that appear most often. Compare them with `01-role-and-gaps.md` (20m).

**Self-check quiz:**

1. When does an index make a query slower overall?
2. What does a transaction guarantee if the second of two statements fails?
3. What does `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY created_at DESC)` return?
4. Why do you send `credentials: "include"` in the browser `fetch` call to the API?
5. Why does DocuAsk check the file type on the server even if the upload form accepts only `.pdf`?

### Day 7 — Week 1 review and catch-up

**Learning goal:** Answer all 30 Week 1 quiz questions without notes with at least 26 correct, and finish the last 2 SQL problems.

**Learn (≈1h30m):**

1. Redo the Day 1–6 self-check quizzes without notes. Mark each wrong answer (30m).
2. Reread the Lesson 1, 2, or 3 sections that match your wrong answers (25m).
3. Lesson 3 SQL problems 19–20. Then redo any 3 problems that you got wrong this week (25m).
4. Optional: Lesson 16, the introduction on what a forward deployed engineer does with customers (10m).
5. Official docs (optional): PostgreSQL `SELECT` reference: https://www.postgresql.org/docs/16/sql-select.html

**Build (≈2h):**

1. Finish any DocuAsk skeleton step from Day 6 that is not done (60m).
2. Add a setup section to the DocuAsk README: how to start Postgres, run migrations, start `api`, start `web` (20m).
3. Write the Week 1 cheat sheet in `07-revision.md`: HTTP status codes, Express middleware order, cookie flags, sessions vs JWT, 10 SQL patterns (join, left join, group by, having, CTE, window, index, transaction, upsert, pagination) (40m).

Done when: the cheat sheet is in `07-revision.md`, all 20 SQL problems are solved, and the DocuAsk skeleton runs from the README steps on a fresh terminal.

**Job search (≈1h30m):**

1. Finalize resume v1 with feedback from Day 3. Export a PDF named `Firstname-Lastname-AI-Engineer.pdf` (30m).
2. Check the tracker: 50 companies, 15 priority, contacts for 5 (15m).
3. Pick the 30 companies for Week 2 applications (5 per day for Days 8–13) and the 18 people for outreach (3 per day) (30m).
4. Practice a 60-second "tell me about yourself" answer that says you are moving from frontend to AI engineering. Record it on your phone once (15m).

**Self-check quiz:**

1. Which 3 build artifacts from Week 1 can you show a recruiter today?
2. Write the SQL to find the 3 most recent notes per user.
3. In which order do these run for one request: `express.json()`, `requireAuth`, the route handler, the error handler?
4. What is the difference between a 401 and a 403 status?
5. Why is upload metadata stored in Postgres but the PDF file stored on disk (later in object storage)?

### Week 1 quiz answers

**Day 1**

1. The method and URL (request line), the headers, and the body (optional).
2. 201 Created after create; 204 No Content after a delete with no body.
3. It parses a JSON request body into `req.body`. Without it, `req.body` is `undefined`.
4. Express runs middleware in the order you register it. An error handler registered before the routes never receives errors that the routes throw.
5. `PUT` replaces the whole resource. `PATCH` changes only the fields you send.

**Day 2**

1. A column (or set of columns) that identifies each row uniquely. You need it to update, delete, and reference one exact row.
2. Parameters stop SQL injection, because the database treats the value as data and never as SQL code.
3. It keeps a set of open database connections and lends them to queries, so each query does not pay the cost of a new connection.
4. In Postgres they perform the same. `varchar(255)` only adds a length check. Use `text` unless you need the limit.
5. `DELETE`. Without `WHERE`, it deletes every row in the table.

**Day 3**

1. `INNER JOIN` returns only rows with a match in both tables. `LEFT JOIN` returns every row from the left table, with `NULL` for columns from the right table when there is no match.
2. When the parent row (the user) is deleted, Postgres also deletes the child rows (the notes) that reference it.
3. A column can hold one foreign key. A join table holds one row per pair, so one note can have many tags and one tag can have many notes.
4. `WHERE` filters rows before grouping. `HAVING` filters groups after aggregation.
5. So each migration runs exactly once, on every machine, in the same order.

**Day 4**

1. Authentication checks who you are. Authorization checks what you are allowed to do.
2. A slow, salted hash makes brute-force guessing expensive. SHA-256 is fast, so an attacker can test billions of guesses per second.
3. `httpOnly` stops JavaScript (XSS) from reading the cookie. `secure` sends it only over HTTPS. `sameSite` stops most cross-site requests from sending it (CSRF).
4. Sessions: you can revoke one at once by deleting the row. JWT: the server can verify it without a database lookup, which helps across many services.
5. Different messages tell an attacker which emails have accounts (user enumeration).

**Day 5**

1. The swap needs the client secret. A secret in the browser is visible to anyone, so only the server can hold it.
2. A 403 tells the caller that the note exists. A 404 reveals nothing.
3. The browser blocked a cross-origin response because the server did not send the right `Access-Control-Allow-*` headers. The server fixes it.
4. Another site makes the user's browser send a request with the user's cookie. `sameSite: "lax"` does not send the cookie on cross-site `POST` requests.
5. A missing value then fails at once with a clear message, not later in the middle of a user request.

**Day 6**

1. When the table gets many writes and few reads that use the index, because every insert and update must also update the index. Small tables also gain nothing.
2. Postgres rolls back the first statement too. Either both changes are saved or neither is.
3. A row number per user, starting at 1 for that user's newest row.
4. The API runs on a different origin (port). Without `credentials: "include"`, the browser does not send or store the session cookie.
5. Anyone can call the API directly with `curl` and skip the form. The server is the only check you control.

**Day 7**

1. The Notes API repo (with tests and README), the DocuAsk skeleton (login + upload), and the solved SQL problems file.
2. `SELECT * FROM (SELECT n.*, ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY created_at DESC) AS rn FROM notes n) t WHERE rn <= 3;`
3. `express.json()`, then `requireAuth`, then the route handler, then the error handler (only if an error occurs).
4. 401: you are not logged in (no valid identity). 403: you are logged in but not allowed.
5. Databases are good for small, structured, queryable data. Large binary files make the database big and slow to back up; file storage is cheaper and built for them.

### Week 1 done when

- [ ] Notes API has 5 CRUD routes, Postgres storage, signup/login/logout, and per-user authorization.
- [ ] The cross-user authorization test passes.
- [ ] Every SQL query uses `$n` parameters.
- [ ] All 20 SQL problems from Lesson 3 are solved and saved in `sql-practice.sql`.
- [ ] DocuAsk skeleton: login from Next.js, PDF upload, document list.
- [ ] Week 1 cheat sheet is in `07-revision.md`.
- [ ] Resume v1 PDF is final and LinkedIn is updated.
- [ ] Tracker has 50 target companies, 15 marked priority.
- [ ] Week 2 list is ready: 30 companies to apply to and 18 people to contact.

## Week 2: LLM basics

Goal of the week: you can call Claude from TypeScript, stream answers to a Next.js UI, write and test prompts, get typed JSON output with Zod, and run a tool-calling loop. DocuAsk gets a streaming chat page.

From today, the job-search block has a fixed core: **5 applications + 3 outreach messages** (about 50m). The remaining 30m is interview practice.

Note: the same ideas (messages, streaming, structured output, tools) apply to OpenAI and Gemini. Only the SDK names change.

### Day 8 — LLM APIs: messages, tokens, models, cost

**Learning goal:** Make a multi-turn Claude call from TypeScript, and calculate the cost of one call from `usage` to the nearest cent.

**Learn (≈2h50m):**

1. Lesson 4, the part on what an LLM API call is: messages, roles, the system prompt, and `max_tokens` (40m). Frontend analogy: the API is stateless like a REST endpoint; you send the whole conversation every time, the same way a React component re-renders from the full state.
2. Lesson 4, the part on tokens, context windows, and pricing (35m). Use the prices from Lesson 4 (Opus 5.5 $4 / $20, Sonnet 5.5 $2 / $10, Haiku 5.5 $0.10 / $0.50 per 1M input / output tokens). Prices change; check the provider's pricing page.
3. Lesson 4, the part on model choice: when to use Opus, Sonnet, or Haiku (25m).
4. Lesson 4, the part on `stop_reason` and response content blocks (25m).
5. Official docs (45m):
   - Messages API reference: https://docs.anthropic.com/en/api/messages
   - Models overview: https://docs.anthropic.com/en/docs/about-claude/models/overview

**Build (≈2h50m):** CLI chat.

1. Create an Anthropic Console account, create an API key, and set a monthly spending limit.
2. Create a folder `llm-playground`. Set `"type": "module"` in `package.json`. Install `@anthropic-ai/sdk` and `tsx`. Put `ANTHROPIC_API_KEY` in `.env` and load it with `node --env-file=.env` or `tsx --env-file=.env`.
3. Create `src/chat.ts`:

   ```ts
   import Anthropic from "@anthropic-ai/sdk";
   import * as readline from "node:readline/promises";
   import { stdin as input, stdout as output } from "node:process";

   const client = new Anthropic(); // reads ANTHROPIC_API_KEY from env
   const rl = readline.createInterface({ input, output });
   const messages: Anthropic.MessageParam[] = [];

   while (true) {
     const text = await rl.question("you> ");
     if (text === "/exit") break;
     messages.push({ role: "user", content: text });

     const res = await client.messages.create({
       model: "claude-opus-5-5",
       max_tokens: 16000,
       system: "You are a helpful assistant. Answer in under 120 words.",
       messages,
     });

     const reply = res.content
       .filter((b): b is Anthropic.TextBlock => b.type === "text")
       .map((b) => b.text)
       .join("");
     console.log(`claude> ${reply}`);

     const cost = (res.usage.input_tokens * 4 + res.usage.output_tokens * 20) / 1_000_000;
     console.log(`[in=${res.usage.input_tokens} out=${res.usage.output_tokens} stop=${res.stop_reason} cost=$${cost.toFixed(5)}]`);

     messages.push({ role: "assistant", content: res.content });
   }
   rl.close();
   ```

4. Run it with `npx tsx --env-file=.env src/chat.ts`. Have a 5-turn conversation. Watch `input_tokens` grow on each turn.
5. Add a `/model` command that switches between `claude-opus-5-5`, `claude-sonnet-5-5`, and `claude-haiku-5-5`. Make the cost formula use the price of the current model.
6. Add a `/reset` command that clears `messages`.
7. Set `max_tokens: 50` once and ask for a long answer. Confirm that `stop_reason` is `"max_tokens"`. Set it back.

Done when: the CLI keeps context across 5 turns, prints tokens and cost per turn, and you can switch between 3 models.

**Job search (≈1h20m):**

1. Apply to 5 companies from your Week 2 list. Tailor the resume headline for each one. Log each in the tracker (40m).
2. Send 3 outreach messages from your templates. Log them (15m).
3. Interview practice: explain aloud in 2 minutes "what a token is and why context length affects cost". Record it and listen once (25m).

**Self-check quiz:**

1. Why must you send the full conversation history on every API call?
2. What does `stop_reason: "max_tokens"` tell you, and what do you do about it?
3. A call uses 2,000 input tokens and 500 output tokens on Opus 5.5. What does it cost?
4. Name one task where Haiku is a better choice than Opus.
5. Why must the API key stay on the server and never go to the browser?

### Day 9 — Streaming: from the SDK to a Next.js UI

**Learning goal:** Stream Claude's answer token by token from an Express endpoint to a Next.js page with Server-Sent Events, and stop the call when the user closes the tab.

**Learn (≈2h50m):**

1. Lesson 4, the part on streaming and stream events (45m). Frontend analogy: streaming is like a `ReadableStream` from `fetch`; you render chunks as they arrive instead of waiting for `await res.json()`.
2. Lesson 4, the part on Server-Sent Events (SSE) and the `text/event-stream` format (35m).
3. Lesson 4, the part on errors and timeouts during a stream (30m).
4. Official docs (60m):
   - Streaming messages: https://docs.anthropic.com/en/docs/build-with-claude/streaming
   - MDN Server-sent events: https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events

**Build (≈2h50m):** Streaming chat endpoint + UI.

1. In `llm-playground`, add an Express 5 server with `POST /chat/stream`. The body is `{ messages: MessageParam[] }`. Validate it with Zod.
2. Set headers `Content-Type: text/event-stream`, `Cache-Control: no-cache`, `Connection: keep-alive`. Call `res.flushHeaders()`.
3. Call `client.messages.stream({ model: "claude-opus-5-5", max_tokens: 64000, messages })`. For each `content_block_delta` event with `text_delta`, write `data: ${JSON.stringify({ text })}\n\n`.
4. After the loop, call `await stream.finalMessage()`. Send one last event with `usage` and `stop_reason`, then `data: [DONE]\n\n`, then `res.end()`.
5. Add `req.on("close", () => stream.abort())` so that a closed tab stops the call and the cost.
6. Wrap the call in `try/catch`. If an error happens after headers are sent, send an `event: error` line instead of a status code.
7. Create a Next.js page `/chat`. Use `fetch` with `POST`, then `res.body.getReader()` and `TextDecoder` to read lines and append text to state. (Native `EventSource` supports only `GET`, so you parse the stream yourself.)
8. Add a "Stop" button that calls `AbortController.abort()`.

Done when: text appears word by word in the browser, the Stop button ends the stream, and the server log shows the aborted call.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: solve 1 SQL problem from Lesson 3 again with a 15-minute timer, then explain the query aloud (25m).

**Self-check quiz:**

1. Why does streaming improve the user experience even if the total time is the same?
2. What does one SSE message look like on the wire?
3. Why can you not change the HTTP status code after the stream starts?
4. Why do you abort the Claude stream when the client disconnects?
5. Why do you read the stream with `fetch` + `getReader()` instead of `EventSource` here?

### Day 10 — Prompt engineering

**Learning goal:** Write a system prompt with role, rules, examples, and output format, and show with 10 test inputs that version 2 performs better than version 1.

**Learn (≈2h50m):**

1. Lesson 5, the part on the parts of a good prompt: role, task, context, rules, output format (40m). Frontend analogy: a system prompt is like a component's props contract; vague props give unpredictable rendering.
2. Lesson 5, the part on few-shot examples and XML tags for structure (35m).
3. Lesson 5, the part on asking the model to say "I don't know" and handling ambiguity (25m).
4. Lesson 4, the part on prompt caching with `cache_control` (30m). Frontend analogy: it is like HTTP caching of a static bundle; the stable prefix is cached, the changing part is not.
5. Official docs (40m):
   - Prompt engineering overview: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
   - Prompt caching: https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching

**Build (≈2h50m):** Prompt lab for a LedgerLeaf support-reply drafter.

1. Create `prompts/support-reply.v1.md`: a short system prompt ("You help LedgerLeaf support agents draft replies.").
2. Create `data/support-questions.json` with 10 realistic customer questions for a fintech (failed UPI payment, KYC pending, statement download, card blocked, and so on). Include 2 questions that the assistant must refuse or escalate (for example, a request to change a bank account without verification).
3. Write `src/prompt-lab.ts` that runs all 10 questions against a prompt file and saves the outputs to `out/<version>.json` with tokens and cost.
4. Write `prompts/support-reply.v2.md` with: a role, 5 numbered rules (tone, length limit, no promises about refunds, escalate KYC and fraud, say "I don't know" when unsure), 2 examples inside `<example>` tags, and an output format.
5. Run both versions. Score each output by hand from 0 to 2 against the rules. Write the totals in `out/scores.md`.
6. Add `cache_control: { type: "ephemeral" }` to the v2 system prompt block. Run twice. Print `usage.cache_read_input_tokens` to confirm the cache hit on the second run. (If the prompt is below the minimum cacheable length in the docs, add a longer policy text to it.)
7. Commit the prompts as files, so every change has a Git diff.

Done when: `out/scores.md` shows v1 and v2 totals for 10 inputs, v2 scores higher, and you have one run with `cache_read_input_tokens` greater than 0.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: explain the Notes API auth design aloud in 3 minutes: sessions, cookie flags, and the cross-user test (25m).

**Self-check quiz:**

1. Name the 5 parts of a good system prompt.
2. Why do few-shot examples help, and what is one risk of them?
3. Why do you store prompts in version-controlled files?
4. What does `usage.cache_read_input_tokens` tell you?
5. Why must the cached part of the prompt come first and stay the same?

### Day 11 — Structured output with Zod

**Learning goal:** Extract typed JSON from 20 messy support messages with `messages.parse` and a Zod schema, and report how many outputs parsed successfully.

**Learn (≈2h50m):**

1. Lesson 6, the part on why free text breaks programs and why you need structured output (25m). Frontend analogy: it is like typing an API response with Zod in a React app instead of trusting `any`.
2. Lesson 6, the part on `messages.parse` with `zodOutputFormat` and `parsed_output` (45m).
3. Lesson 6, the part on schema design: enums, nullable fields, descriptions, and "unknown" values (35m).
4. Lesson 6, the part on validation failures and retries (25m).
5. Official docs (40m):
   - Zod documentation: https://zod.dev
   - Structured outputs: https://docs.anthropic.com/en/docs/build-with-claude/structured-outputs

**Build (≈2h50m):** Support-message extractor.

1. Create `data/messages.json` with 20 messy customer messages: Hinglish, typos, missing order IDs, two issues in one message, and one angry message.
2. Define a Zod schema `TicketExtract`: `category` (enum: `delivery`, `refund`, `payment`, `account`, `product_quality`, `other`), `order_id` (string or null), `refund_requested` (boolean), `sentiment` (enum: `positive`, `neutral`, `negative`), `summary` (string, max 200 characters), `language` (string).
3. Write `src/extract.ts` that calls `client.messages.parse` with `output_config: { format: zodOutputFormat(TicketExtract) }` for each message.
4. If `parsed_output` is `null`, log the raw text and count it as a failure. Do not crash.
5. Save all results to `out/extract.json`. Print: success count, failure count, total tokens, total cost.
6. Check 20 results by hand. Write the accuracy per field in `out/extract-review.md`.
7. Run the same script with `claude-haiku-5-5`. Compare accuracy and cost in the same file.
8. Wrap it as `POST /extract` in the Express server, with the input text validated by Zod.

Done when: 20 messages produce typed results, the review file shows accuracy per field for Opus and Haiku, and `POST /extract` returns typed JSON.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: solve one easy coding problem in TypeScript (for example, group an array of objects by a key) in 20 minutes, talking aloud (25m).

**Self-check quiz:**

1. Why is "ask the model for JSON in the prompt" not enough for production?
2. What does `parsed_output === null` mean, and what do you do?
3. Why do you add an `"other"` value to the category enum?
4. Why do you make `order_id` nullable instead of required?
5. When is Haiku a good choice for extraction?

### Day 12 — Tool calling

**Learning goal:** Run a manual tool-calling loop with 3 tools against Postgres and explain each step of the loop from the logs.

**Learn (≈2h50m):**

1. Lesson 7, the part on what tool calling is: the model asks, your code runs the tool (35m). Frontend analogy: it is like a component that emits an event (`onClick`) while the parent does the real work and passes the result back as props.
2. Lesson 7, the part on tool definitions: name, description, `input_schema`, `strict` (35m).
3. Lesson 7, the part on the loop: `stop_reason: "tool_use"`, `tool_use` blocks, one user message with all `tool_result` blocks, and `is_error` (45m).
4. Lesson 7, the part on `tool_choice` and why forcing a tool on `claude-opus-5-5` returns 400 (15m).
5. Official docs (40m):
   - Tool use: https://docs.anthropic.com/en/docs/build-with-claude/tool-use

**Build (≈2h50m):** Tool-calling demo (order assistant).

1. Create an `orders` table in Postgres with 20 seeded orders: `id`, `customer_email`, `status`, `amount_inr`, `created_at`, `delivered_at`.
2. Define 3 tools with `strict: true` and `additionalProperties: false`: `get_order(order_id)`, `list_orders_by_email(email)`, `get_refund_policy()`.
3. Write `src/agent-demo.ts` with the manual loop: call `messages.create` with `tools` → if `stop_reason === "end_turn"`, print the answer and stop → push `{ role: "assistant", content: res.content }` → run each `tool_use` block → push one user message with all `tool_result` blocks.
4. Validate tool inputs with Zod before you run the SQL. On a failure or a missing order, return a `tool_result` with `is_error: true` and a short message.
5. Add a limit of 8 loop turns. Stop with an error message if the limit is reached.
6. Log each turn as JSON: turn number, tool name, input, result size, tokens.
7. Test 5 questions: one that needs no tool, one that needs 1 tool, one that needs 2 tools in a row, one with an order ID that does not exist, and one that asks to change an order (the model must say it cannot).

Done when: all 5 test questions finish without a crash, the logs show the correct tool calls, and the missing order produces an `is_error` result that the model explains to the user.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: draw the tool-calling loop on paper and explain it aloud in 2 minutes (25m).

**Self-check quiz:**

1. Who runs the tool: the model or your code?
2. If the model returns 2 `tool_use` blocks, how many user messages do you send back?
3. What does `is_error: true` do?
4. Why do you put a maximum on the number of loop turns?
5. Why does a good tool description matter as much as the code?

### Day 13 — Reliability basics and the DocuAsk chat page

**Learning goal:** Handle rate limits, timeouts, and API errors in a streaming endpoint, and ship a logged-in streaming chat page in DocuAsk that saves conversations to Postgres.

**Learn (≈2h50m):**

1. Lesson 4, the part on error types (`Anthropic.RateLimitError`, `Anthropic.BadRequestError`, `Anthropic.AuthenticationError`, `Anthropic.APIError` with `.status`) (30m).
2. Lesson 4, the part on retries, `maxRetries`, `timeout`, and backoff (30m). Frontend analogy: it is like retry logic in TanStack Query; the SDK already retries 408, 409, 429, and 5xx twice.
3. Lesson 4, the part on token counting with `client.messages.countTokens` and trimming long histories (30m).
4. Lesson 7, the remaining part on tool-call safety (read-only tools vs actions) (20m).
5. `04-portfolio-projects.md`, Project 1: DocuAsk, the chat feature requirements (20m).
6. Official docs (40m):
   - API errors: https://docs.anthropic.com/en/api/errors
   - Token counting: https://docs.anthropic.com/en/docs/build-with-claude/token-counting

**Build (≈2h50m):** DocuAsk streaming chat page.

1. Create `db/003_chat.sql`: `conversations` (`id`, `user_id`, `title`, `created_at`) and `messages` (`id`, `conversation_id`, `role`, `content text`, `input_tokens`, `output_tokens`, `created_at`).
2. Add `POST /conversations` and `GET /conversations/:id/messages`, both behind `requireAuth` and both checking ownership.
3. Add `POST /conversations/:id/stream`: save the user message, load the history, stream the answer with SSE (reuse Day 9), and save the assistant message and usage from `finalMessage()`.
4. Create the client with `new Anthropic({ maxRetries: 2, timeout: 60_000 })`. Catch the 4 error types and map them to clear SSE error events. Log `.status` with pino.
5. Before each call, run `countTokens`. If the history is above a limit you choose (for example 100,000 tokens), drop the oldest turns.
6. Add a simple per-user rate limit: at most 20 chat requests per minute. Return 429 with a clear message above the limit.
7. In `web`, build the `/chat/[id]` page: message list, input box, streaming display, Stop button.
8. For now, the chat is general. Week 3 adds document retrieval and citations.

Done when: a logged-in user can start a conversation, see a streamed answer, reload the page and see the history, and hit the rate limit with a clear 429 message.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: answer "how do you handle a 429 from an LLM provider?" aloud in 2 minutes (25m).

**Self-check quiz:**

1. Which HTTP status codes does the Anthropic SDK retry by default, and how many times?
2. Why do you save the assistant message only after `finalMessage()` returns?
3. Why do you count tokens before the call instead of after?
4. What is the difference between `RateLimitError` from the provider and the 429 that your own rate limiter returns?
5. Why must the conversation routes check ownership even though they are behind `requireAuth`?

### Day 14 — Week 2 review and catch-up

**Learning goal:** Answer all 30 Week 2 quiz questions without notes with at least 26 correct, and explain the request path of one DocuAsk chat message from browser to Claude and back.

**Learn (≈1h30m):**

1. Redo the Day 8–13 self-check quizzes without notes. Mark each wrong answer (30m).
2. Reread the Lesson 4, 5, 6, or 7 sections that match your wrong answers (40m).
3. Reread the `claude-opus-5-5` rules in Lesson 4: no `temperature`, no assistant prefill, no forced `tool_choice` (20m).
4. Official docs (optional): Messages API reference again: https://docs.anthropic.com/en/api/messages

**Build (≈2h):**

1. Finish any Day 8–13 build step that is not done (60m).
2. Move the `llm-playground` demos (CLI chat, prompt lab, extractor, tool demo) into one repo with a README that lists each demo and the command to run it (30m).
3. Write the Week 2 cheat sheet in `07-revision.md`: the 4 SDK call shapes (create, stream, parse, tools loop), error classes, retry defaults, the cost formula, the prompt checklist, and the 3 `claude-opus-5-5` rules (30m).

Done when: the cheat sheet is in `07-revision.md`, the `llm-playground` README lists 4 runnable demos, and the DocuAsk chat page works end to end.

**Job search (≈1h30m):**

1. No new applications today. Send follow-ups to Week 2 outreach messages with no reply after 5 days (20m).
2. Review the tracker: 30 applications and 18 outreach messages this week. Note the response rate (15m).
3. Pick 30 companies and 18 people for Week 3 (30m).
4. Add one line to the resume: "Built a streaming LLM chat with Claude API, Express, Postgres, and Next.js" with a GitHub link (10m).
5. Interview practice: record the 60-second "tell me about yourself" again with Week 2 projects in it (15m).

**Self-check quiz:**

1. List the 4 SDK call shapes you used this week and what each returns.
2. Trace one DocuAsk chat message from the browser to Claude and back, in 6 steps.
3. Why do you not send `temperature` in requests to `claude-opus-5-5`?
4. When do you use structured output instead of tool calling?
5. What 3 numbers do you log for every LLM call, and why?

### Week 2 quiz answers

**Day 8**

1. The API is stateless. It does not remember earlier calls, so the history must be in each request.
2. The answer was cut off at the token limit. Raise `max_tokens`, ask for a shorter answer, or continue in a new turn.
3. (2,000 × $4 + 500 × $20) / 1,000,000 = $0.008 + $0.010 = $0.018.
4. High-volume classification, routing, or LLM-as-judge scoring, where speed and cost matter more than deep reasoning.
5. Anyone can read browser code and network traffic. A leaked key lets them spend your money.

**Day 9**

1. The user sees the first words in about a second instead of waiting for the full answer, so the app feels fast.
2. A line `data: <payload>` followed by a blank line (`\n\n`).
3. The status code and headers are sent once, at the start of the response. After the first byte of the body, they are fixed.
4. The model keeps generating (and billing) tokens that nobody reads.
5. `EventSource` supports only `GET` and cannot send a JSON body. The chat request needs `POST` with the message history.

**Day 10**

1. Role, task, context, rules, output format.
2. Examples show the exact style and format you want. Risk: the model copies the examples too closely (same length, same words).
3. You can see each change as a diff, roll back a bad change, and tie eval scores to an exact version.
4. How many input tokens came from the cache. These are cheaper and faster than normal input tokens.
5. The cache matches an exact prefix. If anything early in the prompt changes, the prefix is different and the cache misses.

**Day 11**

1. The model can still return extra text, wrong field names, or invalid values. Your code then crashes or stores bad data.
2. The output did not match the schema. Log the raw text, count a failure, and retry or send it to a human queue.
3. Real messages do not always fit your categories. Without `"other"`, the model must force a wrong label.
4. Many messages have no order ID. A required field pushes the model to invent one.
5. For simple, high-volume extraction with a clear schema, where your review shows its accuracy is close to the larger model's.

**Day 12**

1. Your code. The model only returns a `tool_use` block with the name and input.
2. One user message that holds both `tool_result` blocks.
3. It tells the model that the tool failed, so it can try another way or explain the failure to the user.
4. To stop an endless loop that burns tokens and money when the model keeps calling tools.
5. The model picks tools and fills inputs only from the name, description, and schema. A vague description gives wrong calls.

**Day 13**

1. 408, 409, 429, and 5xx. It retries 2 times by default.
2. Only the final message has the complete text and the final `usage`. Saving earlier gives partial content and no token counts.
3. So you can trim the history before you send it, and avoid a 400 for a too-long request or a high bill.
4. The provider's error means your account hit Anthropic's limit. Your 429 protects your own budget and stops one user from using all capacity.
5. `requireAuth` proves who the user is. It does not prove that this conversation belongs to them.

**Day 14**

1. `messages.create` returns a full message. `messages.stream` returns an event stream and a final message. `messages.parse` returns a message with a typed `parsed_output`. The tools loop returns `tool_use` blocks until `stop_reason` is `"end_turn"`.
2. Browser sends `POST` with `credentials: "include"` → Express checks the session and ownership → saves the user message and loads history → calls `messages.stream` → writes SSE `data:` lines that the browser reads and renders → saves the final message and usage to Postgres.
3. Current models reject `temperature` and `top_p` with an error. Control effort with `output_config.effort` instead.
4. Use structured output when you only need typed data from text. Use tools when the model must decide to fetch data or take an action during the task.
5. Input tokens, output tokens, and latency (plus model name). They show cost, speed, and where to optimize.

### Week 2 done when

- [ ] The CLI chat keeps context and prints tokens and cost for 3 models.
- [ ] The streaming endpoint and Next.js page show text word by word, and Stop aborts the call.
- [ ] The prompt lab shows v1 vs v2 scores on 10 inputs, and one run has a cache hit.
- [ ] The Zod extractor handles 20 messages and reports per-field accuracy for Opus and Haiku.
- [ ] The tool-calling demo passes all 5 test questions, including the missing-order case.
- [ ] DocuAsk has a logged-in streaming chat page with saved history and a rate limit.
- [ ] Week 2 cheat sheet is in `07-revision.md`.
- [ ] 30 applications and 18 outreach messages are logged in the tracker.
- [ ] Week 3 list is ready: 30 companies and 18 people.

## Week 3: RAG and evals

Goal of the week: DocuAsk answers questions from LedgerLeaf policy PDFs with numbered citations, and you can prove its quality with an eval score on 30 question/answer pairs. This is the first project that you show in interviews.

Job-search core stays the same: **5 applications + 3 outreach messages** per day on Days 15–20, plus 30m of interview practice.

### Day 15 — Embeddings and vector search

**Learning goal:** Explain in 3 sentences what an embedding is, and run a cosine-similarity search over 50 sentences in Postgres with pgvector that returns the correct top result for 8 of 10 test queries.

**Learn (≈2h50m):**

1. Lesson 8, the part on what an embedding is and why similar meanings give close vectors (40m). Frontend analogy: an embedding is like a color in RGB space; "navy" and "blue" are near each other, "orange" is far away. Embeddings do the same for meaning, with 1024 numbers instead of 3.
2. Lesson 8, the part on cosine distance and top-k search (30m).
3. Lesson 8, the part on embedding providers: Voyage AI `voyage-3.5` (1024 dimensions) as the default, OpenAI `text-embedding-3-small` (1536 dimensions) as the alternative, and why you keep one `embed(texts: string[])` wrapper (25m). Anthropic has no embeddings endpoint.
4. Lesson 8, the part on pgvector: the `vector` type, distance operators, and HNSW indexes (35m).
5. Official docs (40m):
   - pgvector README: https://github.com/pgvector/pgvector
   - Voyage AI embeddings: https://docs.voyageai.com/docs/embeddings

**Build (≈2h50m):** Embeddings in DocuAsk.

1. Create a Voyage AI account and put `VOYAGE_API_KEY` in `.env`. Add it to the Zod env schema.
2. Create `api/src/embed.ts` with `embed(texts: string[], inputType: "document" | "query"): Promise<number[][]>`. Call `https://api.voyageai.com/v1/embeddings` with plain `fetch`, model `voyage-3.5`. Send at most 64 texts per request. Throw a clear error on a non-200 status.
3. Create `db/004_vector.sql`: `CREATE EXTENSION IF NOT EXISTS vector;` and a `chunks` table: `id`, `document_id` (foreign key, `on delete cascade`), `user_id`, `chunk_index int`, `content text`, `page int`, `embedding vector(1024)`.
4. Write `api/scripts/vector-demo.ts`: embed 50 short sentences about payments, KYC, cards, and loans; insert them; then embed 10 test queries and run `ORDER BY embedding <=> $1::vector LIMIT 3`. Pass the vector as `JSON.stringify(vec)`.
5. Print the top 3 results and their distances for each query. Mark each top-1 result as correct or wrong.
6. Add an HNSW index: `CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);`. Run `EXPLAIN` on the search query and note whether it uses the index.

Done when: `embed()` works for both input types, the demo returns the correct top-1 sentence for at least 8 of 10 queries, and the HNSW index exists.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: explain "what is an embedding" to a non-technical customer in 90 seconds, with no jargon (25m).

**Self-check quiz:**

1. What does it mean when two embeddings have a small cosine distance?
2. Why must the query and the documents use the same embedding model?
3. Why do you keep the provider call inside one `embed()` wrapper?
4. What does the `<=>` operator compute in pgvector?
5. What does an HNSW index trade away to get faster search?

### Day 16 — Chunking and the ingestion pipeline

**Learning goal:** Turn an uploaded PDF into page-tagged chunks with embeddings in Postgres, and explain why you chose your chunk size and overlap.

**Learn (≈2h50m):**

1. Lesson 9, the part on the RAG pipeline: ingest, retrieve, generate (30m). Frontend analogy: ingestion is like a build step that pre-computes static data; retrieval and generation are like the runtime request.
2. Lesson 9, the part on text extraction from PDFs and cleaning (headers, footers, broken lines) (30m).
3. Lesson 9, the part on chunking strategies: fixed size, by heading, overlap, and metadata (45m).
4. Lesson 9, the part on ingestion status, retries, and re-ingestion when a document changes (25m).
5. `04-portfolio-projects.md`, Project 1: DocuAsk, the dataset section for LedgerLeaf (15m).
6. Official docs (25m):
   - pgvector README, the sections on storing and querying vectors: https://github.com/pgvector/pgvector

**Build (≈2h50m):** DocuAsk ingestion pipeline.

1. Collect 10–15 policy PDFs for the LedgerLeaf demo, as described in Project 1 in `04-portfolio-projects.md`.
2. Install a PDF text library (for example `unpdf`). Write `extractPages(path): Promise<{ page: number; text: string }[]>`.
3. Write `chunkPages(pages)`: split by paragraph, then join paragraphs into chunks of about 800 tokens with about 100 tokens of overlap. Estimate tokens as characters / 4. Keep the page number of the chunk's first paragraph.
4. Write `ingestDocument(documentId)`: set `status = 'processing'` → extract → chunk → `embed(chunks, "document")` in batches → insert all chunks in one transaction → set `status = 'ready'`. On any error, set `status = 'failed'` and log the error with pino.
5. Call `ingestDocument` after the upload response is sent (do not make the user wait). Log the start and end time.
6. Show the status (`uploaded`, `processing`, `ready`, `failed`) on the documents page. Poll every 3 seconds while a document is `processing`.
7. Add `POST /documents/:id/reingest` that deletes the old chunks and runs ingestion again.

Done when: all your PDFs reach `ready`, the `chunks` table has rows with page numbers and non-null embeddings, and a broken PDF shows `failed` without stopping the server.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: answer "how would you choose a chunk size?" aloud in 2 minutes (25m).

**Self-check quiz:**

1. What goes wrong if chunks are too large? What goes wrong if they are too small?
2. Why do you add overlap between chunks?
3. Why do you store the page number with each chunk?
4. Why do you insert all chunks of one document in one transaction?
5. Why does ingestion run after the upload response is sent?

### Day 17 — Retrieval, answer generation, and citations

**Learning goal:** Answer a question from retrieved chunks with `[n]` citation markers, reject any citation number that was not in the context, and answer "I don't know" when the documents do not contain the answer.

**Learn (≈2h50m):**

1. Lesson 9, the part on the retrieval step: embed the query, top-k, and filter by user (30m).
2. Lesson 9, the part on the grounded prompt: number the chunks, ask for `[n]` markers, and require "I don't know" when the context is not enough (45m). Frontend analogy: citation markers are like `key` props; each one must point to an item that really exists in the list.
3. Lesson 9, the part on citation validation and showing sources in the UI (35m).
4. Lesson 9, the short part on Claude's built-in citations with document blocks (`citations: { enabled: true }`) as an option (20m).
5. Official docs (40m):
   - Citations: https://docs.anthropic.com/en/docs/build-with-claude/citations
   - Prompt engineering overview (reread the parts on clear instructions): https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview

**Build (≈2h50m):** DocuAsk `/ask` with citations.

1. Write `retrieve(userId, question, k = 6)`: embed the question with `inputType: "query"`, then select the top 6 chunks for this user only, with filename and page.
2. Build the context as numbered blocks: `[1] (policy-kyc.pdf, page 4)\n<chunk text>`.
3. Write the system prompt: answer only from the context, put `[n]` after each claim, and reply exactly "I don't know based on the documents." when the context is not enough.
4. Stream the answer with SSE (reuse Day 13). After `finalMessage()`, extract all `[n]` markers with a regex.
5. Validate: remove or flag any `n` that is not between 1 and the number of chunks. Log the count of invalid markers.
6. Send a final SSE event with the sources list: `n`, filename, page, and the first 200 characters of the chunk.
7. In the chat UI, render `[n]` as clickable markers that show the source below the answer.
8. Save the retrieved chunk IDs with each assistant message, so you can debug answers later.
9. Test 10 questions: 7 answerable and 3 not answerable from the PDFs.

Done when: answerable questions show correct citations that open the right source, the 3 unanswerable questions return the "I don't know" reply, and invalid markers are logged and not shown as links.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: draw the DocuAsk architecture (upload → ingest → chunks → retrieve → generate → cite) and explain it aloud in 3 minutes (25m).

**Self-check quiz:**

1. Why do you filter retrieval by `user_id`?
2. Why do you number the chunks in the prompt?
3. What do you do with a `[9]` marker when you sent only 6 chunks?
4. Why do you want an exact "I don't know" sentence instead of any refusal wording?
5. Why do you save the retrieved chunk IDs with each answer?

### Day 18 — Better retrieval: hybrid search and filters

**Learning goal:** Combine vector search and Postgres full-text search with reciprocal rank fusion, and measure on 10 questions whether the hybrid search finds the right chunk more often than vector search alone.

**Learn (≈2h50m):**

1. Lesson 9, the part on why vector search misses exact terms (policy numbers, product codes, acronyms) (25m).
2. Lesson 9, the part on keyword search with Postgres full-text search (`tsvector`, `tsquery`, `ts_rank`) (35m). Frontend analogy: keyword search is like the browser's Ctrl+F; vector search is like asking a colleague who understands what you mean.
3. Lesson 9, the part on hybrid search and reciprocal rank fusion (RRF) (35m).
4. Lesson 9, the part on metadata filters and reranking (25m).
5. Official docs (50m):
   - PostgreSQL full-text search: https://www.postgresql.org/docs/16/textsearch.html
   - pgvector README, the hybrid search section: https://github.com/pgvector/pgvector

**Build (≈2h50m):** Hybrid retrieval in DocuAsk.

1. Create `db/005_fts.sql`: add `content_tsv tsvector GENERATED ALWAYS AS (to_tsvector('english', content)) STORED` to `chunks`, and a GIN index on it.
2. Write `keywordSearch(userId, question, k = 20)` with `websearch_to_tsquery` and `ts_rank`.
3. Change vector search to return the top 20.
4. Write `rrf(lists, k = 60)`: score = sum of `1 / (60 + rank)` over both lists. Return the top 6.
5. Add an optional `documentIds` filter to `/ask`, so a user can limit the question to selected documents. Add checkboxes in the UI.
6. Write 10 test questions, each with the expected filename and page. Include 3 questions with exact terms (for example a policy code or a fee amount).
7. Write `scripts/compare-retrieval.ts` that runs vector-only and hybrid on the 10 questions and prints the hit rate at 6 (expected chunk in the top 6) for each.

Done when: the comparison script prints both hit rates, hybrid is equal or better on the 3 exact-term questions, and the document filter works.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: answer "a customer says the bot cannot find policy LL-204. How do you debug it?" aloud in 3 minutes (25m).

**Self-check quiz:**

1. Give one example query where keyword search beats vector search.
2. What does a generated `tsvector` column save you from doing in code?
3. How does reciprocal rank fusion combine two ranked lists?
4. Why do you fetch 20 results from each search but send only 6 to the model?
5. What does a reranker do, and what does it cost?

### Day 19 — Evals, part 1: the eval set and retrieval metrics

**Learning goal:** Build an eval set of 30 question/answer pairs with expected sources, and compute the retrieval hit rate at 6 for DocuAsk with one command.

**Learn (≈2h50m):**

1. Lesson 12, the part on why LLM apps need evals and what "vibe checks" miss (25m). Frontend analogy: an eval set is like a Jest test suite for the model's behavior; you run it after every prompt or retrieval change, the same way you run tests after a refactor.
2. Lesson 12, the part on building a golden dataset: realistic questions, expected answers, expected sources, and unanswerable cases (40m).
3. Lesson 12, the part on retrieval metrics: hit rate at k and mean reciprocal rank (MRR) (35m).
4. Lesson 12, the part on eval hygiene: fixed dataset version, one change at a time, and saved results (25m).
5. Official docs (45m):
   - Define success criteria: https://docs.anthropic.com/en/docs/test-and-evaluate/define-success
   - Develop test cases: https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests

**Build (≈2h50m):** DocuAsk eval set and retrieval eval.

1. Create `evals/dataset.v1.json` with exactly 30 items: `{ id, question, expected_answer, expected_sources: [{ filename, page }], answerable: boolean }`.
2. Make the 30 items cover: 15 direct fact questions, 6 questions that need 2 chunks, 4 exact-term questions, and 5 questions that the PDFs cannot answer.
3. Write each `expected_answer` from the PDFs yourself. Do not let the model write the expected answers.
4. Write `evals/run-retrieval.ts`: for each answerable item, run the hybrid `retrieve()` and check whether any expected source is in the top 6. Compute hit rate at 6 and MRR.
5. Save results to `evals/results/<date>-retrieval.json` with the dataset version, the retrieval settings (chunk size, overlap, k), and the metrics.
6. Add `npm run eval:retrieval`.
7. Read every miss. Write one line per miss in `evals/notes.md` with the cause (bad chunk boundary, missing term, wrong page, or bad question).

Done when: the dataset has exactly 30 items (25 answerable, 5 unanswerable), `npm run eval:retrieval` prints hit rate at 6 and MRR, and every miss has a one-line cause in `evals/notes.md`.

**Job search (≈1h20m):**

1. Apply to 5 companies. Log them (40m).
2. Send 3 outreach messages. Log them (15m).
3. Interview practice: answer "how do you know your RAG system works?" aloud in 2 minutes, using your real hit-rate number (25m).

**Self-check quiz:**

1. Why must you write the expected answers yourself instead of asking the model?
2. Why does the eval set include unanswerable questions?
3. What is the difference between hit rate at 6 and MRR?
4. Why do you save the retrieval settings with each result file?
5. Why do you change only one setting between two eval runs?

### Day 20 — Evals, part 2: LLM-as-judge, the eval score, and the README

**Learning goal:** Compute one DocuAsk eval score from answer correctness, citation validity, and correct refusals over 30 items, compare 2 chunk sizes, and publish the score in the README.

**Learn (≈2h50m):**

1. Lesson 12, the part on LLM-as-judge: a rubric, structured output for the verdict, and a cheaper judge model (`claude-haiku-5-5`) (40m).
2. Lesson 12, the part on judge reliability: check 10 judge verdicts by hand, and fix the rubric when the judge disagrees with you (25m).
3. Lesson 12, the part on combining metrics into one score and tracking it over time (25m).
4. Lesson 12, the part on regression checks in CI (20m).
5. `04-portfolio-projects.md`, Project 1: DocuAsk, the README and demo requirements (20m).
6. Official docs (40m):
   - Develop test cases (reread the grading parts): https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests
   - Zod documentation (reread the object and enum parts for the judge schema): https://zod.dev

**Build (≈2h50m):** DocuAsk answer eval, score, and README.

1. Write `evals/run-answers.ts`: for each of the 30 items, run the full `/ask` pipeline without streaming and save the answer, the citations, and the chunk IDs.
2. Define a Zod schema `Verdict`: `{ correct: "yes" | "partial" | "no", reason: string }`. Call `claude-haiku-5-5` with `messages.parse` and a rubric that compares the answer with `expected_answer`.
3. Compute 3 metrics: answer correctness (yes = 1, partial = 0.5, no = 0) over the 25 answerable items; citation validity (share of answers whose markers are all valid and point to an expected source); refusal accuracy (share of the 5 unanswerable items that return the "I don't know" reply).
4. Compute the eval score as the mean of the 3 metrics, as a percentage. Save it with the dataset version and settings.
5. Check 10 judge verdicts by hand. If you disagree with more than 2, change the rubric and run again.
6. Re-ingest with a second chunk size (for example 400 tokens with 50 overlap). Run both evals. Keep the better setting.
7. Write the DocuAsk README: the LedgerLeaf problem in 3 sentences, an architecture diagram (Mermaid), setup steps, the eval table (settings, hit rate at 6, MRR, the 3 metrics, eval score), known limits, and next steps.
8. Record a 2-minute screen video or GIF: upload, ask, click a citation. Link it in the README.

Done when: `npm run eval:answers` prints the 3 metrics and one eval score, the README shows the eval table for 2 chunk sizes, and the demo video is linked.

**Job search (≈1h20m):**

1. Apply to 5 companies. Mention the DocuAsk eval score in each cover note (40m).
2. Send 3 outreach messages with the DocuAsk GitHub link (15m).
3. Interview practice: present DocuAsk in 3 minutes as if to LedgerLeaf's head of compliance: problem, demo, eval score, limits (25m).

**Self-check quiz:**

1. Why can you use Haiku as the judge but not as a way to write expected answers?
2. Why do you check judge verdicts by hand?
3. How do you calculate citation validity?
4. Why does a smaller chunk size sometimes give a better score and sometimes a worse one?
5. Which 5 things must the DocuAsk README show to a hiring manager?

### Day 21 — Week 3 review, catch-up, and first mock interview

**Learning goal:** Answer all 30 Week 3 quiz questions without notes with at least 26 correct, and complete one 45-minute mock interview about DocuAsk.

**Learn (≈1h30m):**

1. Redo the Day 15–20 self-check quizzes without notes. Mark each wrong answer (30m).
2. Reread the Lesson 8, 9, or 12 sections that match your wrong answers (40m).
3. Read the RAG and evals questions in `05-interview-prep.md` (20m).
4. Official docs (optional): pgvector README, the indexing section: https://github.com/pgvector/pgvector

**Build (≈2h):**

1. Finish any Day 15–20 build step that is not done (60m).
2. Fix the top 2 causes of misses from `evals/notes.md`. Run both evals again and add the new row to the README table (30m).
3. Write the Week 3 cheat sheet in `07-revision.md`: the RAG pipeline in 6 steps, chunking rules, pgvector SQL, RRF formula, the grounded prompt rules, the citation check, and the 3 eval metrics with the eval score formula (30m).

Done when: the cheat sheet is in `07-revision.md`, the README shows at least 2 eval rows, and DocuAsk runs from the README steps.

**Job search (≈1h30m):**

1. No new applications today. Send follow-ups to outreach messages with no reply after 5 days (15m).
2. Review the tracker: 60 applications and 36 outreach messages in total. Note replies and interviews (15m).
3. Mock interview: ask a friend, or use Claude as the interviewer with a written role-play prompt, for 45 minutes: 10m about you, 20m DocuAsk deep dive, 15m RAG questions from `05-interview-prep.md`. Write down 3 weak answers (45m).
4. Pick 30 companies and 18 people for Week 4 (15m).

**Self-check quiz:**

1. Describe the DocuAsk pipeline from upload to cited answer in 6 steps.
2. What is your current DocuAsk eval score, and which of the 3 metrics is lowest?
3. Name 2 changes that can raise retrieval hit rate.
4. What is one limit of LLM-as-judge?
5. Which 3 weak answers from the mock interview do you fix first, and how?

### Week 3 quiz answers

**Day 15**

1. The two texts have similar meanings.
2. Each model makes its own vector space. Vectors from different models cannot be compared.
3. You can switch providers (Voyage to OpenAI) by changing one file, like swapping a fetch wrapper in a frontend app.
4. The cosine distance between two vectors (smaller means more similar).
5. Some accuracy: it is an approximate search and can miss a true nearest neighbor. It also uses more memory and slower inserts.

**Day 16**

1. Too large: the chunk mixes topics, retrieval is less precise, and the prompt costs more. Too small: the chunk loses context and the answer misses parts.
2. So that a sentence or idea split at a chunk boundary still appears whole in at least one chunk.
3. To show the source page in the citation, so the user can check the answer.
4. So that a failure leaves no half-ingested document. Either all chunks are saved or none.
5. Extraction and embedding take seconds or minutes. The user gets a quick response and sees the status change.

**Day 17**

1. So one user never sees chunks from another user's documents.
2. The model needs short, unique labels to cite. Numbers let your code check each citation.
3. Treat it as invalid: remove it or flag it, do not show it as a link, and log it.
4. Your code and your evals can detect an exact sentence reliably. Free wording is hard to detect.
5. To debug a wrong answer later: you can see whether retrieval or generation failed.

**Day 18**

1. A query for an exact code like "LL-204" or a fee like "₹590", which embeddings do not represent precisely.
2. Computing and updating the search vector yourself on every insert or update. Postgres keeps it in sync.
3. Each chunk gets `1 / (60 + rank)` from each list it appears in. The scores are added, and the chunks are sorted by the total.
4. A wider first search gives fusion more candidates. Sending only the top 6 keeps the prompt short, cheap, and focused.
5. It scores each (query, chunk) pair with a more accurate model to reorder candidates. It adds latency and cost per query.

**Day 19**

1. The model can be wrong in the same way the system is wrong. The expected answers must be the ground truth from the documents.
2. To test that the system says "I don't know" instead of inventing an answer.
3. Hit rate at 6 checks only whether a correct source is in the top 6. MRR also rewards a correct source at a higher rank (1 / rank of the first correct result).
4. So you know which settings produced which numbers and can compare runs.
5. If you change two settings at once, you cannot tell which one caused the change in the score.

**Day 20**

1. Judging compares two given texts, which a small model does well. Expected answers are the ground truth and must be correct, so a human writes them.
2. The judge can be wrong or too lenient. Hand checks show whether you can trust its numbers.
3. Count the answers whose citation markers are all valid and point to an expected source, then divide by the number of answerable items.
4. Smaller chunks are more precise for single facts but lose context for answers that need surrounding text. The best size depends on the documents and questions.
5. The customer problem, the architecture, the setup steps, the eval table with the score, and a demo video or GIF.

**Day 21**

1. Upload the PDF → extract text per page → chunk with overlap → embed and store in pgvector → hybrid retrieve the top 6 for the question → generate an answer with validated `[n]` citations.
2. Use your own number from `npm run eval:answers` and name the lowest of the 3 metrics.
3. Two of: hybrid search, a better chunk size or overlap, metadata filters, a reranker, cleaner text extraction.
4. One of: the judge can be biased toward long answers, it can disagree with humans, or its verdicts can change when you change the judge prompt.
5. Name your 3 answers. For each, write a better answer in `07-revision.md` and say it aloud 3 times.

### Week 3 done when

- [ ] `embed()` wraps Voyage AI `voyage-3.5` and can be swapped in one file.
- [ ] DocuAsk ingests 10–15 PDFs into page-tagged chunks with embeddings and shows the ingestion status.
- [ ] `/ask` streams answers with validated `[n]` citations and replies "I don't know" when the documents do not answer.
- [ ] Hybrid search (vector + full-text + RRF) is in place, with a comparison against vector-only search.
- [ ] `evals/dataset.v1.json` has exactly 30 items (25 answerable, 5 unanswerable).
- [ ] `npm run eval:retrieval` and `npm run eval:answers` print the metrics and one eval score.
- [ ] The DocuAsk README shows the eval table, an architecture diagram, setup steps, and a demo video.
- [ ] Week 3 cheat sheet is in `07-revision.md`.
- [ ] 60 applications and 36 outreach messages in total are logged, and one mock interview is done.
