# T5. Three-Language Experience

## 1. Coverage

| Item | EN | RU | KZ |
|---|---|---|---|
| Navigation labels, skip link, menu `aria-label` | ✅ | ✅ | ✅ |
| All headings and body text of 6 pages | ✅ | ✅ | ✅ |
| Buttons ("View projects", "Send", "Back to home") | ✅ | ✅ | ✅ |
| Form labels, 3 validation messages, success message, mail subject | ✅ | ✅ | ✅ |
| `<title>` and `<meta name="description">` of every page | ✅ | ✅ | ✅ |
| Image `alt` text | ✅ | ✅ | ✅ |
| Privacy statement, footer | ✅ | ✅ | ✅ |
| 404 page | ✅ | ✅ | ✅ |

**110 keys in each language**; automated check `tools/check_i18n.py` confirms no key is missing or empty and every key used in HTML exists (RESULT: PASS).

Intentionally not translated: proper names (Nurzhan Kazygul — Latin spelling as used on GitHub/LinkedIn; project names MotoHelp, Smart Campus…), technology names (FastAPI, SQLite), official KBTU course titles (the curriculum uses English titles; a note explains this on every language version), group code IT3-2401AI.

## 2. Switching without getting lost

- The ҚАЗ / РУС / ENG switcher is in the header of **every** page, including 404, always visible (also on mobile, next to the menu button).
- Switching keeps the visitor on the same page and scroll position (no reload).
- The choice is stored in `localStorage` **and** added as `?lang=` to the URL and to all internal links, so it survives page changes even if storage is blocked, and a link can be shared in a specific language (e.g. `…/projects.html?lang=kk`).
- Identical structure in all languages: the same HTML is used, only texts change, so sections, order and terminology are consistent.

## 3. Language declaration and encoding

- `<meta charset="UTF-8">` in every page and `AddDefaultCharset UTF-8` in `.htaccess`.
- `<html lang>` is set to `en`, `ru` or `kk` (ISO 639-1 code for Kazakh) on every switch, so screen readers use the right pronunciation; the language buttons themselves carry `lang="kk"`, `lang="ru"`, `lang="en"`.
- **Deployed-site check:** Kazakh-specific letters Ә ә, Ғ ғ, Қ қ, Ң ң, Ө ө, Ұ ұ, Ү ү, І і display correctly on `https://nurzhan-kazygul.freedev.app` (evidence: `live_home_kk_desktop.png`, `live_education_kk.png`, `live_mobile_menu_open_kk.png`).

## 4. Translation review

| Step | Who | Result |
|---|---|---|
| Draft EN / RU / KZ texts | AI assistant (Claude) from the student's Russian brief | 110 keys × 3 |
| Review of Russian (native language) | Student | *(to confirm)* |
| Review of Kazakh | Student | *(to confirm)* |
| Terminology consistency | AI + student | Same terms everywhere: "Білім / Образование / Education", "Жобалар / Проекты / Projects", ЖИ = жасанды интеллект, ИИ = искусственный интеллект |

Corrections made after review: *(list any changed strings here, e.g. "home.intro KZ: … → …")*.
