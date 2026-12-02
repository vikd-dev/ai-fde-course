# Pocket pack format (one JSON file per lesson)

Pocket packs let the learner study on a phone while traveling, with no laptop. Every item must work on a 400px-wide phone screen and need no typing.

File name: `site/pocket/L01.json` … `site/pocket/L16.json` (two digits).

```json
{
  "lesson": 4,
  "title": "Calling LLM APIs",
  "audio": "Spoken summary, 350–500 words. Plain sentences for text-to-speech. No code, no symbols, no markdown, no URLs. Say 'max tokens', not `max_tokens`. Spell numbers as a person says them where it helps ('four dollars per million input tokens'). Start with what the topic is, then the 5–7 ideas that matter most, then one frontend analogy, then one sentence on what interviewers ask.",
  "bites": [
    {
      "t": "Short title, max 6 words",
      "body": "2–4 short sentences. One idea only. Inline markdown allowed: `code`, **bold**.",
      "analogy": "One sentence that links it to React / Next.js / browser / CSS / npm. Optional but use it in at least 8 bites.",
      "code": "Optional. Max 8 lines, max 46 characters per line so it fits a phone.",
      "lang": "ts | sql | bash | json | yaml | dockerfile | text (required when code is present)"
    }
  ],
  "drills": [
    { "type": "mcq", "q": "Question?", "code": "optional, max 12 lines, max 46 chars/line", "lang": "ts", "options": ["A", "B", "C", "D"], "answer": 0, "why": "1–3 sentences: why the answer is right and the most tempting wrong one is wrong." },
    { "type": "bug", "q": "Tap the line with the bug.", "code": "5–12 lines, max 46 chars/line", "lang": "ts", "answer": 3, "why": "Name the bug and the fix." },
    { "type": "order", "q": "Put these steps in order.", "items": ["first step", "second", "third", "fourth"], "why": "Short reason for the order." },
    { "type": "blank", "q": "Fill the blank.", "code": "code or sentence containing exactly one ____ (four underscores)", "lang": "ts", "options": ["A", "B", "C"], "answer": 1, "why": "..." },
    { "type": "tf", "q": "A statement that is true or false.", "answer": true, "why": "..." }
  ],
  "speak": [
    { "prompt": "Explain out loud, as if to a customer / interviewer: ...", "points": ["key point 1", "key point 2", "key point 3", "key point 4"] }
  ]
}
```

Rules:

- `bites`: 10–12 per lesson. In learning order. Together they cover the lesson's core ideas (use the lesson text as the source of truth).
- `drills`: exactly 15 per lesson: at least 5 `mcq` (at least 2 of them "what does this code do / print / return" with `code`), at least 3 `bug`, at least 2 `order`, at least 2 `blank`, at least 2 `tf`. Mix the types; do not group them.
- `mcq` / `blank`: 3–4 options. `answer` is a 0-based index. Vary the position of the right answer. Wrong options must be plausible mistakes a beginner makes, not jokes.
- `bug`: `answer` is the 1-based line number in `code`. Exactly one line is wrong. The bug must be visible from that one line (wrong status code, missing `await`, string-concatenated SQL, secret in client code, missing `tenant_id` filter, etc.).
- `order`: `items` are in the CORRECT order; the app shuffles them. 4–6 items, each under 60 characters.
- `speak`: exactly 3 prompts with 3–5 points each. Points are short phrases the learner checks off after speaking.
- Code must be correct TypeScript/SQL and follow the course stack: Express 5, Zod, `pg`, `@anthropic-ai/sdk`, model `claude-opus-5-5` (cheaper: `claude-sonnet-5-5`, `claude-haiku-5-5`), Voyage embeddings, pgvector, Docker. Prices per 1M tokens input/output: Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50.
- Plain English, short sentences, active voice. No marketing words. No emojis.
- Valid JSON (escape quotes and newlines; use `\n` inside strings for code lines).

Check your files with: `python3 site/pocket/check.py L01 L02 ...` and fix every error it prints.
