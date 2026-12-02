# Part 6: Job Search Kit

This part gives you templates to copy. Replace every `[bracket]` with your own facts. Do not send any text with a bracket left in it.

Frontend analogy: this part is a component library for your job search. Each template is a component. You pass in props (your facts, the company name, the role). You do not write each message from zero.

## 1. One-page resume

### 1.1 Section order

Use this order for FDE, AI Engineer, and Full-Stack (AI) roles:

1. Header (name, contact, links)
2. Summary (2 to 3 lines)
3. Skills (grouped)
4. AI Projects (DocuAsk, TicketPilot)
5. Experience (your frontend jobs)
6. Education
7. Certifications or extras (optional)

Why projects come before experience: your past job titles say "Frontend". A recruiter reads the top third of the page first. The projects tell the recruiter that you now build backend and AI systems. After you get your first AI role, move Experience above Projects.

Keep it to one page. With 3 years of experience, two pages make a recruiter skip content.

### 1.2 Template

Copy this into Google Docs or a plain resume builder. Keep the layout simple.

```markdown
# [Full Name]

[City], India | Open to remote and [Bengaluru / Hyderabad / Pune / Gurugram]
[phone] | [email] | linkedin.com/in/[handle] | github.com/[handle] | [portfolio-url]

## Summary

Full-stack engineer with [3] years of shipping React and Next.js products used by [N users / N customers].
Now building LLM systems end to end: RAG with citations, tool-calling agents with human approval,
evals, and Docker deploys on AWS. Strong at turning a vague customer problem into a working demo in days.

## Skills

- **AI / LLM:** Claude API (Anthropic SDK), prompt engineering, structured output (Zod), tool calling, RAG, pgvector, embeddings (Voyage AI), evals (LLM-as-judge), MCP, agents
- **Backend:** Node.js, TypeScript, Express, REST APIs, Zod, PostgreSQL, SQL, auth (sessions, JWT, Google OAuth)
- **Frontend:** React, Next.js (App Router), TypeScript, HTML, CSS, [Tailwind / your CSS tool]
- **Infra:** Docker, docker compose, AWS (App Runner / ECS Fargate, RDS), [Render / Railway / Fly.io], pino logs, Langfuse
- **Ways of working:** customer discovery, scoping, technical writing, demos

## AI Projects

### DocuAsk: policy document Q&A with citations | [live-url] | [github-url]
- [Bullet: what it does + scale]
- [Bullet: eval result with numbers]
- [Bullet: production work: auth, deploy, cost, logs]

### TicketPilot: support-ticket agent with human approval | [live-url] | [github-url]
- [Bullet: what it does + scale]
- [Bullet: eval result with numbers]
- [Bullet: safety or data work]

## Experience

### [Job Title], [Company] | [City or Remote] | [Mon YYYY] – [Mon YYYY]
- [Bullet: customer or business impact, with a number]
- [Bullet: end-to-end ownership]
- [Bullet: work with non-engineers or customers]
- [Bullet: performance, quality, or speed result]

### [Job Title], [Company] | [City or Remote] | [Mon YYYY] – [Mon YYYY]
- [Bullet]
- [Bullet]
- [Bullet]

## Education

[Degree], [College], [Year]

## Extras (optional)

- [Blog post or LinkedIn post about RAG evals, with link]
- [Open-source contribution, hackathon, or talk]
```

### 1.3 ATS tips

ATS means Applicant Tracking System. It is the software that stores your resume and lets recruiters search it. Frontend analogy: the ATS is a search index. If your keywords are not in the indexed text, your resume does not appear in the results.

- Use a single-column layout. Two-column layouts can mix up the text order when the ATS reads the file.
- Do not put text in images, icons, text boxes, headers, or footers. The ATS often cannot read them.
- Use standard section names: Summary, Skills, Experience, Projects, Education.
- Save as PDF from Google Docs or Word. Do not export from Canva or Figma. Test it: open the PDF, select all text, paste into a plain text editor. If the order is wrong, the ATS sees it wrong too.
- Copy exact words from the job description when they are true for you. If the job says "LLM" and "RAG", your resume must say "LLM" and "RAG", not only "AI".
- Write each tool name in full at least once: "Retrieval-Augmented Generation (RAG)", "Amazon Web Services (AWS)".
- Use dates in one format: `Jan 2023 – Mar 2026`.
- Name the file `Firstname-Lastname-AI-Engineer.pdf`.
- Keep a master resume. For each strong-fit role, make a copy and change the Summary and the top 3 skills to match the job description. This takes 5 minutes.
- Do not add a photo, date of birth, marital status, or full address. Indian resumes often include these. Global and most modern Indian companies do not need them.

