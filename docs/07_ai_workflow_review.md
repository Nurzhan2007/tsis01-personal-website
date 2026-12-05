# T7. AI Workflow and Agentic Code Review

## 1. AI-use record

| Field | Value |
|---|---|
| Tool / platform | Claude (claude.ai), agent mode (file editing, shell, headless Chrome) |
| Model | Claude Opus 5.5 (Anthropic) |
| Dates | 2026-12-05 – 2026-12-06 |
| Subscriptions bought | None |

| # | Phase | Prompt summary | Output used | Problems found | Changes made | Verification |
|---|---|---|---|---|---|---|
| E-01 | Planning | Analyse TSIS PDF, work step by step | Task breakdown, deliverables list, deadline warning, 12 content questions | Assistant first used a wrong name from an older context | Student corrected the name → all docs use "Kazygul Nurzhan" | Read against PDF pages 17–54 |
| E-02 | Planning / requirements | Student content brief + confirmations | `01_requirements.md`, `02_content_privacy_ethics.md` | Brief contained "to confirm" notes (major, group); achievements empty; 3 of 4 project repos not found on GitHub | Asked student; major = Information Technology, 3rd year; achievements limited to verifiable items; project links removed | Student confirmation; `git ls-remote` check of repos |
| E-03 | Design + implementation | Build the site from requirements + design | `03_design.md`, Mermaid diagrams, wireframes, full site v0.1 | Header overflow on mobile, missing padding, translucent menu | Fixed before tag v0.1 | Playwright screenshots |
| E-04 | Implementation (owner feedback) | "измени фото на эту", "содержи там формат как я тебе отправил…" | New photo, rounded frame | Over-cropped photo; outdated alt text | Full photo, alt text updated in 3 languages | Screenshot review by student |
| E-05 | Deployment / debugging | InfinityFree steps, screenshots of errors | Step-by-step guidance | Zip uploaded without extraction; SSL form rejected domain with trailing dot; free subdomains cannot get custom SSL | Used Upload & Extract; removed dot; documented system-wide SSL as hosting limitation | Live site screenshots |
| E-06 | Testing | Live checks + automated tests | `06_testing.md`, 4 test scripts, Lighthouse | Keyboard order mismatch found by test | Fixed (D-07) | Tests re-run: all pass |
| E-07 | Review / refactoring | Agentic code review against requirements, security, accessibility, maintainability | Findings below | See §3 | See §3 | Tests + manual verification |
| E-08 | Question | "сколько времени работать будет наш сайт" | Inactivity policy explanation with sources | — | Added to hosting limitations | InfinityFree forum/knowledge base |

Full prompts and responses: `03_AI_Evidence.pdf`.

## 2. Context engineering

The agent was not asked "make a website". It received, in this order: (1) the full assignment PDF, (2) the student's verified content and privacy decisions, (3) its own requirements and design documents as the specification, (4) the repository map and conventions in `AGENTS.md`, (5) concrete evidence (screenshots of the live site and hosting panel) for debugging. Tests (`tools/*.py`) gave the agent an objective pass/fail signal instead of "looks fine".

## 3. Agentic code review

**Prompt:** "Review the code of the website against the requirements (docs/01_requirements.md), security, accessibility and maintainability. List concrete findings with file and line, severity and a proposed fix."

| ID | Finding (agent) | Decision | Reason / evidence |
|---|---|---|---|
| A1 | No Content-Security-Policy; inline `style` attributes in footer would block a strict CSP. *Security, medium.* | **Accepted** | Added CSP in `.htaccess`, moved inline style to CSS. Verified: `csp_nojs_test.py` → 0 CSP violations on 6 pages (TC-16). Commit `9f8acfe`. |
| A2 | On mobile the nav list is hidden by CSS and opened only by JS → with JS disabled the site has no navigation. *Accessibility/dependability, medium.* | **Accepted** | Added `<noscript>` stylesheet showing a plain nav and hiding non-working controls. Verified TC-19, screenshot `mobile_nojs_home.png`. Commit `442e4dc`. |
| A3 | Escape closes the mobile menu but keyboard focus stays on a now-hidden link. *Accessibility, low.* | **Accepted** | Focus returns to the menu button. Verified in `csp_nojs_test.py`. Commit `726a34e`. |
| A4 | Desktop focus order (language switch before navigation) differs from the visual order (WCAG 2.4.3). *Accessibility, low.* | **Accepted** | Header DOM reordered, CSS `order` keeps mobile layout. Verified by Tab-order script at 1280 and 375 px. Commit `07cfbc2`. |
| C1 | Language persistence depends only on `localStorage`; agent proposed generating separate `/kk/`, `/ru/`, `/en/` copies of every page. *Maintainability/dependability.* | **Corrected** | The problem is real (storage can be blocked in private modes), but 3 copies of every page contradict DD-02 and would let translations drift. Corrected solution: keep one HTML set and append `?lang=` to internal links. Verified: links become `contact.html?lang=ru#privacy` (TC-04). Commit `726a34e`. |
| R1 | Add Google reCAPTCHA to the contact form against spam. *Security.* | **Rejected** | The form never sends data to a server (mailto), so there is nothing for bots to submit; reCAPTCHA loads a third-party script with tracking cookies, contradicting NFR-04 (no tracking) and the new CSP. |
| R2 | Use `innerHTML` in `applyLang` so translations can contain bold/links. *Maintainability.* | **Rejected** | Plain-text translations are sufficient; `innerHTML` would create an XSS path if a translation string were ever edited carelessly (NFR-05). |

Every accepted finding was reproduced by the student/agent before fixing and re-tested after the fix (see `06_testing.md`, defects D-05…D-07).
