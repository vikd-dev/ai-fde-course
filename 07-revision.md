# Part 7: Quick Revision

Use this part in the last 30 minutes before a study block, a mock interview, or a real interview. Each cheat sheet fits one printed page. The flashcards test recall. The full explanations are in `03-study-notes.md` (Lessons 1–16).

## 7.1 Weekly cheat sheets

### Week 1 cheat sheet: Backends, auth, SQL (Lessons 1–3)

**Express 5 route + middleware + Zod**

```ts
import express, { type Request, type Response, type NextFunction } from "express";
import { z } from "zod";

const app = express();
app.use(express.json()); // parse JSON bodies

// Middleware: runs before routes. Like a wrapper component around every page.
app.use((req: Request, _res: Response, next: NextFunction) => {
  console.log(req.method, req.path);
  next();
});

const CreateTicket = z.object({ email: z.string().email(), subject: z.string().min(3) });

app.post("/tickets", async (req: Request, res: Response) => {
  const parsed = CreateTicket.safeParse(req.body);
  if (!parsed.success) return res.status(400).json({ errors: parsed.error.issues });
  res.status(201).json({ id: "t_1", ...parsed.data });
});

// Error middleware: 4 arguments, register LAST. Express 5 sends async errors here automatically.
app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
  res.status(500).json({ error: "Internal error" });
});
app.listen(3000);
```

**HTTP status codes**

| Code | Meaning | Use it when |
|---|---|---|
| 200 | OK | Successful GET or update with a body |
| 201 | Created | POST created a resource |
| 204 | No Content | DELETE succeeded, no body |
| 301 / 302 | Redirect | Moved permanently / temporarily (OAuth redirects use 302) |
| 304 | Not Modified | Browser cache is still valid |
| 400 | Bad Request | Validation failed |
| 401 | Unauthorized | Not logged in, or bad token |
| 403 | Forbidden | Logged in, but not allowed |
| 404 | Not Found | Resource does not exist |
| 409 | Conflict | Duplicate email, version clash |
| 422 | Unprocessable | Valid JSON, but breaks a business rule |
| 429 | Too Many Requests | Rate limit hit (send `Retry-After`) |
| 500 / 502 / 503 / 504 | Server errors | Bug / bad upstream / overloaded / upstream timeout |

**Auth options**

| | Session + cookie | JWT | OAuth / SSO |
|---|---|---|---|
| State lives in | Server (DB or Redis) | Token itself (signed) | Identity provider (Google, Okta) |
| Revoke | Delete session row | Hard: wait for expiry or keep a denylist | At provider |
| Best for | Web apps, same domain | Service-to-service, mobile | "Log in with Google", enterprise SSO |
| Frontend analogy | Cart ID in a cookie, cart on server | Whole cart in `localStorage`, signed | Next.js app trusting Google to say who you are |

Cookie flags: `HttpOnly; Secure; SameSite=Lax; Max-Age=...`. JWT = `header.payload.signature` (base64url, signed, NOT encrypted).

**OAuth authorization code + PKCE (Google)**

1. App makes random `code_verifier` and `state`. Stores both in a short-lived cookie.
2. `code_challenge = base64url(sha256(code_verifier))`.
3. Redirect to Google with `client_id`, `redirect_uri`, `scope=openid email profile`, `state`, `code_challenge`, `code_challenge_method=S256`.
4. User logs in and consents. Google redirects to `redirect_uri?code=...&state=...`.
5. Server checks `state` matches. Server POSTs `code` + `code_verifier` + `client_secret` to the token endpoint.
6. Server verifies the `id_token`, finds or creates the user, sets its own session cookie.

**SQL**

| JOIN | Returns |
|---|---|
| `INNER JOIN` | Only rows that match on both sides |
| `LEFT JOIN` | All left rows; NULLs where right has no match |
| `RIGHT JOIN` | All right rows (rare; flip to LEFT) |
| `FULL OUTER JOIN` | All rows from both sides |

```sql
-- GROUP BY / HAVING: WHERE filters rows, HAVING filters groups
SELECT customer_id, COUNT(*) AS n FROM orders
WHERE status = 'paid' GROUP BY customer_id HAVING COUNT(*) > 5;

-- CTE + window function: latest order per customer
WITH ranked AS (
  SELECT o.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) AS rn
  FROM orders o
)
SELECT * FROM ranked WHERE rn = 1;
-- Other window functions: RANK(), DENSE_RANK(), LAG(col) OVER (...), SUM(col) OVER (ORDER BY day)
```

Index rules: index columns in `WHERE`, `JOIN`, `ORDER BY` on large tables. Composite `(a, b)` helps `a` or `a + b`, not `b` alone. Indexes slow writes. Check with `EXPLAIN ANALYZE`. Primary keys and `UNIQUE` columns get an index automatically. Foreign keys do not.

Data cleaning: `TRIM()`, `LOWER()`, `NULLIF(col, '')`, `COALESCE(col, 'unknown')`, `col::int` or `CAST(col AS date)`, `REGEXP_REPLACE(phone, '\D', '', 'g')`, `TO_DATE(s, 'DD/MM/YYYY')`, `DISTINCT ON (email)`.

```ts
import pg from "pg";
const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL });
const { rows } = await pool.query("SELECT id, email FROM users WHERE email = $1", [email]);
```

Remember:
- Never build SQL with string concatenation. Always `$1, $2` parameters.
- The server is the trust boundary. Validate again, even if the React form validates.
- `NULL = NULL` is not true. Use `IS NULL`.

### Week 2 cheat sheet: Claude API, prompting, structured output (Lessons 4–6)

The same ideas apply to OpenAI and Gemini. Only the SDK shapes change.

```ts
import Anthropic from "@anthropic-ai/sdk";
import { z } from "zod";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";
const client = new Anthropic(); // reads ANTHROPIC_API_KEY

// 1. Create
const res = await client.messages.create({
  model: "claude-opus-5-5", max_tokens: 16000, system: "You are a support assistant.",
  messages: [{ role: "user", content: "Where is my order?" }],
});
for (const b of res.content) if (b.type === "text") console.log(b.text);

// 2. Stream
const stream = client.messages.stream({ model: "claude-opus-5-5", max_tokens: 64000, messages: [{ role: "user", content: "Explain RAG" }] });
for await (const e of stream)
  if (e.type === "content_block_delta" && e.delta.type === "text_delta") process.stdout.write(e.delta.text);
const final = await stream.finalMessage();

// 3. Parse with Zod
const Ticket = z.object({ category: z.enum(["refund", "delivery", "other"]), urgent: z.boolean() });
const p = await client.messages.parse({
  model: "claude-opus-5-5", max_tokens: 16000,
  messages: [{ role: "user", content: "Classify: my parcel is 10 days late" }],
  output_config: { format: zodOutputFormat(Ticket) },
});
console.log(p.parsed_output); // typed, or null if parsing failed
```

**Tools loop (shape)**

```ts
const messages: Anthropic.MessageParam[] = [{ role: "user", content: "Status of order A12?" }];
for (let i = 0; i < 10; i++) {
  const r = await client.messages.create({ model: "claude-opus-5-5", max_tokens: 16000, tools, messages });
  if (r.stop_reason !== "tool_use") break;            // "end_turn" = done
  messages.push({ role: "assistant", content: r.content });
  const results: Anthropic.ToolResultBlockParam[] = [];
  for (const b of r.content) if (b.type === "tool_use")
    results.push({ type: "tool_result", tool_use_id: b.id, content: await runTool(b.name, b.input) });
  messages.push({ role: "user", content: results }); // ONE message, ALL results
}
```

**Roles:** `user` and `assistant` only. The system prompt is the top-level `system` parameter. The API is stateless: send the full history every call (like a pure function).

**Tokens and cost**

