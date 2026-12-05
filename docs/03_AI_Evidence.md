# 03 — AI Evidence

**Student:** Kazygul Nurzhan, IT3-2401AI · **Course:** Software Engineering, TSIS #01
**Vibe-coding platform:** Claude (claude.ai), agent mode · **Model:** Claude Opus 5.5 (Anthropic) · **Dates:** 2026-12-05 – 2026-12-06
**No paid subscription was bought for this work.**

> **Complete responses.** The full, unedited conversation (every prompt and every complete response, including tool runs and screenshots) is attached as **Appendix A** — an export of the claude.ai chat. The table below gives the exact prompts and a summary of each response with my evaluation.

## Exchanges

### E-01 — Planning (analysis of the assignment)
**Exact prompts:**
> давай сделаем сайт для софта я щас тебе отправлю критерий

> *(attached Lesson_14_-_Software_Engineering_-_TSIS_01.pdf)* вот тут файл пдф не торопись спокойно. анализируй и делаем шаг за шагом

**Response (summary):** Read all 55 pages incl. screenshots; listed the 4 submission files, site requirements, 8 tasks, submission e-mail rules; warned the deadline is 2026-12-06 23:59; proposed no authentication; proposed a 7-step plan; asked 12 content questions.
**My evaluation:** Useful and accurate against the PDF. **Problem:** it addressed me with a wrong name taken from older context → I corrected it (E-02).

### E-02 — Planning (correction and content brief)
**Exact prompts:**
> нет я Kazygul Nurzhan а не Рамазан

> *(content brief — 12 answers: KBTU, IT/AI, group IT3-2401AI, school-lyceum No. 266 Kazaly district, 8 subjects, hobbies, extracurricular, 4 projects, plans, contacts, photo, style "minimal like Karpathy with small animations")*

**Response (summary):** Checked my GitHub — only `Online_Class_Schedule` exists publicly; wrote `01_requirements.md` (12 FR, 8 NFR, 7 user stories, 10 AC, backlog, 2 iterations) and `02_content_privacy_ethics.md`; asked 4 clarifications (official major, year, achievements, project links).
**My evaluation:** Good: it did not invent links or achievements and asked instead. I checked every fact in the documents.

### E-03 — Requirements confirmation → design and implementation
**Exact prompt:**
> да оставь просто как IT 2.верно 3.да можешь оставит так 4.нет все проекты оставь без ссылки и последний я тебе отправлю фотку щас

**Response (summary):** Updated requirements; wrote `03_design.md`, sitemap, wireframes, sequence + component diagrams (Mermaid); generated the site (6 pages, i18n with 110 keys × 3 languages, CSS, JS, `.htaccess`); cropped my photo so that other people in the background were removed; ran Playwright tests (9/9) and screenshots; fixed mobile header overflow, padding and transparent menu; created git repo with 6 commits and tag `v0.1`.
**My evaluation:** Main implementation step. Problems found in screenshots were fixed before v0.1. I checked the result visually and opened the project locally.

### E-04 — Implementation (owner feedback, refactoring of content)
**Exact prompts:**
> как открыть полноценный проект

> измени фото на эту *(new studio photo)*

> содержи там формат как я тебе отправил потому что там видно только лицо

**Response (summary):** Explained 3 ways to open the project; replaced the photo and updated the alt text in 3 languages; first crop was too tight, then used the full photo with a rounded-square frame, 240 px.
**My evaluation:** The first crop did not match what I wanted — **corrected** by my second prompt. Alt-text update was a good catch.

### E-05 — Deployment and debugging
**Exact prompts:**
> так теперь что мне делать

> *(screenshots of InfinityFree: create account, File Manager, Upload & Extract, SSL error "The domain is not a valid domain name", SSL message "Free subdomains no longer support custom SSL certificates")* теперь как

**Response (summary):** Step-by-step deployment guide; warned me that my hosting password was visible in a screenshot and told me to regenerate it; noticed the zip was uploaded without extraction; found the trailing dot in the domain; explained that free subdomains use a system-wide certificate.
**My evaluation:** Very practical. The security warning about the password was important. I verified the live site myself.

### E-06 — Testing
**Exact prompts:**
> *(6 screenshots of the live site: KZ home, KZ education, RU projects, RU form errors, 404, mobile 440 px; then mobile menu)* все эти скриншоты пока хватает

**Response (summary):** Mapped screenshots to tests; ran Lighthouse (100/100/100/100), privacy grep, secret scan, keyboard Tab-order test; found focus-order defect and fixed it.
**My evaluation:** The automatic tests found a real accessibility defect I would not have noticed.

### E-07 — Agentic code review and refactoring
**Exact prompt:**
> Сделай code review сайта по требованиям, безопасности, доступности и поддерживаемости
**Response (summary):** 7 findings: A1 CSP, A2 no-JS navigation, A3 Escape focus, A4 focus order, C1 separate language folders, R1 reCAPTCHA, R2 innerHTML.
**My evaluation:** Accepted A1–A4 after reproducing them; **corrected** C1 (kept one HTML set, added `?lang=` links instead of 3 copies); **rejected** R1 (third-party tracking, no server form) and R2 (XSS risk). All fixes re-tested.

### E-08 — Question about hosting
**Exact prompt:**
> у меня вопрос сколько времени работат будет наш сайт

**Response (summary):** No fixed end date; InfinityFree deactivates sites with no visits for about a month and deletes them ~20 days later; warning e-mails are sent; GitHub is the backup. Sources: InfinityFree forum / knowledge base.
**My evaluation:** Answer was backed by sources; added to hosting limitations.

## Overall evaluation

- **What worked:** giving the full assignment and my real data first (context engineering) produced requirements, design, code and tests that are consistent with each other; automated tests made "done" measurable.
- **What I had to correct:** wrong name from older context; over-cropped photo; one review suggestion (C1) over-engineered; two suggestions rejected.
- **What I verified myself:** all personal facts, Kazakh and Russian texts, live site in all languages and on mobile, every accepted review finding.

## Appendix A
Full export of the claude.ai conversation (all prompts and complete responses) — *attach here as PDF pages (claude.ai → Share / Print to PDF)*.
