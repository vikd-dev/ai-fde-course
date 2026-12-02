# Part 1: Role and Gap Analysis

## 1. What an AI Forward Deployed Engineer does

An AI Forward Deployed Engineer (FDE) works for a company that sells an AI product or AI platform. The FDE sits close to one or more customers. The FDE finds the customer's real problem, builds a working AI solution on the customer's data, puts it into production, and teaches the customer's team to run it.

A short definition: an FDE is a software engineer whose "user" is one specific customer, not a million anonymous users.

Frontend analogy: you already know the difference between building a design system and building one product screen with it. The platform team builds the design system (the AI platform). The FDE takes that design system into one customer's app, finds what is missing, writes the glue code, and makes the screen work with real data and real users.

### 1.1 The 4 core loops

Every FDE engagement repeats 4 loops. Each loop can take days or weeks. The FDE often goes back to an earlier loop when new facts appear.

| Loop | What the FDE does | Output | Frontend analogy |
| --- | --- | --- | --- |
| 1. Discover | Interview users. Read their documents and data. Find the workflow that costs the most time or money. Agree on a success metric. | A one-page problem statement, a sample dataset, a metric (for example "answer 80% of policy questions with a correct citation"). | A design review where you ask the PM "who uses this screen and what do they click first?" before you write any JSX. |
| 2. Build | Write a prototype on the customer's real data. Measure it with an eval set. Iterate on prompts, retrieval, tools, and code. | A working demo plus an eval score. | Building a feature behind a feature flag and testing it with real API responses instead of mock data. |
| 3. Deploy | Put the system into the customer's environment. Add auth, logging, rate limits, cost limits, and security review. | A running service with dashboards and alerts. | Moving from `localhost:3000` to a Vercel production deploy with environment variables, error tracking, and analytics. |
| 4. Hand over | Write runbooks. Train the customer's team. Report results to the customer's managers. Send feature requests back to your own product team. | Docs, a training session, a results report, product feedback. | Writing the README and Storybook docs so another team can use your component without you. |

### 1.2 An example week

Setting: You are an FDE at an AI platform company. Your customer is LedgerLeaf, a mid-size Indian fintech. Their support and compliance teams search 400+ policy PDFs every day. This is week 3 of the engagement. The goal is a document Q&A assistant with citations. (This is the same scenario as Project 1: DocuAsk in `04-portfolio-projects.md`.)

**Monday: discover and plan**

- 09:30 Standup with your own team. You report that last week's eval score was 68% correct answers.
- 10:30 Call with LedgerLeaf's compliance lead. You show 10 wrong answers from the eval. She explains that 4 of them are wrong because the PDFs have old and new versions of the same policy.
- 12:00 You write a short note: "Problem: duplicate policy versions. Proposal: add an `effective_date` column and retrieve only the latest version." You send it to the customer's tech lead for approval.
- 14:00 You read the customer's PDF folder structure and write a script to extract the effective date from each file name.
- 16:30 You update the project tracker and plan the week.

**Tuesday: build**

- 09:30 You add `effective_date` to the `chunks` table in Postgres and write a SQL migration.
- 11:00 You change the retrieval query to filter by the latest version.
- 14:00 You run the eval set (120 questions). The score goes from 68% to 76%.
- 15:30 You find that answers about "KYC limits" fail. The chunks cut tables in half. You change the chunking code to keep tables together.
- 17:30 You run the eval again: 81%. You commit and write a short changelog.

**Wednesday: deploy**

- 10:00 Security call with LedgerLeaf's IT team. They ask: Where is the data stored? Does the model provider train on it? Who can see the logs? You answer from your company's security document and note 2 questions you must check with your own legal team.
- 12:00 You set up the staging deploy inside the customer's AWS account: Docker image, Postgres with pgvector, secrets in AWS Secrets Manager.
- 15:00 You add Google SSO login because LedgerLeaf uses Google Workspace.
- 17:00 You add structured logs and a dashboard for latency, token cost per question, and error rate.

**Thursday: customer time**

- 10:00 Pilot training: 8 support agents use the assistant for one hour while you watch. You note where they get confused.
- 12:00 Two agents ask for "copy answer with citation" because they paste answers into customer emails. You add the button in 40 minutes. Your frontend skills matter here.
- 14:00 You find that one agent pasted a customer's PAN number into the question box. You add PII masking before the text goes to the logs.
- 16:00 You write the product feedback note for your own company: "3 customers now ask for version-aware retrieval. Suggest a platform feature."

