# T4. Vibe-Coded Implementation

## 1. Tool

| Item | Value |
|---|---|
| Vibe-coding platform | **Claude (claude.ai)**, agent mode with file tools, shell and browser testing |
| Model | **Claude Opus 5.5** (Anthropic) — shown in the claude.ai interface |
| Plan | Free tokens / existing account, no paid subscription bought for this task |
| Dates | 2026-12-05 (iteration 1), 2026-12-06 (iteration 2) |

## 2. Exact initial prompt

The generation was driven by a sequence of short prompts in Russian (exact text, typos kept):

> **P1:** давай сделаем сайт для софта я щас тебе отправлю критерий
>
> **P2:** *(attached `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`)* вот тут файл пдф не торопись спокойно. анализируй и делаем шаг за шагом

After the assistant analysed the assignment and asked 12 questions, the student answered with the content brief (full text in `03_AI_Evidence.pdf`, exchange E-03) and confirmed details:

> **P4:** да оставь просто как IT 2.верно 3.да можешь оставит так 4.нет все проекты оставь без ссылки и последний я тебе отправлю фотку щас

**Context engineering.** Instead of a vague "make me a website", the assistant was given: the full assignment PDF (requirements and grading), the student's verified personal content, explicit constraints (InfinityFree, no paid services, 3 languages, privacy rules), and then the requirements (`docs/01_requirements.md`) and design (`docs/03_design.md`) it had written were used as the specification for code. `AGENTS.md` records these rules for any later agent session.

## 3. First usable output

- Git tag **`v0.1`** (commit `f8654fc`) — "First usable AI-generated version".
- It contained: 6 HTML pages, `css/style.css`, `js/i18n.js` (110 keys × 3 languages), `js/main.js`, own photo, favicon, `.htaccess`, test scripts, README, AGENTS.md, LICENSE.
- Screenshot of the first output: `evidence/screens/desktop_index_en.png` (prototype, checkpoint CP-03).

## 4. Technologies

Semantic HTML5 (`header`, `nav`, `main`, `section`, `article`, `footer`, one `h1` per page), one CSS file with custom properties and mobile-first media queries, vanilla JavaScript (no libraries), Apache `.htaccess` on InfinityFree. Content is separated from presentation: all texts are in `js/i18n.js`, layout in `css/style.css`, behaviour in `js/main.js`.

## 5. Inspection of generated files — what was removed or corrected

| # | Found in generated output | Action |
|---|---|---|
| I-01 | First version of `tools/form_test.py` contained dead experimental code (unused `route`, no-op `with` block, `beforeunload` listener) | Rewritten as clean PASS/FAIL test suite |
| I-02 | `main` vertical padding silently overridden by `.container` (CSS specificity bug) | Fixed with `main.container` selector |
| I-03 | Mobile header overflowed at 375 px (menu button wrapped to a 2nd line) | Smaller gaps and language-button padding < 400 px |
| I-04 | Translucent sticky header made page text show through the open mobile menu | Solid background |
| I-05 | Photo `alt` text described the old balcony photo after the photo was replaced | Alt text updated in all 3 languages |
| I-06 | Brand icons (GitHub/LinkedIn logos) would be third-party trademarks | Replaced with generic self-drawn SVG icons |
| I-07 | Project links to unpublished repositories | Removed (student decision); no fabricated URLs |
| I-08 | Placeholder text / lorem ipsum, unused CSS classes, npm packages | None present (checked: `grep -ri lorem`, 0 dependencies) |
| I-09 | Secrets | None: `git grep -iE "password|secret|token|api_key"` → no matches in site code |

No achievements, certificates, numbers or technologies were invented: every claim on the site comes from the student's brief (see `docs/02_content_privacy_ethics.md`, column "Source / owner").

## 6. Repository and commits

Repository: `https://github.com/Nurzhan2007/tsis01-personal-website` *(student to confirm URL)*.
Commit history follows the `area: message` convention from `AGENTS.md`:

```
07cfbc2 fix(a11y): DOM order of header matches visual focus order on desktop (review A4)
71a385c test: CSP, no-JS and keyboard regression checks
726a34e fix: return focus on Escape, keep ?lang on internal links (review A3, C1)
442e4dc fix(a11y): no-JS fallback for mobile navigation (review A2)
9f8acfe fix(security): add Content-Security-Policy, remove inline styles (review A1)
7c14910 site: show full original portrait in rounded-square frame (owner request)
c5755a0 fix: tighter crop of profile photo for circular frame
077b264 site: replace profile photo with studio portrait, update alt texts
f8654fc docs: README, AGENTS.md instructions and MIT licence          ← tag v0.1
449ab0f test: Playwright screenshot, form and i18n checks
3f63b1e i18n: KZ/RU/EN dictionary and language engine with form validation
dbc1114 site: page structure, styles, photo and hosting config
c2daebb docs: sitemap, wireframes, UML diagrams and architecture (T3)
ce3e52d docs: requirements baseline, backlog and privacy review (T1, T2)
```