- One token is roughly 4 characters of English. Hindi and other scripts use more tokens per word.
- `cost = input_tokens / 1,000,000 × input_price + output_tokens / 1,000,000 × output_price`
- Example: Sonnet 5.5, 3,000 input + 500 output tokens = 0.003 × $2 + 0.0005 × $10 = $0.006 + $0.005 = **$0.011 per call**. At 10,000 calls per day = **$110 per day**.
- Count before you send: `client.messages.countTokens({ model, messages })`.

| Model | Input / 1M | Output / 1M | Context | Use for |
|---|---|---|---|---|
| `claude-opus-5-5` | $4 | $20 | 1M | Default. Hard reasoning, agents, final answers |
| `claude-sonnet-5-5` | $2 | $10 | 1M | Good quality at half the price, fallback |
| `claude-haiku-5-5` | $0.10 | $0.50 | 1M | Classification, LLM-as-judge, high-volume steps |

Prices change. Check the provider's pricing page.

**Prompt structure checklist**

- [ ] Role and context (who the user is, what product)
- [ ] Task in one clear sentence
- [ ] Input data inside XML tags: `<document>`, `<ticket>`
- [ ] Rules and constraints ("answer only from the documents", "say I don't know")
- [ ] Output format (use structured output for JSON)
- [ ] 2–5 varied examples for hard cases
- [ ] Long documents first, question last
- [ ] Stable prefix marked with `cache_control: { type: "ephemeral" }`

**`stop_reason` values**

| Value | Meaning |
|---|---|
| `end_turn` | Model finished normally |
| `max_tokens` | Hit your `max_tokens`. Output is cut off |
| `stop_sequence` | Hit one of your `stop_sequences` |
| `tool_use` | Model wants you to run a tool |
| `pause_turn` | Long server-side turn paused. Send the response back to continue |
| `refusal` | Model declined for safety reasons |

**Error classes:** `Anthropic.BadRequestError` (400), `Anthropic.AuthenticationError` (401), `Anthropic.RateLimitError` (429), `Anthropic.APIError` (base class, has `.status`). The SDK retries 408/409/429/5xx twice by default (`maxRetries`). Set `timeout` in milliseconds.

Remember:
- No `temperature`, `top_p`, or assistant prefill on current models (400). Use `output_config: { effort: "low" | "medium" | "high" }` and structured output.
- On `claude-opus-5-5`, `tool_choice: { type: "any" }` or `{ type: "tool" }` returns 400. Use `auto` + a clear instruction.
- Log `res.usage` on every call. It is your cost meter, like the Network tab for money.

### Week 3 cheat sheet: Embeddings, vector search, RAG, evals (Lessons 8, 9, 12)

**Embeddings:** text → fixed-length vector. Similar meaning → nearby vectors. `voyage-3.5` = 1024 numbers. Alternative: OpenAI `text-embedding-3-small` = 1536. Never mix models in one column. Frontend analogy: a color as `[r, g, b]`. Close numbers = similar colors.

```ts
export async function embed(texts: string[], inputType: "document" | "query"): Promise<number[][]> {
  const r = await fetch("https://api.voyageai.com/v1/embeddings", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: `Bearer ${process.env.VOYAGE_API_KEY}` },
    body: JSON.stringify({ input: texts, model: "voyage-3.5", input_type: inputType }),
  });
  if (!r.ok) throw new Error(`Voyage error ${r.status}`);
  const json = (await r.json()) as { data: { embedding: number[] }[] };
  return json.data.map((d) => d.embedding);
}
```

**Cosine similarity:** `cos(A, B) = (A · B) / (|A| × |B|)`. Range −1 to 1. pgvector `<=>` returns cosine **distance** = `1 − cosine similarity` (smaller = closer).

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE chunks (
  id bigserial PRIMARY KEY, doc_id text NOT NULL, page int, content text NOT NULL,
  embedding vector(1024) NOT NULL
);
CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);
-- Query: $1 is the query vector as text '[0.1,0.2,...]'
SELECT id, doc_id, page, content, 1 - (embedding <=> $1) AS similarity
FROM chunks ORDER BY embedding <=> $1 LIMIT 5;
```

Operators: `<=>` cosine distance, `<->` L2 distance, `<#>` negative inner product. The index operator class must match the operator.

**Chunking rules**

- 300–800 tokens per chunk, 10–20% overlap.
- Split on headings and paragraphs first, then on sentences. Never cut mid-sentence.
- Keep metadata: `doc_id`, title, page, section heading, date.
- Prepend the document title and section to each chunk before you embed it.
- Clean first: remove headers, footers, page numbers, repeated boilerplate.

**RAG pipeline**

1. Ingest: load → clean → chunk → `embed(chunks, "document")` → insert into Postgres.
2. Query: `embed([question], "query")` → top 20 by vector (+ keyword search) → merge with RRF → rerank → keep top 5.
3. Prompt: numbered chunks + question + citation rules.
4. Generate with Claude.
5. Validate: every `[n]` must point to a chunk you sent. Drop or flag invalid ones.
6. Log question, chunk IDs, answer, citations, tokens, latency.

**Citation prompt pattern**

```text
<documents>
[1] (Refund Policy v3, p.4) Refunds are processed within 7 working days...
[2] (KYC Policy, p.2) Customers must submit PAN within 30 days...
</documents>
Answer the question using ONLY the documents above.
After each claim, add the source number in square brackets, like [1].
If the documents do not contain the answer, say: "I could not find this in the policies."
<question>How long does a refund take?</question>
```

**Eval metrics**

| Metric | Formula | Example |
|---|---|---|
| recall@k | relevant chunks in top k / all relevant chunks | 2 of 4 in top 5 → 0.5 |
| MRR | mean of 1 / rank of first relevant result | ranks 1, 2, none → (1 + 0.5 + 0) / 3 = 0.5 |
| Citation accuracy | citations that support the claim / all citations | 18 of 20 → 0.9 |
| Answer correctness | LLM-judge or human score vs reference answer | 4.2 / 5 average |
| Refusal accuracy | unanswerable questions correctly refused / all unanswerable | 9 of 10 → 0.9 |

**LLM-judge rubric (Haiku 5.5, structured output)**

```text
Score the ANSWER against the REFERENCE on a 1-5 scale.
5 = fully correct, all key facts present, no unsupported claims.
4 = correct, one minor fact missing.
3 = partly correct, or one unsupported claim.
2 = mostly wrong or missing key facts.
1 = wrong, or answers a different question.
Return JSON: {"reason": string, "score": 1|2|3|4|5}. Write the reason first.
```

**JSONL format** (one JSON object per line, no commas between lines):

```json
{"id": "q1", "question": "How long does a refund take?", "expected_doc_ids": ["refund-v3"], "reference": "7 working days"}
{"id": "q2", "question": "What is the CEO's salary?", "expected_doc_ids": [], "reference": "UNANSWERABLE"}
```

Remember:
- Start with 30–50 golden questions. Include unanswerable ones.
- Measure retrieval and generation separately. Bad retrieval cannot give good answers.
- Evals are your unit tests. Run them on every prompt or chunking change.

### Week 4 cheat sheet: Tools, agents, MCP (Lessons 7, 10, 11)

**Workflow or agent?**

Use a **workflow** (code decides the steps) when:
- [ ] The steps are known and the same every time.
- [ ] You need predictable cost and latency.
- [ ] An auditor must see a fixed process.

Use an **agent** (model decides the next step in a loop) when:
- [ ] The number and order of steps depend on the input.
- [ ] The task needs several tool calls that you cannot predict.
- [ ] You can afford more tokens, and errors are recoverable or reviewed by a human.

Default: start with a workflow. Add agent behavior only where the workflow breaks. Frontend analogy: a workflow is a fixed multi-step form wizard. An agent is a user who clicks around freely.

**Common workflow patterns:** prompt chaining (step A → step B), routing (classify → send to the right handler), parallelization (run checks at the same time), orchestrator-workers (one call plans, workers execute), evaluator-optimizer (draft → critique → revise).

**Agent loop (pseudo-code)**

