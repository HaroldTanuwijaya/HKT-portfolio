# Portfolio Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the year-old portfolio with a static "engineering notebook" site that proves Harold's AI Engineer results to remote recruiters.

**Architecture:** Plain HTML pages sharing one stylesheet, diagrams as inline SVG, served as-is by Vercel. A Python check script (stdlib only) guards the rules a browser can't: no phone number, no broken local links, numbers match the CV, no banned look.

**Tech Stack:** HTML5, CSS (no framework), inline SVG, Python 3 stdlib (`html.parser`, `pathlib`, `re`) for checks, headless Chrome for the CV PDF.

**Spec:** `docs/superpowers/specs/2026-12-13-portfolio-redesign-design.md`

## Global Constraints

- No build step, no framework, no external JS, no web fonts, no CDN.
- Colours: surfaces `#ffffff` / `#f6f7f8`, text `#111111`, muted `#555555`, borders `#e3e5e8`, one accent `#1f4e8c`. No gradients, no coloured glows/shadows.
- Body text ≥ 16px; labels ≥ 12px; WCAG AA contrast.
- Layout works at 360px and 1280px wide.
- Numbers exactly: `80%` (sales orders), `70%` (reporting), `90%+` (RAG accuracy).
- Title string: `AI Engineer`. Location line: `Remote · UTC+7`.
- Never in any served file: the phone number (`0054` / `+62 819`), internal app names, screenshots.
- Copy in English; dates and roles match `~/Documents/personal/career/cv-ai-engineer.html`.

## Review Focus

1. **Phone number leaking** through page text or the public CV PDF → `check_site.py` scans HTML/CSS (`test_no_phone_number`, Task 1); the PDF's text is read back and checked in Task 4 Step 2.
2. **Broken relative links** between `index.html` and `work/*.html` (e.g. missing `../`) → `test_local_links_resolve` (Task 1).
3. **Mobile overflow** at 360px from wide SVG diagrams → SVGs use `viewBox` + `width:100%`; checked in Task 5 browser pass.
4. **Number drift** between pages and CV → `test_result_numbers_present` (Task 1).
5. **Repo-internal files served publicly** (`docs/`, `.superpowers/`, `scripts/`) → `.vercelignore`, `test_vercelignore_covers_internal` (Task 1).

---

### Task 1: Site checker + housekeeping

**Files:**
- Create: `scripts/check_site.py`, `scripts/test_check_site.py`, `.vercelignore`
- Delete: `SESSION_SUMMARY.md`

**Interfaces:**
- Produces: `python3 -I scripts/check_site.py` → exit 0 and prints `OK` when the site passes; otherwise prints one line per problem and exits 1. Functions: `served_files(root: Path) -> list[Path]`, `find_phone_numbers(text: str) -> list[str]`, `broken_local_links(root: Path) -> list[str]`, `missing_numbers(root: Path) -> list[str]`, `banned_styles(css: str) -> list[str]`.

- [ ] **Step 1: Write failing tests** in `scripts/test_check_site.py` (`unittest`):
  - `test_no_phone_number`: `find_phone_numbers("call +62 819 5300 0054")` returns 1 item; `"80% faster"` returns `[]`.
  - `test_local_links_resolve`: temp dir with `index.html` linking `work/a.html` (missing) → 1 problem; after creating it → `[]`. `http(s):`, `mailto:` and `#` links ignored.
  - `test_result_numbers_present`: temp `index.html` missing `90%+` → problem names `90%+`.
  - `test_banned_styles`: `"background: linear-gradient(...)"` and `"box-shadow: 0 0 20px #7c3aed"` each flagged; `"box-shadow: 0 1px 2px rgba(0,0,0,.08)"` not.
  - `test_vercelignore_covers_internal`: real `.vercelignore` contains `docs/`, `scripts/`, `.superpowers/`, `.impeccable/`.
- [ ] **Step 2:** `python3 -I -m unittest scripts/test_check_site.py` → FAIL (module missing).
- [ ] **Step 3:** Implement `scripts/check_site.py`. Served files = `*.html`, `*.css` outside ignored dirs; PDFs are only checked for existence (their text is verified in Task 4).
- [ ] **Step 4:** Create `.vercelignore` (`docs/`, `scripts/`, `.superpowers/`, `.impeccable/`, `*.md`), delete `SESSION_SUMMARY.md`. Run tests → PASS.
- [ ] **Step 5:** Commit `chore: add site checker, vercelignore; remove stray notes`.