**Friday: hand over and report**

- 10:00 Weekly results meeting with the customer's head of support. You show: eval score 81%, median answer time 4.2 seconds, cost per question, pilot user feedback.
- 11:30 You agree on next week's goal: reach 85% and add the claims team.
- 14:00 You write the runbook: how to add new PDFs, how to re-run the eval, what to do when the API returns 429 errors.
- 16:00 Demo to your own company's sales team so they can show the same pattern to other fintech customers.

Look at the split: about 40% code, 30% customer conversations, 20% deploy and security work, 10% writing. The code is not the hardest part. Finding the correct problem and proving the result with numbers is the hardest part.

### 1.3 How the FDE differs from similar roles

| Role | Main output | Writes production code? | Customer contact | Measured by | Frontend analogy |
| --- | --- | --- | --- | --- | --- |
| Software Engineer (SWE) | Features in the company's own product | Yes, every day | Low. The PM talks to customers. | Shipped features, code quality, uptime | You build the component library for all users. |
| AI Forward Deployed Engineer | A working AI solution in one customer's environment | Yes, every day | High. Daily or weekly. | Customer goes live, metric improves, customer renews or expands | You take the component library into one client's app and make it work with their data. |
| Solutions Engineer | Demos, proof-of-concepts, integration guidance | Some. Mostly demo code and scripts. | High, before and after the sale | Deals closed, technical wins | You build a CodeSandbox demo that shows how the library solves the client's problem. |
| Sales Engineer | Technical answers during the sales process | Rarely | High, during the sales process | Deals closed, revenue | You answer "does your library support dark mode?" on a sales call. |
| Consultant | Recommendations, plans, sometimes code | Sometimes, often less deep | High, but usually billed by the hour | Billable hours, client satisfaction | You audit a client's app and write a 30-page report of what to fix. |

Key differences to say in an interview:

- An FDE owns the result in production. A Solutions Engineer often stops at the proof-of-concept.
- An FDE writes production-quality code. A Sales Engineer usually does not.
- An FDE works for a product company and sends feedback into the product. A consultant usually works for a services company and does not change the vendor's product.
- An FDE has the same coding bar as a SWE, plus customer skills.

## 2. Gap analysis

The learner profile: 3 years of frontend (React, TypeScript, Next.js), basic backend, basic SQL, Vercel only, no LLM API experience.

Levels used in the table:

- **0 None**: has not used it.
- **1 Aware**: has read about it or copied code.
- **2 Working**: can build a small feature with docs open.
- **3 Confident**: can build, debug, and explain trade-offs in an interview.
- **4 Expert**: can design it for a team and teach it.

### 2.1 Skill gap table