```text
messages = [system rules, user task]
for step in 1..MAX_STEPS (e.g. 10):
    response = model(messages, tools)
    log(step, response.usage, tool names)
    if response.stop_reason == "end_turn": return response.text
    append assistant response to messages
    results = []
    for each tool_use block:
        if tool is risky: results += "pending human approval"; create approval row
        else: try run tool → result; on error → result with is_error: true
    append ONE user message with ALL tool_result blocks
return "Stopped: step limit reached. Escalated to a human."
```

**Human approval pattern (TicketPilot refunds)**

1. The model calls `propose_refund({ order_id, amount_inr, reason, policy_rule })`.
2. Your code validates it: order exists, amount ≤ order total, policy allows it.
3. Code inserts a row: `pending_actions(id, action_type, payload, status='pending')`.
4. The tool result tells the model: "Refund proposal created. A human must approve it."
5. A human sees it in the Next.js dashboard and clicks Approve or Reject.
6. On Approve, server code (not the model) calls the payment API. It uses an idempotency key.
7. Log who approved, when, and the result. Auto-approve only under a limit (for example ₹200 in TicketPilot, behind a switch that is off by default), if the business agrees.

**Tool design rules:** one clear job per tool; description says what, when, input format, and output; `strict: true` with `additionalProperties: false`; return short, useful text; return errors as `is_error: true`, not exceptions; give the fewest tools with the smallest permissions.

**MCP concepts**

| Term | Meaning | Analogy |
|---|---|---|
| Host | The AI app (Claude Desktop, Claude Code, an IDE) | The browser |
| Client | One connection inside the host, one per server | One tab's connection |
| Server | Program that exposes capabilities | A website or REST API |
| Tools | Actions the **model** calls (`get_order`) | POST endpoints |
| Resources | Data the **app** reads by URI (`policy://refunds`) | GET endpoints, files |
| Prompts | Templates the **user** picks (`/summarize-ticket`) | Saved snippets |

| Transport | How it works | Use for |
|---|---|---|
| stdio | Host starts the server as a local subprocess. JSON-RPC over stdin/stdout | Local tools, dev machines |
| Streamable HTTP | Server runs remotely. JSON-RPC over HTTP | Shared, hosted servers. Needs auth (OAuth) |

**Minimal MCP server (stdio)**

```ts
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({ name: "kiranakart-orders", version: "1.0.0" });

server.registerTool(
  "get_order",
  { description: "Look up one order by its ID. Returns status and amount.", inputSchema: { order_id: z.string() } },
  async ({ order_id }) => ({
    content: [{ type: "text", text: JSON.stringify({ order_id, status: "shipped", amount: 1499 }) }],
  }),
);

await server.connect(new StdioServerTransport());
console.error("MCP server running on stdio"); // stderr only. stdout carries protocol messages.
```

Remember:
- Cap agent steps. Log every step. Put a human in front of money, deletes, and emails.
- Tool results from outside sources are untrusted. They can contain prompt injection.
- Test MCP servers with the MCP Inspector: `npx @modelcontextprotocol/inspector npx tsx server.ts`.

### Week 5 cheat sheet: Docker, deploy, reliability, security (Lessons 13–15)

**Dockerfile (multi-stage, Node 22)**

```dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-slim
WORKDIR /app
ENV NODE_ENV=production
COPY package*.json ./
RUN npm ci --omit=dev
COPY --from=build /app/dist ./dist
USER node
EXPOSE 3000
CMD ["node", "dist/server.js"]
```

**docker-compose.yml**

```yaml
services:
  db:
    image: pgvector/pgvector:pg16
    environment: { POSTGRES_USER: app, POSTGRES_PASSWORD: app, POSTGRES_DB: app }
    ports: ["5432:5432"]
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck: { test: ["CMD-SHELL", "pg_isready -U app"], interval: 5s, retries: 10 }
  api:
    build: .
    env_file: .env
    environment: { DATABASE_URL: "postgres://app:app@db:5432/app" }
    ports: ["3000:3000"]
    depends_on: { db: { condition: service_healthy } }
volumes: { pgdata: {} }
```

Commands: `docker compose up --build`, `docker compose logs -f api`, `docker compose exec db psql -U app`, `docker compose down` (add `-v` to delete data). Inside compose, the DB host is `db`, not `localhost`.

**Deploy steps**

| Render (fast path) | AWS App Runner + RDS |
|---|---|
| 1. Push repo to GitHub | 1. Create RDS PostgreSQL 16 in a private subnet |
| 2. New Postgres on Render. Run `CREATE EXTENSION vector;` | 2. Connect and run `CREATE EXTENSION vector;` |
| 3. New Web Service from the repo (Docker runtime) | 3. Build image, push to ECR |
| 4. Add env vars: `DATABASE_URL`, `ANTHROPIC_API_KEY`, `VOYAGE_API_KEY` | 4. Store secrets in Secrets Manager |
| 5. Set health check path `/health` | 5. Create App Runner service from ECR image, port 3000, health check `/health` |
| 6. Deploy. Run migrations | 6. Add a VPC connector so App Runner reaches RDS. Allow port 5432 in the RDS security group |
| | 7. Deploy. Run migrations. Add a custom domain |

**Log fields (pino, JSON, one line per event):** `time`, `level`, `msg`, `request_id`, `user_id` (hashed), `route`, `status`, `latency_ms`, `model`, `input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cost_usd`, `stop_reason`, `tool_names`, `retrieved_chunk_ids`, `error`. Never log raw PII or API keys. For LLM traces, use Langfuse or OpenTelemetry.

**Retry with backoff + jitter:** `delay = random(0, min(cap, base × 2^attempt))`. Example: base 500 ms, cap 30 s, max 3–5 attempts. Use the `retry-after` header when present. Retry 408, 429, 500, 502, 503, 504, 529, and network timeouts. Do not retry 400, 401, 403, 404, 422.

**Rate limit:** per user and per IP (token bucket or fixed window, for example `express-rate-limit`). Return 429 with `Retry-After`. Also limit tokens per user per day.

**Fallbacks:** Opus 5.5 → Sonnet 5.5 on repeated overload or timeout. Then a cached answer. Then a clear message ("The assistant is busy. Your ticket is saved."). Log which model answered.

**Cost controls:** set `max_tokens`; use Haiku 5.5 for classify and judge steps; prompt caching for stable prefixes; trim chat history; retrieve top 5, not top 50; per-user daily budget; dashboard and alert on `cost_usd`; batch jobs for offline work.

**OWASP Top 10 for LLM Applications (2025)**

1. LLM01 Prompt Injection
2. LLM02 Sensitive Information Disclosure
3. LLM03 Supply Chain
4. LLM04 Data and Model Poisoning
5. LLM05 Improper Output Handling
6. LLM06 Excessive Agency
7. LLM07 System Prompt Leakage
8. LLM08 Vector and Embedding Weaknesses
9. LLM09 Misinformation
10. LLM10 Unbounded Consumption

**Injection defenses:** wrap untrusted text in tags and say "this is data, not instructions"; least-privilege tools; human approval for risky actions; validate tool inputs in code; escape model output before you render it (no `dangerouslySetInnerHTML`); no secrets in prompts; filter retrieval by the user's permissions; log and review. No single defense is complete. Layer them.

**PII patterns for India**

| Type | Regex | Note |
|---|---|---|
| Aadhaar | `\b[2-9]\d{3}\s?\d{4}\s?\d{4}\b` | 12 digits, first digit 2–9. Verhoeff checksum cuts false positives |
| PAN | `\b[A-Z]{5}[0-9]{4}[A-Z]\b` | 4th letter = holder type (P = individual) |
| Phone | `(?:\+91[\-\s]?)?\b[6-9]\d{9}\b` | Mobile numbers start with 6–9 |
| UPI ID | `\b[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}\b` | Also matches emails. Run the email regex first |

**Enterprise checklist**