## 2. Resume bullets

Formula for each bullet: **action verb + what you built + for whom + measured result**.

Write numbers from your real work. If you do not have an exact number, use a number you can defend in an interview ("about 30%", "from 3 days to 1 day"). Do not invent numbers.

### 2.1 Frontend bullets: before and after

The "before" versions describe tasks. The "after" versions describe customer impact and end-to-end ownership. FDE hiring managers look for the second kind.

| # | Before (task) | After (customer impact and ownership) |
| --- | --- | --- |
| 1 | Built React components for the checkout page. | Owned the checkout redesign end to end, from user interviews with [N] customers to release; raised checkout completion from [X]% to [Y]% in [N] weeks. |
| 2 | Integrated REST APIs into the dashboard. | Designed the API contract with the backend team for the merchant dashboard and built both the Next.js API routes and the UI; cut page load from [X] s to [Y] s for [N] daily users. |
| 3 | Fixed bugs reported by the support team. | Set up a weekly bug triage with the support team; resolved [N] customer-reported issues in [N] months and reduced repeat tickets on [feature] by [X]%. |
| 4 | Worked on the onboarding flow. | Rebuilt the onboarding flow after watching [N] customer sessions; reduced time-to-first-action from [X] min to [Y] min and raised activation by [X]%. |
| 5 | Created reusable UI components. | Built a shared component library used by [N] teams; cut the time to ship a new screen from [X] days to [Y] days. |
| 6 | Improved website performance. | Found the 3 largest causes of slow loads with Lighthouse and the Network tab, fixed them, and improved Largest Contentful Paint from [X] s to [Y] s on mobile, the device used by [X]% of customers. |
| 7 | Built an internal admin tool. | Built an internal admin tool for the operations team in [N] weeks, working directly with [N] operators to define the workflow; removed [N] hours of manual spreadsheet work per week. |
| 8 | Participated in client demos. | Built and presented live demos to [N] enterprise prospects with the sales team; [N] of them signed, worth [amount or "a top-10 account"]. |
| 9 | Wrote unit tests. | Added tests and a CI check for the payments UI that blocked [N] regressions before release in [N] months; zero payment-page incidents after launch. |
| 10 | Migrated the app to Next.js. | Led the migration of a [N]-page React app to Next.js App Router with zero downtime; planned the rollout, wrote the migration guide, and trained [N] engineers. |

### 2.2 DocuAsk bullets

Fill the brackets from your own eval results in Project 1: DocuAsk (`04-portfolio-projects.md`).

1. Built DocuAsk, a document Q&A system for a fintech compliance use case that answers questions over [400+] policy PDFs with numbered citations; reached [X]% answer correctness and [Y]% citation accuracy on a [N]-question eval set.
2. Designed the RAG pipeline in TypeScript (PDF parsing, chunking, Voyage AI embeddings, pgvector search on PostgreSQL); improved retrieval recall@[k] from [X]% to [Y]% by [the change you made, for example keeping tables in one chunk].
3. Added an automated eval with Claude Haiku as a judge that runs on each change; caught [N] regressions before deploy and cut eval cost to [$X] per run.
4. Deployed with Docker on [AWS App Runner / Render] with Google OAuth login, pino JSON logs, and prompt caching; median answer time [X] s at [$X] per question.

### 2.3 TicketPilot bullets

Fill the brackets from your own eval results in Project 2: TicketPilot (`04-portfolio-projects.md`).

