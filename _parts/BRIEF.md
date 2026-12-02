# Shared brief for all writers of the "Frontend → AI FDE in 6 weeks" course

You write ONE slice of a self-study course. Other writers write the other slices in parallel. Follow this brief exactly so the slices fit together.

## The learner (assumptions — use them consistently)

- Frontend developer, 3 years of experience.
- Strong: React, TypeScript, JavaScript, Next.js (App Router), HTML/CSS, fetch/axios, calling REST APIs from the browser, Git, basic npm tooling.
- Backend: basic. Has written a few Next.js API routes. Has never designed a database or run a server in production.
- SQL: basic SELECT/WHERE only. No joins beyond copy-paste.
- Cloud/DevOps: has deployed to Vercel. Never used Docker or AWS directly.
- AI/LLM: has used ChatGPT and Claude as a user. Has not built with an LLM API.
- Recently laid off. Needs a job in 6 weeks. Studies 7 hours per day, 6 days per week (Day 7 of each week is a lighter review + job-search day; the plan still has 42 entries).
- Location: India, open to remote roles (India-based and global remote) and to Bengaluru / Hyderabad / Pune / Gurugram onsite.
- Learns best with simple explanations, real examples, frontend analogies, hands-on practice.

## Fixed technical stack (use this everywhere, do not change it)

- Language: TypeScript on Node.js 22. Python only where it is clearly better (data cleaning with pandas is acceptable as an optional extra; always also show TS when it is reasonable).
- Backend: Express 5 + TypeScript, Zod for validation, `tsx` to run TS files.
- Database: PostgreSQL 16 with the `pgvector` extension. Client: `pg` (node-postgres) with plain SQL. (Mention Drizzle/Prisma only as an option.)
- Auth: sessions with httpOnly cookies + JWT explained; OAuth/SSO explained with Google OAuth as the example.
- LLM provider: Anthropic Claude via the official TypeScript SDK `@anthropic-ai/sdk`. Default model ID `claude-opus-5-5`. Cheaper models: `claude-sonnet-5-5`, `claude-haiku-5-5` (good for classification, LLM-as-judge, high-volume steps). Say once that the same ideas apply to OpenAI/Gemini.
- Prices per 1M tokens (input / output): Opus 5.5 $4 / $20; Sonnet 5.5 $2 / $10; Haiku 5.5 $0.10 / $0.50. Context window 1M tokens for all three. Tell the learner that prices change and to check the provider's pricing page.
- Embeddings: Anthropic has no embeddings endpoint. Use Voyage AI (`voyage-3.5`, 1024 dimensions) via a plain `fetch` call to `https://api.voyageai.com/v1/embeddings`, and mention OpenAI `text-embedding-3-small` (1536 dims) as an alternative. Keep the embedding function behind one small `embed(texts: string[])` wrapper so it can be swapped.
- Frontend for projects: Next.js (learner already knows it).
- Containers/deploy: Docker + docker compose; one cloud = AWS (App Runner or ECS Fargate + RDS Postgres) — explain simply; mention Render/Railway/Fly.io as the fast path for portfolio demos.
- Observability: structured JSON logs with `pino`; mention Langfuse / OpenTelemetry for LLM tracing.
- MCP: official TypeScript SDK `@modelcontextprotocol/sdk`.

## Correct Claude SDK patterns (copy these; do not invent other API shapes)