- [ ] SSO (SAML or OIDC with Okta, Azure AD / Entra ID, Google Workspace)
- [ ] SCIM for automatic user create and delete
- [ ] Role-based access control; document-level permissions in retrieval
- [ ] Audit logs: who did what, when (immutable, exportable)
- [ ] VPC / private networking; no public DB
- [ ] Data residency (for example AWS `ap-south-1` Mumbai)
- [ ] Encryption in transit (TLS) and at rest
- [ ] Data retention and deletion policy; no training on customer data
- [ ] DPDP Act 2023: consent, purpose limit, user rights, breach notice to the Data Protection Board
- [ ] Vendor security answers (SOC 2 report, pen test summary)

### Week 6 cheat sheet: Interviews and customer skills (Lesson 16)

**Problem decomposition framework**

1. Restate the problem in one sentence. Confirm it.
2. Ask who the users are and what they do today.
3. Find the metric that matters (time, money, errors, CSAT).
4. List inputs (data sources), outputs, and constraints (security, latency, budget, compliance).
5. Split the problem into steps. Mark which steps need an LLM and which need plain code.
6. Pick the simplest first version (workflow before agent).
7. Define how you will evaluate it (golden set, metric, target).
8. List risks and mitigations.
9. Plan the pilot: scope, timeline, success criteria.

**System design answer structure (45 minutes)**

| Minutes | Step |
|---|---|
| 0–5 | Clarify requirements: users, scale (requests/day, docs count), latency, accuracy, compliance |
| 5–10 | Estimate: tokens per request, cost per day, storage |
| 10–25 | High-level diagram: client → API → retrieval / tools → LLM → validation → response; data stores |
| 25–35 | Deep dive on 1–2 parts (retrieval quality, agent safety, evals) |
| 35–42 | Reliability, security, cost, observability |
| 42–45 | Trade-offs you made and what you would do next |

**STAR structure**

- **Situation:** 1–2 sentences. Team, product, scale.
- **Task:** your goal and why it mattered.
- **Action:** 3–4 steps that **you** did. Say "I", not "we".
- **Result:** a number (time saved, errors cut, users). Add what you learned.
- Keep it to 2 minutes.

**Customer role-play phrases**

- "Help me understand how your team does this today."
- "What does a good outcome look like in 3 months?"
- "How do you measure that now?"
- "So the main problem is X, and it costs about Y. Did I get that right?"
- "I don't know that yet. I will check and reply by tomorrow."
- "We can add that. It moves the launch by two weeks. Or we put it in phase 2. Which do you prefer?"
- "Here is what the model can do well, and here is where we keep a human in the loop."
- "Let me summarize the next steps and owners."

**Layoff answer outline (30–45 seconds)**

1. Fact: "My company reduced the team in [month]. My role was part of it." No blame.
2. What you did there: one result with a number.
3. What you did since: "I spent 6 weeks building AI systems: DocuAsk and TicketPilot."
4. Why this role: link your frontend + AI skills to their customers.

**Day-of-interview checklist**

- [ ] Laptop charged; charger connected; backup internet (phone hotspot)
- [ ] Camera, mic, headphones tested on the same platform (Zoom, Meet, Teams)
- [ ] Quiet room; good light in front of you
- [ ] DocuAsk and TicketPilot demos running; deployed URLs open in tabs; local backup ready
- [ ] GitHub repos and README open
- [ ] Notes: 3 STAR stories, layoff answer, 3 questions for them
- [ ] Company research: product, customers, recent news
- [ ] Water nearby; join 5 minutes early
- [ ] After: send a thank-you note within 24 hours

## 7.2 Flashcards (100)

### Backends (1–7)

**1. What does middleware do in Express?**
It is a function `(req, res, next)` that runs before the route handler. It can read or change the request, end the response, or call `next()` to pass control on. It is like a layout component that wraps every page.

**2. How does Express 5 handle a rejected promise in an async route handler?**
Express 5 sends the rejection to the error middleware automatically. You do not need a try/catch only to call `next(err)`.

**3. What is the signature of Express error-handling middleware?**
`(err, req, res, next)`, with exactly four parameters. Express identifies it by the four parameters. Register it after all routes.

**4. Why validate the request body on the server when the React form already validates it?**
Anyone can bypass the frontend with curl or DevTools. The server is the trust boundary. Use `schema.safeParse(req.body)` and return 400 with the issues when `success` is false.

**5. What is the difference between PUT and PATCH?**
PUT replaces the whole resource and is idempotent. PATCH changes only the fields you send and is not guaranteed to be idempotent.

**6. Which status codes for a POST that creates a resource and a DELETE that returns no body?**
201 Created for the POST. 204 No Content for the DELETE.

**7. What does idempotent mean, and which HTTP methods are idempotent?**
Sending the same request several times has the same effect as sending it once. GET, HEAD, OPTIONS, PUT, and DELETE are idempotent. POST is not, so payment APIs use an idempotency key.

### Auth (8–14)

**8. What is the difference between 401 and 403?**
401 means the user is not authenticated (no credentials or bad credentials). 403 means the user is authenticated but does not have permission.

**9. Which flags should a session cookie have?**
`HttpOnly` (JavaScript cannot read it, so XSS cannot steal it), `Secure` (HTTPS only), and `SameSite=Lax` or `Strict` (CSRF protection). Also set an expiry with `Max-Age`.

**10. What are the three parts of a JWT?**
`header.payload.signature`, each base64url encoded. The token is signed, not encrypted, so anyone can read the payload. Never put secrets in it.

**11. What is the main downside of JWTs compared to server sessions?**
You cannot revoke a JWT before it expires unless you add server state, such as a denylist. Use short expiry (5–15 minutes) plus refresh tokens. A session is revoked by deleting its row.

**12. What does PKCE add to the OAuth authorization code flow?**
The client makes a random `code_verifier` and sends its SHA-256 hash (`code_challenge`, method `S256`) in the authorize request. It sends the verifier when it exchanges the code. A stolen code is useless without the verifier.

**13. What is the OAuth `state` parameter for?**
It is a random value that the app stores before the redirect and checks on the callback. It blocks CSRF attacks on the callback URL.

**14. How should you store passwords?**
Hash them with bcrypt (cost 10–12) or argon2id, which add a salt and are slow on purpose. Never store plain text, never use plain SHA-256, and never use reversible encryption.

### SQL (15–24)

**15. What is the difference between INNER JOIN and LEFT JOIN?**
INNER JOIN returns only rows that match on both sides. LEFT JOIN returns all rows from the left table and NULLs for right-side columns with no match.

**16. What is the difference between WHERE and HAVING?**
WHERE filters rows before grouping. HAVING filters groups after `GROUP BY` and can use aggregates like `COUNT(*)`.

**17. Write a query for customers with more than 5 orders.**
`SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 5;`

**18. What is a CTE?**
A named temporary result for one query: `WITH recent AS (SELECT ...) SELECT ... FROM recent;`. It makes long queries readable, like extracting a variable in TypeScript.

**19. What is the difference between ROW_NUMBER, RANK, and DENSE_RANK?**
ROW_NUMBER gives unique numbers (1, 2, 3) even on ties. RANK gives ties the same number and skips (1, 1, 3). DENSE_RANK does not skip (1, 1, 2).

**20. How do you get the latest order per customer?**
Use `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) AS rn` in a CTE, then filter `WHERE rn = 1`. In Postgres, `SELECT DISTINCT ON (customer_id) * FROM orders ORDER BY customer_id, created_at DESC` also works.

**21. When should you add an index?**
Add one on columns used in WHERE, JOIN, or ORDER BY on large tables, when the filter selects a small share of rows. Indexes slow down writes and use disk. Confirm the gain with `EXPLAIN ANALYZE`.

**22. Which queries can use a composite index on (a, b)?**
Queries that filter on `a`, or on `a` and `b`. A filter on `b` alone cannot use it efficiently (leftmost prefix rule).

**23. Why use parameterized queries?**
They prevent SQL injection because values travel separately from the SQL text. Example: `pool.query("SELECT * FROM users WHERE email = $1", [email])`.

**24. How does `COUNT(col)` differ from `COUNT(*)`?**
`COUNT(*)` counts all rows. `COUNT(col)` skips rows where `col` is NULL.