1. Built TicketPilot, a support-ticket agent for a D2C e-commerce scenario (30k tickets/month) that classifies tickets, looks up orders with tools, and drafts replies; [X]% correct category and [Y]% correct tool choice on a [N]-ticket eval set.
2. Added a human-approval step for refunds so the agent cannot issue a refund alone; [0] unapproved refunds in [N] adversarial test cases, including prompt-injection attempts.
3. Cleaned a messy [N]-row ticket CSV (duplicates, mixed date formats, Hindi-English text, missing order IDs) into PostgreSQL; removed [X]% duplicate rows and recovered [N] order IDs.
4. Routed high-volume classification to Claude Haiku and hard cases to Claude Opus; cut estimated cost from [$X] to [$Y] per 1,000 tickets with [a drop of X points / no drop] in accuracy.

Count: 10 frontend + 4 DocuAsk + 4 TicketPilot = 18 bullets. Use 3 per project and 3 to 4 per job on the resume. Keep the rest for interview stories.

## 3. LinkedIn

### 3.1 Headline options

The headline appears in search results and next to every comment you post. Put the target role first. LinkedIn allows 220 characters.

1. `AI Engineer | RAG, Agents, Evals | TypeScript, Node.js, PostgreSQL | 3 yrs shipping React/Next.js products`
2. `Forward Deployed AI Engineer | I turn customer problems into deployed LLM apps | Claude API, RAG, pgvector, Docker, AWS`
3. `Full-Stack AI Engineer | Next.js + Node.js + LLMs | Built DocuAsk (RAG with citations) and TicketPilot (support agent)`
4. `Applied AI / LLM Engineer | Retrieval, tool calling, evals | Ex-Frontend, 3 yrs | Open to remote and Bengaluru`
5. `Software Engineer, AI products | End-to-end LLM apps: UI, API, data, deploy | TypeScript | [Your city] / Remote`

### 3.2 About section

About 250 words. Short paragraphs. The first 2 lines show before the "see more" link, so put the main claim there.

```text
I build AI applications end to end: the UI customers touch, the API behind it, the data it reads, and the deploy it runs on.

For [3] years I built React and Next.js products at [Company A] and [Company B]. I shipped [your best result, for example "a checkout flow used by 200k monthly users"] and worked every week with designers, PMs, and [support / sales / operations] teams. That work taught me to start with the user's problem, not with the code.

Now I build LLM systems. Two recent projects:

- DocuAsk: question answering over [400+] policy PDFs for a fintech compliance team scenario. RAG with pgvector, numbered citations, Google login. [X]% correct answers on a [N]-question eval set. Live demo: [link]
- TicketPilot: a support-ticket agent for an e-commerce scenario. It classifies tickets, looks up orders with tools, and asks a human before any refund. [X]% correct tool choice on [N] test tickets. Live demo: [link]

What I work with:
TypeScript, Node.js, Express, PostgreSQL, pgvector, Claude API, prompt engineering, structured output, tool calling, evals, MCP, Docker, AWS.

What I am looking for:
AI Engineer, Forward Deployed Engineer, or Full-Stack (AI) roles where I work close to customers and ship to production. Remote, or onsite in [Bengaluru / Hyderabad / Pune / Gurugram].

I write about what I learn while building with LLMs: [link to your posts or blog].

Contact: [email]
```

Count the words in your final version. Keep it between 200 and 300 words.

### 3.3 Featured section

Put 3 to 4 items here. Recruiters click Featured more than they scroll.

1. DocuAsk live demo link, with a 1-line description and a screenshot.
2. TicketPilot live demo link, or a 90-second Loom video of the human-approval flow.
3. Your best LinkedIn post about what you learned (for example "How I raised my RAG eval score from 62% to 84%").
4. Your GitHub profile or a short write-up of an eval report.

### 3.4 Skills list

LinkedIn lets you pin skills and add up to 100. Recruiters filter by these words.

- Pin these 3 at the top: `Large Language Models (LLM)`, `Retrieval-Augmented Generation (RAG)`, `TypeScript`.
- Add these: `Generative AI`, `AI Agents`, `Prompt Engineering`, `Node.js`, `Express.js`, `PostgreSQL`, `SQL`, `Vector Databases`, `Docker`, `Amazon Web Services (AWS)`, `REST APIs`, `Next.js`, `React.js`, `OAuth`, `Model Context Protocol`, `LLM Evaluation`, `Technical Communication`, `Customer Engagement`, `Solution Architecture`.
- Link each skill to the project or job where you used it. LinkedIn shows "used at [Company]" or "used in [Project]".
- Remove old skills that point away from the target role (for example `jQuery`, `Bootstrap`, `Photoshop`).

