# Portfolio redesign: AI Engineer, remote — design

Date: 2026-12-13 · Branch: `redesign-ai-engineer` · Status: waiting for Harold's approval

## Why
The current site (hkt-portfolio.vercel.app) is a year old and presents Harold as a "Full-stack Engineer (Flask + Tailwind)". It is missing his current AI Engineer role at Maharum and his strongest results. The new site must back up his new CV when he applies for **remote AI Engineer jobs paid in USD**.

## Who it's for and what success looks like
- Recruiters and hiring managers who have just read the CV and want proof.
- In about 30 seconds a visitor sees the three results (80% / 70% / 90%+), opens one case study, and finds the CV download or contact.

## Goals
- Lead with real work results, explained as case studies with architecture diagrams.
- Match the CV: same title, numbers, dates and wording (source: `~/Documents/personal/career/cv-ai-engineer.html`).
- Easy for a non-technical recruiter to read, convincing for an engineer.

## Non-goals
- No blog, CMS, analytics, contact form or dark-mode toggle.
- No screenshots of company systems.

## Anti-goals (fails even if it "works")
- Looks AI-generated: purple/cyan gradients, glows, neon on dark, stacks of floating cards.
- Shows confidential details: internal app names, client names, data, or screenshots from Maharum or Alfamart.
- Publishes Harold's phone number.
- Numbers that differ from the CV.

## Constraints
- Plain HTML + one shared CSS file, served as-is by Vercel. No build step, no framework, no external JS.
- Architecture diagrams only (Harold's rule for work projects). Drawn as inline SVG.
- Colour: white/neutral surfaces, near-black text, one blue accent (`#1f4e8c`) used sparingly (Harold prefers calm colour).
- Readable sizes: body text ≥ 16px, labels ≥ 12px, WCAG AA contrast.
- Works on mobile (360px wide) and desktop.

## Approaches considered
1. **Plain HTML + CSS — chosen.** Same setup as the existing repo, zero Vercel config, fastest pages. Cost: some copy-paste between case-study pages.
2. Astro with Markdown case studies. Easier to add case studies later, but adds Node, a build step and Vercel build settings for a ~5-page site.
3. Next.js / React. Rejected: built for apps, too heavy for a portfolio.

## Look: A · Engineering notebook (picked by Harold)
White, docs-like, monospace micro-labels (e.g. `CASE STUDY · MAHARUM`), bold sans headlines, thin grey borders, diagrams shown up front.

## Pages
```
index.html
 ├ Header: name · Work · Projects · Experience · Contact
 ├ Hero: "AI ENGINEER · REMOTE · UTC+7", one-line pitch,
 │       [Download CV] [GitHub] [Email] [LinkedIn]
 ├ Work: 3 case-study cards (mini diagram + result number + link)
 ├ Projects: Stokoko, IndoBART summarizer, AI Email Assistant, River Tubing (links)
 ├ Experience: Maharum, Alfamart, UKSW (TA + promotion), short timeline
 └ Contact: email, LinkedIn, GitHub

work/sales-order-agent.html
work/reporting-agents.html
work/company-rag.html
   Each: Problem → What I built → Architecture diagram → Result → Stack → Back to work
```

## Case study content (from Harold, this session)
1. **Sales-order agent (Maharum).** Agentic chatbot in the sales module, Claude API, connects to various system tools so the sales team can create sales orders. Result: 80% faster order processing, lower labor cost.
   Diagram: Sales team chat → FastAPI service → Claude agent → tools (lookups, pricing, create order) → company system → order confirmation.
2. **Reporting agents (Maharum).** Tool-using agents calling internal APIs to automate recurring finance and sales canvassing reports and product sample requests. Result: 70% less manual processing time.
   Diagram: Schedule or request → agent → internal APIs/data → report generated → delivered to team.
3. **Company RAG (Maharum, building on Alfamart RAG work).** RAG over company documents and data for HR, Finance and Sales. LangChain + pgvector; Claude API, with local Qwen on Ollama for sensitive data; monitoring first with Langfuse, now in-house. Result: 90%+ answer accuracy (rough estimate; site says "90%+").
   Diagram: Documents → chunk + embed → pgvector; Question → retrieve → LLM (Claude or local Qwen) → answer; monitoring alongside.

Tool and system names in diagrams stay generic (e.g. "pricing tool", "company system").

## CV download
`cv/Harold-Tanuwijaya-AI-Engineer-CV.pdf`: a public copy of the current CV **without the phone number**, generated from the career folder's HTML.

## Housekeeping
- Remove `SESSION_SUMMARY.md` (IndoBART notes, unrelated to the site).
- Old `projects.html` is replaced; old `index.html` is rewritten.
- `.superpowers/` and `.impeccable/` stay out of git.

## Left to the builder (Claude's calls)
- Exact copy for pitch and case studies, kept consistent with the CV.
- Diagram layout and SVG drawing style.
- Font: system font stack (no web-font download), monospace stack for labels.
- Page `<title>`, meta description and Open Graph tags for link previews.

## Delivery
Local preview only. Nothing is pushed or deployed until Harold says so.