| # | Skill area | Level today | Level needed by week 6 | How the course closes the gap |
| --- | --- | --- | --- | --- |
| 1 | Backend APIs (Express, routing, middleware, validation with Zod) | 1 Aware | 3 Confident | Lesson 1. Both projects use Express 5 + Zod. Week 1. |
| 2 | Auth (sessions, httpOnly cookies, JWT, Google OAuth/SSO) | 1 Aware | 3 Confident | Lesson 2. DocuAsk adds login. Week 1. |
| 3 | SQL (joins, indexes, migrations, transactions) | 1 Aware | 3 Confident | Lesson 3. Both projects use Postgres with plain SQL. Week 1. |
| 4 | Data cleaning (messy CSV, PDF text, deduplication, encoding) | 0 None | 2 Working | Lesson 3 and Project 2: TicketPilot messy CSV dataset. Optional pandas extra. Weeks 1 and 4. |
| 5 | LLM APIs (Claude SDK, tokens, streaming, errors, retries, cost) | 0 None | 3 Confident | Lesson 4. Week 2. |
| 6 | Prompt engineering (system prompts, examples, XML tags, effort) | 1 Aware (as a ChatGPT user) | 3 Confident | Lesson 5. Week 2. |
| 7 | Structured output (Zod schemas, `messages.parse`) | 0 None | 3 Confident | Lesson 6. Week 2. |
| 8 | Tool calling (tool definitions, the tool loop, tool errors) | 0 None | 3 Confident | Lesson 7. TicketPilot tools. Weeks 2 and 4. |
| 9 | Embeddings and vector search (pgvector, Voyage AI) | 0 None | 3 Confident | Lesson 8. Week 3. |
| 10 | RAG (chunking, retrieval, citations, re-ranking) | 0 None | 3 Confident | Lesson 9. Project 1: DocuAsk. Week 3. |
| 11 | Evals (eval sets, LLM-as-judge, regression checks) | 0 None | 3 Confident | Lesson 12. Eval score in both projects. Weeks 3 and 4. |
| 12 | Agents (multi-step loops, human approval, stop conditions) | 0 None | 2 Working, close to 3 | Lesson 10. TicketPilot refund approval. Week 4. |
| 13 | MCP (Model Context Protocol servers and clients) | 0 None | 2 Working | Lesson 11. Week 4. |
| 14 | Docker and docker compose | 0 None | 2 Working | Lesson 13. Both projects run with docker compose. Week 5. |
| 15 | Cloud deploy (AWS App Runner or ECS Fargate + RDS; Render/Railway/Fly.io) | 1 Aware (Vercel only) | 2 Working | Lesson 13. Deploy both projects. Week 5. |
| 16 | Observability (pino JSON logs, tracing, cost and latency metrics) | 1 Aware (browser DevTools, Sentry) | 2 Working | Lesson 14. Week 5. |
| 17 | Production reliability (timeouts, retries, rate limits, fallbacks, caching) | 1 Aware | 2 Working, close to 3 | Lesson 14. Week 5. |
| 18 | AI security (prompt injection, PII, data access, secrets) | 1 Aware (XSS, CORS) | 3 Confident | Lesson 15. Week 5. |
| 19 | Customer communication (discovery calls, scoping, status reports, saying "no") | 1 Aware (works with PMs and designers) | 3 Confident | Lesson 16. Mock calls in `05-interview-prep.md`. Week 6. |
| 20 | System design for AI systems (RAG at scale, queues, multi-tenant data) | 1 Aware (frontend architecture only) | 2 Working, close to 3 | `05-interview-prep.md` system design section. Project write-ups in `04-portfolio-projects.md`. Week 6. |
| 21 | Decomposition interviews ("customer says X, what do you build?") | 0 None | 3 Confident | `05-interview-prep.md`. Daily practice in weeks 5 and 6. |
| 22 | Live coding in TypeScript (API + data tasks, not only LeetCode) | 2 Working | 3 Confident | Both projects. Practice tasks in `05-interview-prep.md`. Weeks 2 to 6. |
| 23 | Python reading (read SDK examples, notebooks, pandas code) | 0 to 1 | 2 Working (read, not write) | Optional pandas extras. Read the Python version of each SDK example you use. 20 minutes per day from week 2. |
| 24 | Git and code review on a team repo | 2 Working | 3 Confident | Commit both projects with clear messages and pull requests. All weeks. |
| 25 | Technical writing (README, runbook, results report) | 1 Aware | 3 Confident | Lesson 16. Project READMEs and eval reports. Weeks 3 to 6. |

Week numbers are a guide. The exact day for each lesson is in `02-six-week-plan.md`.

Read the table this way: you do not need level 4 anywhere. Hiring managers for FDE roles want level 3 in the core AI skills (rows 5 to 11), level 3 in customer skills (row 19), and level 2 in infrastructure (rows 14 to 17).

### 2.2 What you already have that FDE roles value

Do not hide your frontend background. Use it. FDE teams need these skills, and many backend-only engineers do not have them.

- **You build UI demos fast.** Customers decide with their eyes. A clean demo in Next.js on day 3 of an engagement wins trust. Many AI engineers show a terminal or a notebook.
- **You have product sense.** You think about the user's click path, empty states, loading states, and error messages. In AI products, the UI for "the model is unsure" or "here is the source" decides if users trust the system.
- **You know TypeScript well.** The Claude SDK, the MCP SDK, and most AI startup backends have first-class TypeScript support. You can read typed SDK code on day 1.
- **You ship fast and iterate.** Frontend work trains you to make small changes, see the result, and adjust. Prompt and eval work uses the same loop.
- **You work with non-engineers every day.** You already talk to designers and PMs. Talking to a customer's support lead is the same skill with higher stakes.
- **You know the browser and HTTP.** fetch, CORS, cookies, status codes, and streaming responses all appear in backend and LLM work.
- **You know Git, npm, and deploys on Vercel.** Docker and AWS are new tools for the same job: package code and run it somewhere.