### 3.5 "Open to work" settings

- Turn on "Open to work". Choose "Recruiters only" if you do not want the green photo frame. Both are fine after a layoff. Many recruiters in India filter for the green frame.
- Job titles: add up to 5. Use: AI Engineer, Forward Deployed Engineer, Full Stack Engineer, Generative AI Engineer, Solutions Engineer.
- Locations: Bengaluru, Hyderabad, Pune, Gurugram, plus "Remote" with country India. Add "Remote" worldwide if the option exists for your account.
- Workplace: On-site, Hybrid, Remote. Select all three.
- Start date: "Immediately, I'm actively applying".
- Employment type: Full-time. Add Contract if you accept contract roles as a bridge.
- Also set "Job seeking preferences > Signal interest to recruiters" in LinkedIn settings, if your account shows it.

## 4. Outreach templates

Rules for all outreach:

- One message, one request. Ask for one thing: a referral, a 15-minute call, or the right contact.
- Name the role and include the job link or job ID.
- Prove fit in one line with a number or a link.
- Send on weekdays between 9:00 and 11:00 in the recipient's time zone.
- LinkedIn connection notes have a character limit. The short versions below are under 300 characters. Some free accounts have a lower limit or a monthly cap on notes. If your note does not fit, send the request without a note and send the long version after they accept.
- Count characters before you send. Paste the final text into any character counter.

### 4.1 Recruiter

**Short (connection note, under 300 characters):**

```text
Hi [Name], I saw the [Role] opening at [Company]. I'm a full-stack engineer (3 yrs React/Node) who builds RAG and agent apps; my DocuAsk demo reached [X]% on its eval. Could I send my resume for this role?
```

**Long (message after they accept):**

```text
Hi [Name],

Thanks for connecting. I'm applying for [Role] at [Company] ([job link or ID]).

Why I fit:
- 3 years building React and Next.js products used by [N users / customers].
- I built DocuAsk, a RAG app with citations over [400+] PDFs. [X]% correct answers on a [N]-question eval. Demo: [link]
- I built TicketPilot, a support agent with tool calling and human approval for refunds. Demo: [link]

The role asks for [2 requirements from the job description]. I have done both in these projects.

My resume is attached. I can join [immediately / in N days]. Can we set up a short call this week?

Thanks,
[Your Name]
[phone] | [email]
```

**Follow-up after 5 days:**

```text
Hi [Name], I'm following up on the [Role] role. Since my last message I [one new fact: deployed TicketPilot on AWS / raised my eval score to X% / added Google SSO]. Is the role still open, and is there a good time to talk this week?
```

### 4.2 Hiring manager

**Short (connection note, under 300 characters):**

```text
Hi [Name], I read the [Role] post on your team. I build LLM apps end to end: UI, API, pgvector, evals, deploy. I built [DocuAsk / TicketPilot], close to [their product area]. Open to a 15-min chat?
```

**Long (message after they accept):**

```text
Hi [Name],

Thanks for connecting. I'm interested in the [Role] on your team ([job link]).

I looked at [their product or a recent post/launch]. One thing I noticed: [a specific, kind observation, for example "the onboarding asks customers to upload documents, so retrieval quality on scanned PDFs must matter a lot"].

I built something close to this:
- [Project name]: [one line of what it does]. [Metric]. Demo: [link]
- The hardest part was [one real problem], and I fixed it by [your fix], which moved [metric] from [X] to [Y].

Before this I spent 3 years shipping React/Next.js products and working directly with [support / ops / sales] teams.

Could we talk for 15 minutes this week or next? If you prefer, I can send a 2-minute video walkthrough of the project first.

Thanks,
[Your Name]
```

**Follow-up after 5 days:**

```text
Hi [Name], a short follow-up on [Role]. I made a 2-minute walkthrough of [project] that shows [the part closest to their product]: [link]. If the timing is wrong, could you point me to the right person on the team?
```

### 4.3 Engineer referral

**Short (connection note, under 300 characters):**

```text
Hi [Name], I'm applying for [Role] at [Company]. I saw you work on [team/area]. I build RAG and agent apps in TypeScript (demo: [short link]). Could I ask 2 quick questions about the team?
```