### Task 2: Shared stylesheet + home page

**Files:**
- Create: `assets/site.css`
- Replace: `index.html`
- Delete: `projects.html`

**Interfaces:**
- Produces CSS classes used by Task 3: `.wrap` (max-width 960px), `.label` (monospace, 12px, uppercase, accent), `.card`, `.btn`, `.btn-primary`, `.diagram` (SVG wrapper, `width:100%`), `.result` (accent number), `.back-link`.
- Produces anchors `#work`, `#projects`, `#experience`, `#contact`.

- [ ] **Step 1:** Write `assets/site.css` per Global Constraints (system font stack `-apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`; mono `ui-monospace, Menlo, Consolas, monospace`).
- [ ] **Step 2:** Write `index.html` sections in spec order: header nav, hero (label `AI ENGINEER · REMOTE · UTC+7`, H1 pitch "I build LLM agents and RAG systems that businesses actually use.", buttons Download CV → `cv/Harold-Tanuwijaya-AI-Engineer-CV.pdf`, GitHub, Email, LinkedIn), 3 work cards each with a mini inline-SVG flow and link to `work/<slug>.html`, projects (4 cards with links from the CV), experience timeline (CV dates), contact. Include `<title>`, meta description, Open Graph title/description.
- [ ] **Step 3:** Delete `projects.html`. Run `python3 -I scripts/check_site.py` → only failures are the not-yet-created `work/*.html` and `cv/*.pdf` links.
- [ ] **Step 4:** Commit `feat: new home page and stylesheet`.

### Task 3: Case study pages

**Files:**
- Create: `work/sales-order-agent.html`, `work/reporting-agents.html`, `work/company-rag.html`

**Interfaces:**
- Consumes: Task 2 classes, `../assets/site.css`.

- [ ] **Step 1:** Each page: label `CASE STUDY · MAHARUM` (RAG: `CASE STUDY · MAHARUM + ALFAMART`), H1, sections Problem / What I built / Architecture / Result / Stack, back link `../index.html#work`. Content and diagram nodes exactly as the spec's "Case study content"; tool names generic.
- [ ] **Step 2:** Full-size inline SVG diagram with `viewBox`, boxes in `#ffffff` with `#555555` strokes, arrows `#555555`, the result node outlined in accent. `<title>` inside SVG for accessibility.
- [ ] **Step 3:** `python3 -I scripts/check_site.py` → only the CV PDF link fails.
- [ ] **Step 4:** Commit `feat: case study pages with architecture diagrams`.

### Task 4: Public CV without phone number

**Files:**
- Create: `cv/Harold-Tanuwijaya-AI-Engineer-CV.pdf`

- [ ] **Step 1:** Copy `~/Documents/personal/career/cv-ai-engineer.html` to the scratchpad, remove ` · +62 819 5300 0054`, render with headless Chrome (`--print-to-pdf`, `--no-pdf-header-footer`) into `cv/`.
- [ ] **Step 2:** Read the PDF's text back: it contains `haroldtanu@gmail.com` and no `+62` / `0054`; one page. Then `python3 -I scripts/check_site.py` → `OK`.
- [ ] **Step 3:** Commit `feat: public CV download without phone number`.

### Task 5: Browser verification + audit

- [ ] **Step 1:** Serve locally (`python3 -m http.server` from repo root) and open in the Browser pane at 1280px and 360px: no horizontal scroll (`document.documentElement.scrollWidth <= innerWidth`), all nav anchors and case-study links work, no console errors.
- [ ] **Step 2:** Run the impeccable design hook / audit on `index.html` and `work/*.html`; fix real findings.
- [ ] **Step 3:** Run `python3 ~/Documents/personal/coding-standards/tools/audit_names.py scripts` and the unit tests; fix warnings worth fixing.
- [ ] **Step 4:** Screenshots of home (desktop + mobile) and one case study for Harold. Commit any fixes `fix: verification pass`.

Nothing is pushed. Deploying waits for Harold.