## 3. Job titles to search

Companies use many titles for this work. Search all of them. The job description matters more than the title. Look for these words in the description: "customer", "deploy", "LLM", "RAG", "agents", "prototype", "production".

Fit levels assume the learner finishes this course with DocuAsk and TicketPilot deployed.

### 3.1 AI Forward Deployed Engineer

- **What they expect:** Build and deploy LLM solutions with enterprise customers. Strong coding, RAG, agents, evals. Customer-facing communication. Travel or onsite customer visits sometimes.
- **Typical interview loop:** Recruiter screen. Coding round (practical, often an API or data task). Decomposition round ("a bank wants X, how do you scope it?"). Take-home or live build of a small LLM app. Customer role-play. Hiring manager and values.
- **Fit for this learner:** High.
- **Search keywords:** "AI forward deployed engineer", "forward deployed AI", "FDE LLM", "forward deployed generative AI".

### 3.2 Forward Deployed Engineer

- **What they expect:** Same core as above, but the product may be data, analytics, or a platform, not only AI. Some roles want strong backend and data pipeline skills.
- **Typical interview loop:** Recruiter screen. Coding. Decomposition or "re-engineering" round on an ambiguous problem. System design. Hiring manager. Some companies add a learning round where you learn a new tool on the spot.
- **Fit for this learner:** High for AI-product companies. Medium for data-platform companies.
- **Search keywords:** "forward deployed engineer", "forward deployed software engineer", "deployment strategist", "deployed engineer".

### 3.3 AI Engineer

- **What they expect:** Build LLM features into a product: prompts, RAG, tools, evals, APIs. Less customer contact than an FDE. Often full-stack.
- **Typical interview loop:** Recruiter screen. Coding (TypeScript or Python). LLM system design ("design a support chatbot"). Take-home project. Team fit.
- **Fit for this learner:** High.
- **Search keywords:** "AI engineer", "GenAI engineer", "generative AI engineer", "LLM application engineer".

### 3.4 Applied AI Engineer

- **What they expect:** Apply models to real problems. Some roles are like AI Engineer. Some want ML background: fine-tuning, model evaluation, Python notebooks.
- **Typical interview loop:** Recruiter screen. Coding (often Python). ML or LLM concepts round. Case study on a customer problem. Hiring manager.
- **Fit for this learner:** Medium. Apply to roles that say "LLM", "RAG", "agents". Skip roles that require "PyTorch", "model training", or a research degree.
- **Search keywords:** "applied AI engineer", "applied AI", "applied LLM engineer".

### 3.5 LLM Engineer

- **What they expect:** Work with LLMs in depth: prompts, evals, RAG, sometimes fine-tuning and model serving.
- **Typical interview loop:** Recruiter screen. Coding. LLM deep-dive (tokens, context windows, evals, hallucination control). System design. Team fit.
- **Fit for this learner:** Medium. Strong if the role is application-focused. Low if it is model-serving or training focused.
- **Search keywords:** "LLM engineer", "LLM developer", "LLM ops", "prompt engineer".

### 3.6 Solutions Engineer (AI)

- **What they expect:** Run technical parts of the sales process. Build demos and proof-of-concepts. Answer architecture and security questions. Some coding.
- **Typical interview loop:** Recruiter screen. Demo presentation (you present a product or your project). Technical discovery role-play. Light coding or architecture round. Sales leader interview.
- **Fit for this learner:** High. Your demo skills count here.
- **Search keywords:** "solutions engineer AI", "solutions engineer LLM", "AI solutions engineer", "pre-sales engineer GenAI".

### 3.7 Solutions Architect (GenAI)

- **What they expect:** Design customer architectures on a cloud or AI platform. Often wants cloud certifications and 6+ years of experience.
- **Typical interview loop:** Recruiter screen. Architecture whiteboard. Customer scenario presentation. Cloud services knowledge round. Leadership interview.
- **Fit for this learner:** Low to medium. Apply only to roles that ask for 3 to 5 years and say "GenAI" or "LLM" first.
- **Search keywords:** "solutions architect generative AI", "GenAI solutions architect", "AI solutions architect".