**Long (message after they accept):**

```text
Hi [Name],

Thanks for connecting. I'm applying for [Role] ([job link]) and I would like to learn about the team before I apply.

Two quick questions:
1. What does a normal week look like for engineers on [team]?
2. What skill do strong new hires on your team usually have?

About me: 3 years of React/Next.js, and now building LLM systems end to end. My latest project is [DocuAsk / TicketPilot]: [one line]. [Metric]. Code: [github link]

If you think I fit after you look at it, would you be comfortable referring me? I have attached my resume and a 3-line summary you can paste into the referral form. No problem at all if not.

Thanks,
[Your Name]
```

Attach the 3-line summary to make the referral easy:

```text
[Your Name], full-stack engineer, 3 yrs React/Next.js, now building LLM apps (RAG, agents, evals) in TypeScript.
Built DocuAsk ([X]% eval correctness, deployed on AWS) and TicketPilot (tool-calling agent with human approval).
Applying for [Role], [job ID]. Resume: [link]. Available [immediately / in N days].
```

**Follow-up after 5 days:**

```text
Hi [Name], a short follow-up on my message about [Role]. I know you are busy. If a referral does not work for you, any one tip about the interview would still help me a lot. Thanks either way.
```

### 4.4 Email to a founder

Use this for early-stage AI startups (often 5 to 50 people). Find the email on the company site, on the founder's X/LinkedIn profile, or with the pattern `firstname@company.com`.

```text
Subject: [Role or "Engineer"] for [Company]: built a [their product area] prototype

Hi [Founder first name],

I saw [Company] is building [what they do, in their words] and is hiring for [Role / engineers]. ([job link if any])

I build LLM products end to end. Two examples:
- DocuAsk: RAG over [400+] policy PDFs with numbered citations and Google login. [X]% correct answers on a [N]-question eval. Demo: [link]
- TicketPilot: a support agent that uses tools and asks a human before any refund. [Metric]. Demo: [link]

Before this, I spent 3 years shipping React/Next.js products at [Company], where I [one result with a number].

One idea for [Company]: [a short, specific idea tied to their product, for example "show the source paragraph next to each answer so finance users can check it in one click"]. I can build a small version of it this week if that helps you evaluate me.

Could we talk for 15 minutes?

[Your Name]
[LinkedIn] | [GitHub] | [phone]
```

Follow up after 5 days by replying in the same thread with one new fact or a short demo link. Stop after 2 follow-ups.

## 5. Job tracker

Use Google Sheets or Notion. Do not use a notes file. You need filters, sorting, and counts.

Frontend analogy: the tracker is your state store. Each application is one record. The status column is a state machine. The weekly metrics are derived state, so compute them with formulas, not by hand.

### 5.1 Columns

| Column | Purpose | Example values |
| --- | --- | --- |
| ID | Unique row number for reference | `042` |
| Date found | When you found the role | `2026-12-02` |
| Company | Company name | `[Company]` |
| Company type | Helps you see which segment replies | `AI startup`, `LLM platform`, `SaaS + AI`, `GCC`, `Consultancy` |
| Role title | Exact title from the post | `AI Engineer`, `Forward Deployed Engineer` |
| Fit | Your judgement of match | `High`, `Medium`, `Low` |
| Location | Where the role is | `Remote (India)`, `Bengaluru hybrid` |
| Source | Where you found it | `LinkedIn`, `Naukri`, `Wellfound`, `Instahire`, `Referral`, `Careers page` |
| Job link | URL of the post | `https://...` |
| Date applied | When you applied | `2026-12-03` |
| Resume version | Which resume copy you sent | `v3-FDE`, `v3-fullstack` |
| Contact name | Person you contacted | `[Name], Engineering Manager` |
| Contact type | Kind of outreach | `Recruiter`, `Hiring manager`, `Engineer`, `Founder` |
| Outreach date | When you sent the first message | `2026-12-03` |
| Follow-up date | Next follow-up (outreach date + 5 days) | `2026-12-08` |
| Status | Current stage (see 5.2) | `Screen scheduled` |
| Next action | One concrete next step | `Prepare RAG system design answer` |
| Next action date | When to do it | `2026-12-10` |
| Interview notes | Questions asked, what went well, what to fix | `Asked chunking trade-offs; weak on cost estimate` |
| Compensation notes | Range shared by recruiter, if any | `Recruiter said [range]` |

