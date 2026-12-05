# T3. Software Design and UML

## 1. Sitemap

Source: `docs/diagrams/sitemap.mmd` (Mermaid). Five main pages, all reachable from the header of every page in one click; the language switcher is part of the shared header. `404.html` links back to Home.

```
Home (index.html)
├── Education (education.html)
├── Projects (projects.html)
├── Activities (activities.html)
└── Contact (contact.html)
404.html → Home
[KZ | RU | EN switcher on every page]
```

## 2. Wireframes

Low-fidelity wireframes for desktop (1280 px) and mobile (375 px): `docs/diagrams/wireframes.svg`.
- **Desktop:** header with name, 5 nav links and language switcher on the right; hero with photo, name, subtitle, intro and two buttons; 3 "quick fact" cards in a row; future-plans timeline; footer.
- **Mobile:** same order in one column; nav collapses into a ☰ button that opens a full-width menu; language switcher stays visible in the header; cards stack vertically.
- **Contact (mobile):** contact links, then form (Name, Email, Message, Send) with the error message under the invalid field, then the privacy statement.

## 3. UML models (editable source)

| Diagram | Type | File |
|---|---|---|
| Language switching | Sequence diagram | `docs/diagrams/sequence_language.mmd` |
| Front-end structure | Component / class diagram | `docs/diagrams/components.mmd` |
| Sitemap | Flowchart | `docs/diagrams/sitemap.mmd` |

## 4. Architecture

**Style:** static multi-page website (HTML + CSS + vanilla JavaScript), no build step, no server code, no database. Deployed as plain files to `htdocs/` on InfinityFree.

```
site/
├── index.html, education.html, projects.html,
│   activities.html, contact.html, 404.html   ← structure (semantic HTML)
├── css/style.css                             ← presentation (one stylesheet, CSS variables)
├── js/i18n.js                                ← content: all texts in KZ / RU / EN
├── js/main.js                                ← behaviour: language engine, nav, form, animations
├── img/photo.jpg|webp, img/favicon.svg       ← assets (own)
└── .htaccess                                 ← HTTPS redirect, UTF-8, 404 page, cache
```

**Page/component structure.** Every page has the same `header` (logo-name, `nav` with 5 links, language switcher, mobile menu button), a `main` with `section`s and the same `footer`. `body[data-page]` tells the script which nav link to highlight.

**Navigation.** Normal `<a href>` links between real HTML files (works without JS, back button works, each page has its own URL and title). On < 768 px the nav becomes a toggle menu (`aria-expanded`).

**Language-switching mechanism.**
1. Each translatable element carries a key: `<h1 data-i18n="home.title">`. Attributes use `data-i18n-attr="alt:home.photoAlt"`.
2. `js/i18n.js` holds one object per language: `I18N = { en: {...}, ru: {...}, kk: {...} }`.
3. On load, `main.js` chooses the language in this order: `?lang=` URL parameter → `localStorage.lang` → browser language → `en`.
4. It replaces texts with `textContent` (never `innerHTML` for user data), updates `<title>`, meta description, `alt` texts, `<html lang>` (`kk`, `ru`, `en`) and marks the active button with `aria-pressed="true"`.
5. The choice is saved to `localStorage`, so the next page opens in the same language. HTML contains English text by default, so the site still reads correctly if JavaScript is disabled.

**Storage approach.** No server storage. Only one browser-side value: `localStorage["lang"]`. Contact form data is never stored or sent to a server — it is turned into a `mailto:` link.

## 5. Design decisions and trade-offs

**DD-01. Hand-written static HTML/CSS/JS instead of a framework (React / Bolt-generated SPA).**
- *For:* InfinityFree serves static files well; no build step; tiny pages (fast, NFR-06); every line is understandable and explainable at the defence; no npm dependencies to audit.
- *Against:* shared header/footer is repeated in 6 HTML files (some duplication); no components/templating.
- *Mitigation:* header/footer markup is identical and short; texts are centralized in `i18n.js`, so content changes touch one file.

**DD-02. Client-side translation dictionary instead of separate folders `/kz/`, `/ru/`, `/en/`.**
- *For:* one copy of HTML structure → the three versions cannot drift apart (consistent structure, T5); adding a language = adding one object; switching is instant without losing the page.
- *Against:* search engines index mainly the default English text; without JS only English is shown.
- *Accepted because* SEO is not a requirement for this personal academic site, and no-JS users still get a complete English version.

**DD-03. `mailto:` contact form instead of a PHP mail script or third-party form service.**
- *For:* InfinityFree free hosting restricts outgoing mail; no secrets (SMTP passwords) to protect; no personal data stored on the server (privacy, NFR-04); no third-party tracking.
- *Against:* works only if the visitor has a mail app/webmail handler configured.
- *Mitigation:* the email address is also shown as a plain link to copy.

**DD-04. No CSS framework; own stylesheet with CSS variables, Flexbox/Grid.**
- *For:* smaller download than Bootstrap/Tailwind CDN, no external requests, full control of the minimal look.
- *Against:* more CSS written by hand.

## 6. Reuse and licences

| Component | Origin | Licence |
|---|---|---|
| All HTML, CSS, JS | Written for this project (AI-assisted, reviewed by student) | MIT (see `LICENSE`) |
| Icons (GitHub, LinkedIn, Telegram, mail, menu) | Simple inline SVG paths drawn for this project | MIT (own) |
| Fonts | System font stack (`system-ui`, Segoe UI, Roboto, Arial) — not shipped | n/a |
| Profile photo | Student's own photo | All rights reserved, Nurzhan Kazygul |

No third-party libraries, CDNs or templates are used.

## 7. Visual style

Minimal, Karpathy-style: white/very light background, dark text, one accent colour (deep green `#1f6f54`, taken from the profile photo), max content width 880 px, system fonts, generous spacing. Subtle animations: fade-up of sections on scroll, hover lift on cards, smooth menu opening — all disabled when `prefers-reduced-motion: reduce`.