```ts
import Anthropic from "@anthropic-ai/sdk";
const client = new Anthropic(); // reads ANTHROPIC_API_KEY from env

// Basic call
const res = await client.messages.create({
  model: "claude-opus-5-5",
  max_tokens: 16000,
  system: "You are ...",
  messages: [{ role: "user", content: "Hello" }],
});
for (const block of res.content) if (block.type === "text") console.log(block.text);
console.log(res.usage.input_tokens, res.usage.output_tokens, res.stop_reason);

// Streaming
const stream = client.messages.stream({ model: "claude-opus-5-5", max_tokens: 64000, messages });
for await (const event of stream) {
  if (event.type === "content_block_delta" && event.delta.type === "text_delta") process.stdout.write(event.delta.text);
}
const final = await stream.finalMessage();

// Structured output with Zod
import { z } from "zod";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";
const r = await client.messages.parse({
  model: "claude-opus-5-5", max_tokens: 16000, messages,
  output_config: { format: zodOutputFormat(MySchema) },
});
r.parsed_output; // typed, null if parsing failed

// Tools (manual loop) — tool def shape
const tools: Anthropic.Tool[] = [{
  name: "get_order", description: "Look up one order by its ID.", strict: true,
  input_schema: { type: "object", properties: { order_id: { type: "string" } }, required: ["order_id"], additionalProperties: false },
}];
// loop: call create → if stop_reason === "end_turn" break → push {role:"assistant", content: res.content}
// → run each tool_use block (b.type === "tool_use", b.id, b.name, b.input) → push ONE user message
// with ALL tool_result blocks: { type: "tool_result", tool_use_id: b.id, content: "...", is_error?: true }

// Errors: Anthropic.RateLimitError, Anthropic.BadRequestError, Anthropic.AuthenticationError, Anthropic.APIError (has .status)
// SDK retries 408/409/429/5xx twice by default (maxRetries option). Timeout option in milliseconds.
```

Facts to keep correct:
- On `claude-opus-5-5`, forcing a tool with `tool_choice: {type: "tool"}` or `{type:"any"}` returns 400. Use `tool_choice: {type:"auto"}` + a clear instruction, or structured output.
- Do not use assistant-message prefill (returns 400 on current models). Use structured output.
- Do not send `temperature`/`top_p` in examples (rejected on current models). Effort is controlled with `output_config: { effort: "low" | "medium" | "high" }`.
- Prompt caching: `cache_control: { type: "ephemeral" }` on a stable prefix block; check `usage.cache_read_input_tokens`.
- Citations: document blocks with `citations: { enabled: true }` — mention as an option; in RAG lessons, the main approach is "number your chunks and ask for [n] markers, then validate".
- Token counting: `client.messages.countTokens({ model, messages })`.

## Writing style (required)

- Plain English for an Indian engineer whose second language may be English. Short sentences. One idea per sentence.
- Active voice. Use verbs, not nouns ("validate the input", not "perform validation of the input").
- No marketing words (seamless, robust, powerful, blazing-fast, cutting-edge, game-changer).
- No soft phrasal verbs (spin up, dive into, kick off, reach out, leverage). Say "start", "contact", "use".
- No filler intros like "In this section we will explore". Start with the content.
- Do not stack hedges. State facts directly.
- Every new backend/data/AI idea gets a frontend analogy (React, Next.js, browser, DevTools, npm, CSS, etc.).
- Use headings, tables, and fenced code blocks with language tags. Code must be complete enough to run (imports included), and correct TypeScript.
- Markdown only. No HTML. No emojis.

## File conventions

- Output folder: `_parts/` (relative to the repo root). Write ONLY the files your task names. Do not touch other files.
- Start each file with the heading level your task tells you. Do not add a top-level course title.
- Cross-reference other parts by file name: `01-role-and-gaps.md`, `02-six-week-plan.md`, `03-study-notes.md` (Lessons 1–16, use "Lesson N"), `04-portfolio-projects.md` ("Project 1: DocuAsk", "Project 2: TicketPilot"), `05-interview-prep.md`, `06-job-search-kit.md`, `07-revision.md`.
- Portfolio project names (fixed): Project 1 = **DocuAsk** (document Q&A with RAG, citations, login, eval score; customer = a mid-size Indian fintech "LedgerLeaf" whose support and compliance teams search 400+ policy PDFs). Project 2 = **TicketPilot** (support-ticket agent with tools, human approval for refunds, messy CSV dataset; customer = a D2C e-commerce brand "KiranaKart" with 30k tickets/month).
- Lesson numbers (fixed): 1 Backends, 2 Auth, 3 SQL, 4 LLM APIs, 5 Prompt engineering, 6 Structured output, 7 Tool calling, 8 Embeddings & vector search, 9 RAG, 10 Agents, 11 MCP, 12 Evals, 13 Docker & deploy, 14 Production reliability, 15 AI security, 16 Customer skills.
- Be complete. Do not write "etc." in place of content, do not write "left as an exercise", do not truncate lists that the task gives a count for. Count your items.

## When you finish

Reply with: the files you wrote, their approximate line counts, and any deviation from this brief. Keep the reply under 150 words.