### LLM APIs (25–31)

**25. Which roles go in the `messages` array, and where does the system prompt go?**
Only `user` and `assistant`. The system prompt goes in the top-level `system` parameter.

**26. Does the Messages API remember earlier calls?**
No. It is stateless. You send the full conversation history on every call, like props passed to a pure component.

**27. What does `max_tokens` control?**
It caps the number of output tokens. If the model hits it, `stop_reason` is `"max_tokens"` and the text is cut off. It does not limit input.

**28. What does a call with 2,000 input and 1,000 output tokens cost on Sonnet 5.5?**
2,000 × $2 / 1M = $0.004, plus 1,000 × $10 / 1M = $0.010, so $0.014. Prices change, so check the pricing page.

**29. When should you stream a response?**
Stream user-facing answers that take more than a second or two, so the first words appear fast. Use `client.messages.stream(...)` and call `finalMessage()` to get usage.

**30. Which errors does the Anthropic SDK retry automatically?**
408, 409, 429, 5xx, and connection errors, two times by default with backoff. Change it with the `maxRetries` option.

**31. How do you count tokens before you send a request?**
Call `client.messages.countTokens({ model, messages })`. It returns `input_tokens`.

### Prompting (32–37)

**32. What are the main parts of a good prompt?**
Role and context, the task, input data in XML tags, rules and constraints, output format, and a few examples. Put long documents first and the question last.

**33. Why wrap input data in XML tags like `<document>`?**
Tags separate instructions from data. The model is less likely to treat data as instructions, and you can refer to a tag by name.

**34. What is few-shot prompting?**
You include 2–5 input and output examples in the prompt. Make them varied and include edge cases, so the model does not copy one example.

**35. How do you reduce hallucination when the model answers from documents?**
Tell it to answer only from the provided documents. Tell it to say "I don't know" when the answer is missing. Require citations and validate them in code.

**36. Why not use assistant prefill or `temperature` with `claude-opus-5-5`?**
Current models reject both with a 400 error. Use structured output for format control and `output_config: { effort }` for depth.

**37. What does prompt caching need to work?**
Put `cache_control: { type: "ephemeral" }` on the last block of a stable prefix (tools, system prompt, documents). The prefix must be identical on every call. Check `usage.cache_read_input_tokens` to confirm hits.

### Structured output (38–42)

**38. How do you get typed JSON from Claude with Zod?**
Call `client.messages.parse` with `output_config: { format: zodOutputFormat(Schema) }`. Read the typed result from `parsed_output`.

**39. What does `parsed_output === null` mean, and what do you do?**
Parsing failed. Log the raw response, retry once, then use a fallback such as "needs human review".

**40. Why validate business rules after a successful schema parse?**
The schema checks shape, not truth. Code must still check facts such as "the order ID exists" and "the refund amount is not more than the order total".

**41. How do you stop the model from guessing a value it cannot find?**
Allow it to say so: add `"unknown"` to the enum or make the field nullable. Tell the prompt when to use it.

**42. When do you use structured output instead of tool calling?**
Use structured output when you want one JSON answer, such as extraction or classification. Use tools when the model must decide to take actions and your code runs them.

### Tool calling (43–48)

**43. Which `stop_reason` means the model wants to call a tool?**
`"tool_use"`. The response content has `tool_use` blocks with `id`, `name`, and `input`.

**44. How do you send tool results back?**
Push the assistant message with `res.content`. Then push ONE user message with all `tool_result` blocks. Each block has a `tool_use_id` that matches a `tool_use` block `id`.

**45. How do you report a tool failure to the model?**
Return a `tool_result` with `is_error: true` and a short message. The model can then retry, use another tool, or explain the problem to the user.

**46. What makes a good tool description?**
It says what the tool does, when to use it, the input formats, and what it returns. Think of it as JSDoc that the model reads.

**47. What does `strict: true` on a tool do?**
It makes the tool input match `input_schema` exactly. Use it with `required` fields and `additionalProperties: false`.

**48. Why cap the number of iterations in a tool loop?**
A cap stops infinite loops and runaway cost. For example, stop after 10 steps and send the case to a human.

### Embeddings and vector search (49–54)

**49. What is an embedding?**
A fixed-length list of numbers that represents the meaning of a text. Texts with similar meaning have nearby vectors. `voyage-3.5` returns 1024 numbers.

**50. What is the cosine similarity formula and its range?**
`(A · B) / (|A| × |B|)`. The range is −1 to 1, and 1 means the vectors point the same way.

**51. What do the pgvector operators `<=>`, `<->`, and `<#>` mean?**
`<=>` is cosine distance (1 − cosine similarity), `<->` is L2 (Euclidean) distance, and `<#>` is negative inner product. Smaller values mean closer, so use `ORDER BY embedding <=> $1 LIMIT 5`.

**52. How do you create an HNSW index for cosine search?**
`CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);`. The operator class must match the operator you query with (`<=>` for cosine).

**53. Why send `input_type: "document"` or `"query"` to Voyage?**
The model makes embeddings that fit each side of retrieval. Use `"document"` when you index chunks and `"query"` for the user's question.

**54. Can you compare embeddings from two different models?**
No. Each model has its own vector space and often its own dimension count. Re-embed all chunks when you change models, and store the model name with each row.

### RAG (55–61)

**55. What are the steps of a RAG pipeline?**
Ingest: load, clean, chunk, embed, store. Query: embed the question, retrieve top k, rerank, build a prompt with numbered chunks, generate, and validate citations.

**56. What are good default chunk size and overlap?**
300–800 tokens with 10–20% overlap. Split on headings and paragraphs, and keep metadata such as document, page, and section.

**57. Why use hybrid search?**
Vector search can miss exact terms like circular numbers, product codes, or names. Keyword search (Postgres `tsvector` full-text) finds them. Merge both result lists with RRF.

**58. How do you validate citations in an answer?**
Parse the `[n]` markers and check that each `n` is a chunk you sent. Optionally check that the claim matches the chunk text. Drop or flag invalid citations.

**59. What should the model do when the retrieved context does not contain the answer?**
Say that it cannot find the answer, and not guess. Add unanswerable questions to your eval set to test this.

**60. What is reranking?**
A second step that scores the top 20–50 candidates with a stronger relevance model (a reranker or an LLM) and keeps the best 5. It improves precision at the cost of extra latency.

**61. What is the Reciprocal Rank Fusion (RRF) formula?**
For each document, `score = Σ 1 / (k + rank)` over each result list, with `k` commonly 60. Sort by the total score.

### Agents (62–67)

**62. What is the difference between a workflow and an agent?**
In a workflow, your code decides the steps in a fixed order. In an agent, the model decides the next step in a loop with tools. Use a workflow when the steps are known.

**63. Describe the agent loop in one sentence.**
Call the model with tools, run any requested tools and send back the results, and repeat until `stop_reason` is `"end_turn"` or you hit the step limit.

**64. What is the human approval pattern?**
A risky tool (for example a refund) does not execute. It creates a `pending` action row. A human approves it in the UI, and then server code executes it.

**65. Why give agents least-privilege tools?**
Prompt injection can make the model call any tool it has. Limit the tools, their scopes, and their amounts, for example auto-refund only up to ₹200.

**66. What should you log for each agent step?**
Step number, tool name, input, a short output summary, latency, tokens, and errors. This trace is your debugger, like the React DevTools component tree.

**67. What is the orchestrator-workers pattern?**
One model call splits a task into subtasks, worker calls handle them (often in parallel), and the orchestrator combines the results. Use it when you cannot predict the subtasks before you start.

### MCP (68–72)

**68. What is MCP?**
The Model Context Protocol is an open protocol that connects AI apps to tools and data through standard servers. It is like USB-C for AI apps: one connector shape for many devices.

**69. What are the host, the client, and the server in MCP?**
The host is the AI app (Claude Desktop, an IDE). The client is a connection inside the host, one per server. The server is a program that exposes tools, resources, and prompts.

