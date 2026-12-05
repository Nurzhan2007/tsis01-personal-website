# Nurzhan Kazygul — personal website (TSIS #01)

Three-language (Kazakh / Russian / English) personal portfolio website, built for the
**Software Engineering — TSIS #01 "Vibe-Coded Personal Website"** assignment at KBTU.

- **Live site:** https://nurzhan-kazygul.freedev.app
- **Repository:** https://github.com/Nurzhan2007/tsis01-personal-website
- **Author:** Nurzhan Kazygul (IT3-2401AI)
- **AI coding assistant:** Claude (Anthropic), model Claude Opus 5.5, used via claude.ai

## Features
- 5 pages: Home, Education, Projects, Activities, Contact (+ 404 page)
- Language switcher ҚАЗ / РУС / ENG on every page; choice saved in `localStorage`, `?lang=kk|ru|en` URL parameter supported
- Responsive layout (360–1440 px), mobile menu
- Accessible: skip link, `lang` attribute, alt texts, form labels, visible focus, `prefers-reduced-motion`
- Contact form with validation in 3 languages, opens visitor's mail app (`mailto:`), no data stored
- No frameworks, no external requests, no cookies, no analytics

## Repository structure
```
site/                 ← everything uploaded to InfinityFree htdocs/
  index.html  education.html  projects.html  activities.html  contact.html  404.html
  css/style.css       ← all styles
  js/i18n.js          ← all texts (en, ru, kk)
  js/main.js          ← language engine, navigation, form, animations
  img/                ← photo.jpg/.webp (own), favicon.svg (own)
  .htaccess           ← HTTPS redirect, UTF-8, 404, security headers
docs/                 ← report sections (requirements, privacy, design, tests, review, launch)
docs/diagrams/        ← Mermaid sources (.mmd) and wireframes (.svg)
evidence/             ← screenshots, AI exchange log
tools/                ← local test scripts (Playwright), not deployed
AGENTS.md             ← instructions for AI coding agents
```

## Run locally
```bash
python3 -m http.server 8000 -d site
# open http://localhost:8000
```

## Test
```bash
pip install playwright           # uses system Chrome
python3 tools/shots.py index:en education:ru projects:kk contact:kk   # screenshots + overflow check
python3 tools/form_test.py       # form validation, language switching, persistence
python3 tools/check_i18n.py      # every key exists in all languages
```

## Deploy (InfinityFree)
1. Create a free account and a free subdomain (e.g. `nurzhan.freedev.app`).
2. Control panel → **File Manager** → open `htdocs/`, delete the default `index2.html`.
3. Upload the **contents** of `site/` (including `.htaccess`) into `htdocs/`.
4. Install the free SSL certificate (SSL Certificates → Add), wait until it is active.
5. Open `https://<subdomain>` and run the deployed-site checks from `docs/06_testing.md`.

## Licence
Code: MIT (see `LICENSE`). Profile photo `site/img/photo.*`: © Nurzhan Kazygul, all rights reserved — not covered by the MIT licence.
No third-party libraries, fonts, icons or templates are used.