### 5.2 Status values

Use one value at a time. Move forward or to a closed state.

| Status | Meaning |
| --- | --- |
| `Saved` | Found the role, not applied yet |
| `Applied` | Application sent |
| `Outreach sent` | Applied and messaged a person |
| `Replied` | A person replied |
| `Screen scheduled` | Recruiter or first call booked |
| `Screen done` | First call finished |
| `Technical` | In coding, design, or take-home rounds |
| `Final` | Final round or hiring manager round |
| `Offer` | Offer received |
| `Accepted` | Offer accepted |
| `Rejected` | Company said no |
| `Withdrawn` | You stopped the process |
| `No response` | No reply 21 days after applying and after 2 follow-ups |

### 5.3 Weekly metrics block

Put this block on a second sheet or at the top of the Notion page. Fill it every Sunday (Day 7).

```text
Week: [N]   Dates: [start] – [end]

Applications sent:          [ ]   target 30 (5/day x 6 days)
Outreach messages sent:     [ ]   target 18 (3/day x 6 days)
Follow-ups sent:            [ ]
Replies received:           [ ]
Reply rate:                 [replies / outreach messages x 100] %
Recruiter screens:          [ ]
Technical rounds:           [ ]
Final rounds:               [ ]
Offers:                     [ ]
LinkedIn posts published:   [ ]   target 2
Mock interviews done:       [ ]   target 2

What worked this week:      [ ]
What to change next week:   [ ]
```

In Google Sheets, compute counts with formulas. Example: `=COUNTIFS(Tracker!J:J, ">="&B1, Tracker!J:J, "<="&C1)` counts applications where column J (Date applied) is between the start date in `B1` and the end date in `C1`.

How to read the numbers:

- Reply rate under 10% after 2 weeks: change your outreach text and your headline. Add a demo link to every message.
- Many replies, few screens: your resume does not match the roles. Change the top third of the resume.
- Many screens, few technical rounds: practise your 2-minute story and project walkthrough (`05-interview-prep.md`).
- Many technical rounds, no finals: practise decomposition and system design rounds (`05-interview-prep.md`).

## 6. Weekly checklist and daily routine

### 6.1 Weekly checklist, weeks 2 to 6

Week 1 has no applications (see `02-six-week-plan.md`). Set up the resume, LinkedIn, and the tracker during week 1. Applications start in week 2.

**Week 2**

- [ ] LinkedIn headline, About, and "Open to work" updated
- [ ] Resume v1 done with the Summary, Skills, and Experience bullets rewritten (section 2.1)
- [ ] Job tracker created with all columns from section 5.1
- [ ] 5 applications per day (30 this week)
- [ ] 3 outreach messages per day (18 this week)
- [ ] 2 LinkedIn posts (example: "What I learned calling an LLM API for the first time as a frontend dev")
- [ ] 1 mock interview: your 2-minute introduction
- [ ] Project progress: DocuAsk repo created, first API route working

**Week 3**

- [ ] 5 applications per day (30 this week)
- [ ] 3 outreach messages per day (18 this week)
- [ ] Follow-ups sent for all week 2 outreach (5 days after each message)
- [ ] 2 LinkedIn posts (example: a short screen recording of DocuAsk answering with citations)
- [ ] 2 mock interviews: 1 coding, 1 project walkthrough
- [ ] Project progress: DocuAsk working end to end with an eval score
- [ ] Resume v2: DocuAsk bullets added with real eval numbers

**Week 4**

- [ ] 5 applications per day (30 this week)
- [ ] 3 outreach messages per day (18 this week)
- [ ] Follow-ups sent for all week 3 outreach
- [ ] 2 LinkedIn posts (example: "How human approval works in my refund agent")
- [ ] 2 mock interviews: 1 LLM system design, 1 decomposition round
- [ ] Project progress: TicketPilot tools, agent loop, approval flow, and MCP server working, with an eval score
- [ ] LinkedIn Featured section has the DocuAsk demo

**Week 5**