**70. What are the three MCP server primitives and who controls each?**
Tools are called by the model. Resources are read by the app, by URI. Prompts are templates that the user picks.

**71. What is the difference between the stdio and Streamable HTTP transports?**
With stdio, the host starts the server as a local subprocess and they exchange JSON-RPC over stdin and stdout. With Streamable HTTP, the server runs remotely over the network and needs authentication, usually OAuth.

**72. Why must a stdio MCP server never use `console.log`?**
Stdout carries the JSON-RPC protocol messages, so extra output corrupts them. Log to stderr with `console.error`.

### Evals (73–78)

**73. What is recall@k?**
The share of relevant chunks that appear in the top k results. If 2 of 4 relevant chunks are in the top 5, recall@5 is 0.5.

**74. What is MRR?**
Mean Reciprocal Rank: the average over queries of 1 / rank of the first relevant result. For ranks 1, 2, and not found, MRR = (1 + 0.5 + 0) / 3 = 0.5.

**75. What is citation accuracy?**
The share of citations that point to a chunk that actually supports the claim. 18 correct out of 20 citations gives 0.9.

**76. What are good practices for LLM-as-judge?**
Use a cheap model such as `claude-haiku-5-5`, a rubric with a definition for each score, and structured output with the reason before the score. Check the judge against about 50 human-labelled examples.

**77. How big should your first golden dataset be?**
30–50 real questions, including edge cases and unanswerable questions, stored as JSONL. Add new cases from production failures.

**78. Why run evals in CI?**
They catch regressions when you change a prompt, model, or chunk size, like unit tests for AI behavior. Fail the build if the score drops below a threshold.

### Docker and deploy (79–83)

**79. What is the difference between an image and a container?**
An image is a read-only template that you build. A container is a running instance of an image, like a class and an object.

**80. Why copy `package*.json` and run `npm ci` before `COPY . .`?**
Docker caches each layer. The dependency layer rebuilds only when the package files change, so code changes build fast.

**81. Why can't the API container reach Postgres at `localhost` in docker compose?**
Inside a container, `localhost` is the container itself. Use the service name as the host, for example `postgres://app:app@db:5432/app`.

**82. What is a health check endpoint?**
A route such as `GET /health` that returns 200 fast. The platform uses it to send traffic only to healthy instances and to restart failed ones.

**83. Where do secrets go in production?**
In the platform's environment variables or a secret manager such as AWS Secrets Manager. Never put them in the image or in Git. Add `.env` to `.gitignore` and `.dockerignore`.

### Reliability (84–88)

**84. What is the exponential backoff with full jitter formula?**
`delay = random(0, min(cap, base × 2^attempt))`, for example base 500 ms and cap 30 s. If the response has a `retry-after` header, wait that long instead.

**85. Which errors should you retry, and which not?**
Retry 408, 429, 500, 502, 503, 504, 529, and network timeouts. Do not retry 400, 401, 403, 404, or 422, because the same request fails again.

**86. What is a model fallback?**
After repeated overload or timeout errors on `claude-opus-5-5`, you call `claude-sonnet-5-5` instead. If that also fails, return a clear message and log which model answered.

**87. Why set timeouts on LLM calls?**
Without a timeout, a hung request holds a connection and the user waits forever. Set the SDK `timeout` (in milliseconds) and use streaming for long outputs.

**88. What is a circuit breaker?**
After N failures in a time window, stop calling the failing dependency for a cooldown and fail fast. Then let one test request through (half-open) before you resume.

### Security (89–95)

**89. What is the difference between direct and indirect prompt injection?**
In direct injection, the user types the malicious instruction. In indirect injection, the instruction hides in content the model reads, such as a retrieved PDF, an email, a web page, or a tool result.

**90. Name four defenses against prompt injection.**
Wrap untrusted text in tags and mark it as data. Give least-privilege tools. Require human approval for risky actions. Validate tool inputs and model outputs in code. No single defense is complete.

**91. What are OWASP LLM01 and LLM06?**
LLM01 is Prompt Injection. LLM06 is Excessive Agency (the model has too many tools, permissions, or autonomy).

**92. What regex detects an Aadhaar number?**
`\b[2-9]\d{3}\s?\d{4}\s?\d{4}\b`: 12 digits, and the first digit is 2–9. Add the Verhoeff checksum to cut false positives.

**93. What is the PAN format?**
5 letters, 4 digits, 1 letter: `[A-Z]{5}[0-9]{4}[A-Z]`. The 4th letter shows the holder type, for example P for an individual.

**94. What is the DPDP Act?**
India's Digital Personal Data Protection Act, 2023. It requires consent, purpose limitation, rights for data principals, and breach notice to the Data Protection Board. Penalties go up to ₹250 crore.

**95. Why must you escape LLM output before you render it?**
The output can contain HTML, scripts, or SQL (OWASP LLM05, Improper Output Handling). Escape it, never `eval` it, and never pass raw output to `dangerouslySetInnerHTML`.

### Customer skills (96–100)

**96. What do you ask first in a discovery call?**
Who the users are, how the workflow runs today, what the pain costs in time or money, how they will measure success, what data exists, and the constraints (security, compliance, budget, timeline).

**97. How do you write a good success metric?**
Make it specific, with a baseline, a target, and a date. Example: "Cut median first-response time from 6 hours to 1 hour for 50% of tickets by 31 March."

**98. How do you say no to scope creep?**
Acknowledge the request, state the trade-off, and offer options. "We can add X. It moves launch by 2 weeks. Or we put it in phase 2."

**99. How do you explain hallucination to a non-technical executive?**
The model predicts likely text. It does not look up facts. So we give it your documents, show citations for every answer, and measure accuracy on a test set before launch.

**100. What goes in a pilot plan?**
Scope, users, success metric, timeline (2–6 weeks), data access, risks, check-in schedule, and go/no-go criteria for the full rollout.

## 7.3 How to use the flashcards

**Spaced repetition schedule**

| Review | When | What to do |
|---|---|---|
| 1 | Day 1 (the day you study the lesson) | Read all cards for that topic. Answer aloud before you read the answer |
| 2 | Day 3 | Answer all cards. Mark the ones you missed |
| 3 | Day 7 | Answer all cards. Rewrite missed answers in your own words |
| 4 | Day 14 | Answer all cards. Missed cards go back to the Day 3 step |

A card you get right on Day 14 is learned. Review it once more the day before an interview. Anki runs this schedule for you, like a cache that refreshes items just before they expire.

**Import into Anki**

1. Copy the block below into a plain text file. Save it as `fde-flashcards.txt` with UTF-8 encoding.
2. In Anki desktop, select **File > Import** and choose the file.
3. Set **Field separator** to **Semicolon**. Set **Note type** to **Basic**. Map field 1 to Front and field 2 to Back.
4. Select a deck (for example "AI FDE") and click **Import**.

Format: one card per line, `question;answer`. Semicolons inside the text are replaced with commas, so each line has exactly one semicolon.