### 3.8 Customer Engineer

- **What they expect:** Technical partner for customers after the sale or during it. Integrations, troubleshooting, onboarding. Title is common at cloud and developer-tool companies.
- **Typical interview loop:** Recruiter screen. Technical troubleshooting scenario. Coding or scripting round. Customer role-play. Hiring manager.
- **Fit for this learner:** Medium.
- **Search keywords:** "customer engineer AI", "customer engineer", "technical account engineer", "implementation engineer".

### 3.9 Full-Stack Engineer (AI product)

- **What they expect:** Build the full product: Next.js frontend, API backend, database, LLM features. Ship fast.
- **Typical interview loop:** Recruiter screen. Practical coding (build a small feature). Take-home or pair programming on the real codebase. Founder or CTO chat.
- **Fit for this learner:** High. This is the closest match to your current skills plus the course.
- **Search keywords:** "full stack engineer AI", "full stack engineer LLM", "product engineer AI", "full stack GenAI".

### 3.10 AI Implementation Engineer

- **What they expect:** Configure and integrate an AI product for each new customer. Data imports, prompts, workflows, connectors, onboarding.
- **Typical interview loop:** Recruiter screen. Technical scenario ("customer data is in this CSV, how do you import it?"). Light coding. Customer communication round.
- **Fit for this learner:** High. Good entry role. Many people move from this role to FDE.
- **Search keywords:** "AI implementation engineer", "implementation engineer AI", "AI deployment engineer", "AI integration engineer", "onboarding engineer".

### 3.11 Founding Engineer (AI startup)

- **What they expect:** Build the first version of the product with the founders. Everything: frontend, backend, infra, customer calls.
- **Typical interview loop:** Founder call. Paid trial task or take-home. Deep project walkthrough. Reference checks.
- **Fit for this learner:** Medium. You have the frontend and product speed. Founders will check your backend and AI depth with your projects.
- **Search keywords:** "founding engineer AI", "founding full stack engineer", "first engineer LLM", "early engineer AI startup".

### 3.12 Summary table

| Title | Fit | Main reason |
| --- | --- | --- |
| AI Forward Deployed Engineer | High | Target role of this course |
| Forward Deployed Engineer | High / Medium | High for AI products, medium for data platforms |
| AI Engineer | High | Same build skills, less customer work |
| Applied AI Engineer | Medium | Some roles want ML training skills |
| LLM Engineer | Medium | Some roles want model serving or fine-tuning |
| Solutions Engineer (AI) | High | Demos and customer skills |
| Solutions Architect (GenAI) | Low / Medium | Often wants more years and cloud certificates |
| Customer Engineer | Medium | Good fit, but some roles are support-heavy |
| Full-Stack Engineer (AI product) | High | Closest to current skills |
| AI Implementation Engineer | High | Good entry path into FDE |
| Founding Engineer (AI startup) | Medium | High ownership; projects must be strong |

### 3.13 Boolean search strings

Copy these strings. Change them when a site returns too few or too many results.

**LinkedIn Jobs** (supports `AND`, `OR`, `NOT`, quotes, and parentheses; use capital letters for operators):

```text
("forward deployed" OR "FDE") AND ("AI" OR "LLM" OR "GenAI" OR "generative AI")
```

```text
("AI engineer" OR "applied AI engineer" OR "LLM engineer" OR "GenAI engineer") AND ("TypeScript" OR "Node.js" OR "Next.js") NOT ("PhD" OR "research scientist")
```

```text
("solutions engineer" OR "customer engineer" OR "implementation engineer") AND ("LLM" OR "RAG" OR "agents" OR "GenAI")
```

```text
("full stack" OR "full-stack" OR "product engineer") AND ("LLM" OR "AI agents" OR "RAG" OR "Claude" OR "OpenAI")
```

```text
("founding engineer" OR "first engineer") AND ("AI" OR "LLM") AND ("remote" OR "Bengaluru" OR "Bangalore")
```

Set filters: Date posted = Past week. Experience level = Associate and Mid-Senior. Location = India, then a second search with Remote.

**LinkedIn people search** (to find hiring managers and FDEs to contact):

```text
("forward deployed" OR "AI engineer" OR "head of AI" OR "engineering manager") AND ("LLM" OR "GenAI")
```