- [ ] 5 applications per day (30 this week)
- [ ] 3 outreach messages per day (18 this week)
- [ ] Follow-ups sent for all week 4 outreach
- [ ] 2 LinkedIn posts (example: eval results before and after a change, with numbers)
- [ ] 3 mock interviews: coding, system design, customer role-play
- [ ] Project progress: DocuAsk and TicketPilot in Docker and deployed with live links
- [ ] Resume v3: TicketPilot bullets added; tailored copies for FDE and Full-Stack (AI)
- [ ] 5 founder emails to AI startups (section 4.4)

**Week 6**

- [ ] 5 applications per day (30 this week)
- [ ] 3 outreach messages per day (18 this week)
- [ ] Follow-ups sent for all week 5 outreach
- [ ] 2 LinkedIn posts (example: a 90-second demo video of TicketPilot)
- [ ] 3 mock interviews: one full loop (intro, coding, decomposition, behavioural)
- [ ] Project progress: polish only; fix bugs that interviewers found; record walkthrough videos
- [ ] Prepare for every scheduled interview with notes in the tracker

Weekly totals across weeks 2 to 6: 150 applications and 90 outreach messages. Quality matters: send outreach only for High and Medium fit roles.

### 6.2 Daily job-search routine (60 to 80 minutes)

Do this block at the same time every study day, inside Indian working hours (10:00 to 18:30 IST), because recruiters in India reply during working hours. The timetable in `02-six-week-plan.md` puts it at 16:15.

| Minutes | Step | Detail |
| --- | --- | --- |
| 0–10 | Check replies | Read LinkedIn messages, email, and Naukri messages. Reply to every person on the same day. Update the Status column. |
| 10–25 | Find roles | Run 2 to 3 saved searches from `01-role-and-gaps.md` (Section 3.13). Add 8 to 10 new roles to the tracker as `Saved`. Mark Fit. |
| 25–50 | Apply to 5 | Apply to the 5 best-fit roles. For High-fit roles, change the resume Summary and top skills (5 minutes each). |
| 50–65 | Outreach to 3 | For 3 of today's applications, find one person (recruiter, hiring manager, or engineer). Send the short connection note. Set Follow-up date = today + 5 days. |
| 65–75 | Follow-ups | Filter the tracker for today's Follow-up date. Send the follow-up template. |
| 75–80 | Log | Update the tracker. Write one line in Next action for each active row. |

If you have only 60 minutes, cut the "Find roles" step to 5 minutes and use roles saved the day before.

On Day 7 (the lighter day), use 30 minutes to fill the weekly metrics block and 30 minutes to write next week's 2 LinkedIn posts.

### 6.3 Where to find roles

| Source | What to use it for | Tip |
| --- | --- | --- |
| LinkedIn Jobs | Largest volume for India and remote roles | Save the boolean searches from `01-role-and-gaps.md` and turn on daily alerts. |
| LinkedIn posts | Roles shared by founders and engineers before they reach job boards | Search posts for `hiring AI engineer`, `hiring forward deployed`, `#hiring GenAI` and sort by Latest. |
| Naukri | Indian SaaS companies, GCCs, consultancies | Keep your Naukri profile updated daily; recently updated profiles rank higher in recruiter search. |
| Wellfound | AI startups, India and global remote | Fill the profile completely. Founders often message candidates directly there. |
| Instahire | Indian tech roles with faster screening | Check its current search options and alerts. Use the keyword lists from Part 1. |
| Company careers pages | LLM platform and AI-native companies | Check 10 target companies every week. Many post on Greenhouse, Lever, or Ashby first. |
| Google X-ray searches | Roles on Greenhouse, Lever, and Ashby boards | Use the `site:` searches from `01-role-and-gaps.md` with the Past week filter. |
| YC Work at a Startup | Y Combinator startups, many AI-first, some hire in India or remote | Filter by remote and by role. |
| Hacker News "Who is hiring?" | Monthly thread with many remote AI roles | Search the page for `LLM`, `remote`, `India`. |
| Communities | Referrals and early role posts | Join local AI meetups in Bengaluru, Hyderabad, Pune, or Gurugram, and AI engineering Discord or Slack groups. Help others first; ask for referrals later. |
| Your former colleagues | Warm referrals | Message 2 former colleagues per week. Tell them the exact role type you want. |