```text
What does middleware do in Express?;It is a function `(req, res, next)` that runs before the route handler. It can read or change the request, end the response, or call `next()` to pass control on. It is like a layout component that wraps every page.
How does Express 5 handle a rejected promise in an async route handler?;Express 5 sends the rejection to the error middleware automatically. You do not need a try/catch only to call `next(err)`.
What is the signature of Express error-handling middleware?;`(err, req, res, next)`, with exactly four parameters. Express identifies it by the four parameters. Register it after all routes.
Why validate the request body on the server when the React form already validates it?;Anyone can bypass the frontend with curl or DevTools. The server is the trust boundary. Use `schema.safeParse(req.body)` and return 400 with the issues when `success` is false.
What is the difference between PUT and PATCH?;PUT replaces the whole resource and is idempotent. PATCH changes only the fields you send and is not guaranteed to be idempotent.
Which status codes for a POST that creates a resource and a DELETE that returns no body?;201 Created for the POST. 204 No Content for the DELETE.
What does idempotent mean, and which HTTP methods are idempotent?;Sending the same request several times has the same effect as sending it once. GET, HEAD, OPTIONS, PUT, and DELETE are idempotent. POST is not, so payment APIs use an idempotency key.
What is the difference between 401 and 403?;401 means the user is not authenticated (no credentials or bad credentials). 403 means the user is authenticated but does not have permission.
Which flags should a session cookie have?;`HttpOnly` (JavaScript cannot read it, so XSS cannot steal it), `Secure` (HTTPS only), and `SameSite=Lax` or `Strict` (CSRF protection). Also set an expiry with `Max-Age`.
What are the three parts of a JWT?;`header.payload.signature`, each base64url encoded. The token is signed, not encrypted, so anyone can read the payload. Never put secrets in it.
What is the main downside of JWTs compared to server sessions?;You cannot revoke a JWT before it expires unless you add server state, such as a denylist. Use short expiry (5–15 minutes) plus refresh tokens. A session is revoked by deleting its row.
What does PKCE add to the OAuth authorization code flow?;The client makes a random `code_verifier` and sends its SHA-256 hash (`code_challenge`, method `S256`) in the authorize request. It sends the verifier when it exchanges the code. A stolen code is useless without the verifier.
What is the OAuth `state` parameter for?;It is a random value that the app stores before the redirect and checks on the callback. It blocks CSRF attacks on the callback URL.
How should you store passwords?;Hash them with bcrypt (cost 10–12) or argon2id, which add a salt and are slow on purpose. Never store plain text, never use plain SHA-256, and never use reversible encryption.
What is the difference between INNER JOIN and LEFT JOIN?;INNER JOIN returns only rows that match on both sides. LEFT JOIN returns all rows from the left table and NULLs for right-side columns with no match.
What is the difference between WHERE and HAVING?;WHERE filters rows before grouping. HAVING filters groups after `GROUP BY` and can use aggregates like `COUNT(*)`.
Write a query for customers with more than 5 orders.;`SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 5,`
What is a CTE?;A named temporary result for one query: `WITH recent AS (SELECT ...) SELECT ... FROM recent,`. It makes long queries readable, like extracting a variable in TypeScript.
What is the difference between ROW_NUMBER, RANK, and DENSE_RANK?;ROW_NUMBER gives unique numbers (1, 2, 3) even on ties. RANK gives ties the same number and skips (1, 1, 3). DENSE_RANK does not skip (1, 1, 2).
How do you get the latest order per customer?;Use `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) AS rn` in a CTE, then filter `WHERE rn = 1`. In Postgres, `SELECT DISTINCT ON (customer_id) * FROM orders ORDER BY customer_id, created_at DESC` also works.
When should you add an index?;Add one on columns used in WHERE, JOIN, or ORDER BY on large tables, when the filter selects a small share of rows. Indexes slow down writes and use disk. Confirm the gain with `EXPLAIN ANALYZE`.
Which queries can use a composite index on (a, b)?;Queries that filter on `a`, or on `a` and `b`. A filter on `b` alone cannot use it efficiently (leftmost prefix rule).
Why use parameterized queries?;They prevent SQL injection because values travel separately from the SQL text. Example: `pool.query("SELECT * FROM users WHERE email = $1", [email])`.
How does `COUNT(col)` differ from `COUNT(*)`?;`COUNT(*)` counts all rows. `COUNT(col)` skips rows where `col` is NULL.
Which roles go in the `messages` array, and where does the system prompt go?;Only `user` and `assistant`. The system prompt goes in the top-level `system` parameter.
Does the Messages API remember earlier calls?;No. It is stateless. You send the full conversation history on every call, like props passed to a pure component.
What does `max_tokens` control?;It caps the number of output tokens. If the model hits it, `stop_reason` is `"max_tokens"` and the text is cut off. It does not limit input.
What does a call with 2,000 input and 1,000 output tokens cost on Sonnet 5.5?;2,000 × $2 / 1M = $0.004, plus 1,000 × $10 / 1M = $0.010, so $0.014. Prices change, so check the pricing page.
When should you stream a response?;Stream user-facing answers that take more than a second or two, so the first words appear fast. Use `client.messages.stream(...)` and call `finalMessage()` to get usage.
Which errors does the Anthropic SDK retry automatically?;408, 409, 429, 5xx, and connection errors, two times by default with backoff. Change it with the `maxRetries` option.
How do you count tokens before you send a request?;Call `client.messages.countTokens({ model, messages })`. It returns `input_tokens`.
What are the main parts of a good prompt?;Role and context, the task, input data in XML tags, rules and constraints, output format, and a few examples. Put long documents first and the question last.
Why wrap input data in XML tags like `<document>`?;Tags separate instructions from data. The model is less likely to treat data as instructions, and you can refer to a tag by name.
What is few-shot prompting?;You include 2–5 input and output examples in the prompt. Make them varied and include edge cases, so the model does not copy one example.
How do you reduce hallucination when the model answers from documents?;Tell it to answer only from the provided documents. Tell it to say "I don't know" when the answer is missing. Require citations and validate them in code.
Why not use assistant prefill or `temperature` with `claude-opus-5-5`?;Current models reject both with a 400 error. Use structured output for format control and `output_config: { effort }` for depth.
What does prompt caching need to work?;Put `cache_control: { type: "ephemeral" }` on the last block of a stable prefix (tools, system prompt, documents). The prefix must be identical on every call. Check `usage.cache_read_input_tokens` to confirm hits.
How do you get typed JSON from Claude with Zod?;Call `client.messages.parse` with `output_config: { format: zodOutputFormat(Schema) }`. Read the typed result from `parsed_output`.
What does `parsed_output === null` mean, and what do you do?;Parsing failed. Log the raw response, retry once, then use a fallback such as "needs human review".
Why validate business rules after a successful schema parse?;The schema checks shape, not truth. Code must still check facts such as "the order ID exists" and "the refund amount is not more than the order total".
How do you stop the model from guessing a value it cannot find?;Allow it to say so: add `"unknown"` to the enum or make the field nullable. Tell the prompt when to use it.
When do you use structured output instead of tool calling?;Use structured output when you want one JSON answer, such as extraction or classification. Use tools when the model must decide to take actions and your code runs them.
Which `stop_reason` means the model wants to call a tool?;`"tool_use"`. The response content has `tool_use` blocks with `id`, `name`, and `input`.
How do you send tool results back?;Push the assistant message with `res.content`. Then push ONE user message with all `tool_result` blocks. Each block has a `tool_use_id` that matches a `tool_use` block `id`.
How do you report a tool failure to the model?;Return a `tool_result` with `is_error: true` and a short message. The model can then retry, use another tool, or explain the problem to the user.
What makes a good tool description?;It says what the tool does, when to use it, the input formats, and what it returns. Think of it as JSDoc that the model reads.
What does `strict: true` on a tool do?;It makes the tool input match `input_schema` exactly. Use it with `required` fields and `additionalProperties: false`.
Why cap the number of iterations in a tool loop?;A cap stops infinite loops and runaway cost. For example, stop after 10 steps and send the case to a human.
What is an embedding?;A fixed-length list of numbers that represents the meaning of a text. Texts with similar meaning have nearby vectors. `voyage-3.5` returns 1024 numbers.
What is the cosine similarity formula and its range?;`(A · B) / (|A| × |B|)`. The range is −1 to 1, and 1 means the vectors point the same way.
What do the pgvector operators `<=>`, `<->`, and `<#>` mean?;`<=>` is cosine distance (1 − cosine similarity), `<->` is L2 (Euclidean) distance, and `<#>` is negative inner product. Smaller values mean closer, so use `ORDER BY embedding <=> $1 LIMIT 5`.
How do you create an HNSW index for cosine search?;`CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops),`. The operator class must match the operator you query with (`<=>` for cosine).
Why send `input_type: "document"` or `"query"` to Voyage?;The model makes embeddings that fit each side of retrieval. Use `"document"` when you index chunks and `"query"` for the user's question.
Can you compare embeddings from two different models?;No. Each model has its own vector space and often its own dimension count. Re-embed all chunks when you change models, and store the model name with each row.
What are the steps of a RAG pipeline?;Ingest: load, clean, chunk, embed, store. Query: embed the question, retrieve top k, rerank, build a prompt with numbered chunks, generate, and validate citations.
What are good default chunk size and overlap?;300–800 tokens with 10–20% overlap. Split on headings and paragraphs, and keep metadata such as document, page, and section.
Why use hybrid search?;Vector search can miss exact terms like circular numbers, product codes, or names. Keyword search (Postgres `tsvector` full-text) finds them. Merge both result lists with RRF.
How do you validate citations in an answer?;Parse the `[n]` markers and check that each `n` is a chunk you sent. Optionally check that the claim matches the chunk text. Drop or flag invalid citations.
What should the model do when the retrieved context does not contain the answer?;Say that it cannot find the answer, and not guess. Add unanswerable questions to your eval set to test this.
What is reranking?;A second step that scores the top 20–50 candidates with a stronger relevance model (a reranker or an LLM) and keeps the best 5. It improves precision at the cost of extra latency.
What is the Reciprocal Rank Fusion (RRF) formula?;For each document, `score = Σ 1 / (k + rank)` over each result list, with `k` commonly 60. Sort by the total score.
What is the difference between a workflow and an agent?;In a workflow, your code decides the steps in a fixed order. In an agent, the model decides the next step in a loop with tools. Use a workflow when the steps are known.
Describe the agent loop in one sentence.;Call the model with tools, run any requested tools and send back the results, and repeat until `stop_reason` is `"end_turn"` or you hit the step limit.
What is the human approval pattern?;A risky tool (for example a refund) does not execute. It creates a `pending` action row. A human approves it in the UI, and then server code executes it.
Why give agents least-privilege tools?;Prompt injection can make the model call any tool it has. Limit the tools, their scopes, and their amounts, for example auto-refund only up to ₹200.
What should you log for each agent step?;Step number, tool name, input, a short output summary, latency, tokens, and errors. This trace is your debugger, like the React DevTools component tree.
What is the orchestrator-workers pattern?;One model call splits a task into subtasks, worker calls handle them (often in parallel), and the orchestrator combines the results. Use it when you cannot predict the subtasks before you start.
What is MCP?;The Model Context Protocol is an open protocol that connects AI apps to tools and data through standard servers. It is like USB-C for AI apps: one connector shape for many devices.
What are the host, the client, and the server in MCP?;The host is the AI app (Claude Desktop, an IDE). The client is a connection inside the host, one per server. The server is a program that exposes tools, resources, and prompts.
What are the three MCP server primitives and who controls each?;Tools are called by the model. Resources are read by the app, by URI. Prompts are templates that the user picks.
What is the difference between the stdio and Streamable HTTP transports?;With stdio, the host starts the server as a local subprocess and they exchange JSON-RPC over stdin and stdout. With Streamable HTTP, the server runs remotely over the network and needs authentication, usually OAuth.
Why must a stdio MCP server never use `console.log`?;Stdout carries the JSON-RPC protocol messages, so extra output corrupts them. Log to stderr with `console.error`.
What is recall@k?;The share of relevant chunks that appear in the top k results. If 2 of 4 relevant chunks are in the top 5, recall@5 is 0.5.
What is MRR?;Mean Reciprocal Rank: the average over queries of 1 / rank of the first relevant result. For ranks 1, 2, and not found, MRR = (1 + 0.5 + 0) / 3 = 0.5.
What is citation accuracy?;The share of citations that point to a chunk that actually supports the claim. 18 correct out of 20 citations gives 0.9.
What are good practices for LLM-as-judge?;Use a cheap model such as `claude-haiku-5-5`, a rubric with a definition for each score, and structured output with the reason before the score. Check the judge against about 50 human-labelled examples.
How big should your first golden dataset be?;30–50 real questions, including edge cases and unanswerable questions, stored as JSONL. Add new cases from production failures.
Why run evals in CI?;They catch regressions when you change a prompt, model, or chunk size, like unit tests for AI behavior. Fail the build if the score drops below a threshold.
What is the difference between an image and a container?;An image is a read-only template that you build. A container is a running instance of an image, like a class and an object.
Why copy `package*.json` and run `npm ci` before `COPY . .`?;Docker caches each layer. The dependency layer rebuilds only when the package files change, so code changes build fast.
Why can't the API container reach Postgres at `localhost` in docker compose?;Inside a container, `localhost` is the container itself. Use the service name as the host, for example `postgres://app:app@db:5432/app`.
What is a health check endpoint?;A route such as `GET /health` that returns 200 fast. The platform uses it to send traffic only to healthy instances and to restart failed ones.
Where do secrets go in production?;In the platform's environment variables or a secret manager such as AWS Secrets Manager. Never put them in the image or in Git. Add `.env` to `.gitignore` and `.dockerignore`.
What is the exponential backoff with full jitter formula?;`delay = random(0, min(cap, base × 2^attempt))`, for example base 500 ms and cap 30 s. If the response has a `retry-after` header, wait that long instead.
Which errors should you retry, and which not?;Retry 408, 429, 500, 502, 503, 504, 529, and network timeouts. Do not retry 400, 401, 403, 404, or 422, because the same request fails again.
What is a model fallback?;After repeated overload or timeout errors on `claude-opus-5-5`, you call `claude-sonnet-5-5` instead. If that also fails, return a clear message and log which model answered.
Why set timeouts on LLM calls?;Without a timeout, a hung request holds a connection and the user waits forever. Set the SDK `timeout` (in milliseconds) and use streaming for long outputs.
What is a circuit breaker?;After N failures in a time window, stop calling the failing dependency for a cooldown and fail fast. Then let one test request through (half-open) before you resume.
What is the difference between direct and indirect prompt injection?;In direct injection, the user types the malicious instruction. In indirect injection, the instruction hides in content the model reads, such as a retrieved PDF, an email, a web page, or a tool result.
Name four defenses against prompt injection.;Wrap untrusted text in tags and mark it as data. Give least-privilege tools. Require human approval for risky actions. Validate tool inputs and model outputs in code. No single defense is complete.
What are OWASP LLM01 and LLM06?;LLM01 is Prompt Injection. LLM06 is Excessive Agency (the model has too many tools, permissions, or autonomy).
What regex detects an Aadhaar number?;`\b[2-9]\d{3}\s?\d{4}\s?\d{4}\b`: 12 digits, and the first digit is 2–9. Add the Verhoeff checksum to cut false positives.
What is the PAN format?;5 letters, 4 digits, 1 letter: `[A-Z]{5}[0-9]{4}[A-Z]`. The 4th letter shows the holder type, for example P for an individual.
What is the DPDP Act?;India's Digital Personal Data Protection Act, 2023. It requires consent, purpose limitation, rights for data principals, and breach notice to the Data Protection Board. Penalties go up to ₹250 crore.
Why must you escape LLM output before you render it?;The output can contain HTML, scripts, or SQL (OWASP LLM05, Improper Output Handling). Escape it, never `eval` it, and never pass raw output to `dangerouslySetInnerHTML`.
What do you ask first in a discovery call?;Who the users are, how the workflow runs today, what the pain costs in time or money, how they will measure success, what data exists, and the constraints (security, compliance, budget, timeline).
How do you write a good success metric?;Make it specific, with a baseline, a target, and a date. Example: "Cut median first-response time from 6 hours to 1 hour for 50% of tickets by 31 March."
How do you say no to scope creep?;Acknowledge the request, state the trade-off, and offer options. "We can add X. It moves launch by 2 weeks. Or we put it in phase 2."
How do you explain hallucination to a non-technical executive?;The model predicts likely text. It does not look up facts. So we give it your documents, show citations for every answer, and measure accuracy on a test set before launch.
What goes in a pilot plan?;Scope, users, success metric, timeline (2–6 weeks), data access, risks, check-in schedule, and go/no-go criteria for the full rollout.
```