Filter by location = India and by "Current company" for your target list.

**Naukri** (enter in the keyword box; Naukri treats commas as OR between keywords):

```text
forward deployed engineer, AI engineer, GenAI engineer, LLM engineer, RAG, AI agents
```

```text
full stack developer LLM, full stack GenAI, Next.js AI, Node.js LLM
```

Set Experience = 2 to 5 years. Set Freshness = Last 7 days. Add location filters for Bengaluru, Hyderabad, Pune, Gurugram, and Remote.

**Wellfound (AngelList Talent)** (use the role and keyword filters; the search box does not accept full boolean syntax):

- Role: Software Engineer, Full-Stack Engineer, Machine Learning Engineer.
- Keywords, one at a time: `LLM`, `GenAI`, `RAG`, `AI agents`, `forward deployed`.
- Location: India and Remote. Turn on "Remote OK".

**Instahire**: search with the short keyword lists from the Naukri section. If the search box does not accept `OR`, run one search per keyword: `AI engineer`, `GenAI`, `LLM`, `forward deployed`, `full stack AI`.

**Google search for company job boards** (finds roles that are not on LinkedIn):

```text
site:jobs.lever.co ("forward deployed" OR "AI engineer") ("India" OR "remote")
```

```text
site:boards.greenhouse.io ("forward deployed" OR "LLM engineer" OR "AI engineer") ("India" OR "remote")
```

```text
site:jobs.ashbyhq.com ("forward deployed" OR "applied AI" OR "AI engineer") ("India" OR "remote")
```

Use the Google "Tools > Past week" filter.

### 3.14 Company types that hire for these roles

| Company type | Examples of what they build | Typical titles | Notes for this learner |
| --- | --- | --- | --- |
| AI-native startups (India) | AI agents for support, sales, finance, legal, healthcare; voice AI; Indian-language AI | AI Engineer, Full-Stack (AI), Founding Engineer, FDE | Fast hiring. Projects matter more than degrees. Check YC, Peak XV Surge, and Accel portfolio pages for India-based teams. |
| AI-native startups (global, remote) | Vertical AI products for US and European customers | FDE, AI Engineer, Solutions Engineer | Many hire in India for time-zone coverage. Use Wellfound and Ashby/Lever/Greenhouse searches. |
| LLM platform and model companies | Model APIs, AI platforms, vector databases, eval and observability tools | FDE, Solutions Engineer, Customer Engineer, Applied AI Engineer | High bar. Strong match for DocuAsk and TicketPilot. Check each company's careers page for India or remote openings. |
| SaaS companies adding AI | CRM, HR, support desk, accounting, e-commerce SaaS with new AI features | AI Engineer, Full-Stack Engineer (AI), Implementation Engineer | Indian SaaS companies hire many full-stack engineers. Your frontend background is a direct advantage here. |
| Data and AI platform companies | Data warehouses, analytics, enterprise search | FDE, Customer Engineer, Solutions Architect | Some want strong data engineering. Read the job description carefully. |
| IT consultancies and GenAI practices | GenAI projects for enterprise clients | GenAI Engineer, AI Solutions Engineer, Solutions Architect (GenAI) | Large hiring volume. Work is close to FDE work but billed as a service. |
| Global Capability Centres (GCCs) | In-house AI platforms for banks, retailers, insurers, and tech firms with India offices | AI Engineer, GenAI Engineer, Full-Stack Engineer (AI) | Many GCCs in Bengaluru, Hyderabad, Pune, and Gurugram. Stable roles. Interviews often include system design. |

### 3.15 Pay ranges

Rough ranges only. Rough, verify on levels.fyi/AmbitionBox before you use any number in a negotiation.

- India-based AI Engineer or Full-Stack (AI) roles at about 3 years of experience: rough range ₹15 to ₹40 lakh per year fixed. Rough, verify on levels.fyi/AmbitionBox.
- FDE and Solutions Engineer roles often add a bonus or a variable component. Ask for the split between fixed and variable pay.
- Remote roles for global companies hired through an Employer of Record can pay more than local roles. Rough, verify on levels.fyi/AmbitionBox.

Use the numbers to set your floor, not to decide which roles to apply for. In week 6, a job offer is worth more than a higher number on a site.
