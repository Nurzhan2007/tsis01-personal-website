# AGENTS.md — instructions for AI coding agents

## Scope
Static personal website of Nurzhan Kazygul (KBTU, Information Technology, 3rd year).
Pages: index, education, projects, activities, contact, 404. Languages: kk, ru, en.
Out of scope: login/authentication, databases, analytics, cookies, external CDNs, frameworks, build tools.

## Commands
- Serve locally: `python3 -m http.server 8000 -d site`
- Screenshots + overflow check: `python3 tools/shots.py <page>:<lang> ...`
- Form / language tests: `python3 tools/form_test.py`
- Translation key check: `python3 tools/check_i18n.py`

## Conventions
- All user-visible text lives in `site/js/i18n.js` under the same key in **all three** languages. HTML keeps the English text as no-JS fallback and references keys with `data-i18n="key"` or `data-i18n-attr="attr:key"`.
- Page metadata keys: `meta.<page>.title`, `meta.<page>.desc`; `<body data-page="<page>">` must match.
- Semantic HTML (`header`, `nav`, `main`, `section`, `article`, `footer`), one `h1` per page.
- One stylesheet `site/css/style.css`, CSS variables in `:root`, mobile-first media queries.
- Vanilla JS only, in `site/js/main.js`. Never use `innerHTML` with user input; use `textContent`.
- Every animation must be disabled under `prefers-reduced-motion: reduce`.
- Images: own files only, with `width`/`height` and translated `alt`.
- Commit messages: imperative, prefixed by area — `docs:`, `site:`, `i18n:`, `test:`, `fix:`.

## Content rules (privacy, honesty)
- Never add phone number, address, birth date, grades, ID numbers, documents, or photos/names of other people.
- Never invent achievements, certificates, numbers, links or technologies. Only facts confirmed by the owner (see `docs/02_content_privacy_ethics.md`).
- Project repository links are intentionally not published.

## Acceptance criteria (must stay true after any change)
AC-01…AC-10 in `docs/01_requirements.md`. In short: every page switchable to kk/ru/en with translated title; language persists between pages; no horizontal scroll at 360 px; form shows translated errors and opens mailto only when valid; full keyboard navigation with visible focus; meaningful alt text; no private data.
