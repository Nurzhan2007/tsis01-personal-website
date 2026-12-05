# T6. Testing, Security and Quality

## 1. Requirements traceability

| AC | Requirement(s) | Test(s) | Result |
|---|---|---|---|
| AC-01 Switch to Kazakh changes all text and title | FR-07, NFR-08 | TC-02, TC-03 | Pass |
| AC-02 Language kept on next page | FR-08 | TC-04 | Pass |
| AC-03 Education shows KBTU, major, year, school | FR-02, FR-03 | TC-05 | Pass |
| AC-04 Project cards: name, description, stack; no unverified links | FR-04 | TC-06 | Pass |
| AC-05 No horizontal scroll at 360–440 px, menu button | FR-11, NFR-01 | TC-07, TC-08 | Pass |
| AC-06 Invalid form → translated error, nothing sent | FR-09 | TC-09 | Pass |
| AC-07 Valid form → mail client with pre-filled message | FR-10 | TC-10 | Pass |
| AC-08 Keyboard navigation with visible focus | NFR-03 | TC-11 | Pass (after fix D-07) |
| AC-09 Meaningful translated alt text | NFR-03 | TC-12 | Pass |
| AC-10 No phone, address, grades on deployed site | NFR-04 | TC-13 | Pass |
| — | FR-12 (404) | TC-14 | Pass |
| — | NFR-05 (HTTPS, CSP, no secrets) | TC-15, TC-16, TC-17 | Pass |
| — | NFR-06 (performance), NFR-03 (Lighthouse a11y) | TC-18 | Pass |
| — | FR-01, FR-05, FR-06 (content pages) | TC-01, TC-19 | Pass |
| — | NFR-02 (usability) | TC-20 manual user test | *(to fill)* |

## 2. Executed tests

Env: **L** = local (Python http.server + Chrome 13x via Playwright), **D** = deployed `https://nurzhan-kazygul.freedev.app` (Chrome on macOS, DevTools device mode). Auto = automated script.

| ID | Type | Test | Env | Steps / tool | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|---|---|---|
| TC-01 | Navigation | All 5 nav links work from every page | L, D | Click each link on each page | Correct page opens, current item highlighted | As expected | Pass | `live_projects_ru.png`, `live_education_kk.png` |
| TC-02 | 3-language | Switch EN → KZ on Home | D | Click ҚАЗ | All texts, title, `lang=kk` | As expected | Pass | `live_home_kk_desktop.png` |
| TC-03 | 3-language | Every key exists in EN/RU/KZ | L | `tools/check_i18n.py` (auto) | 0 missing / empty | 110/110/110, PASS | Pass | console log |
| TC-04 | 3-language | Language persists to next page | L, D | ҚАЗ on Home → open Білім | Page in Kazakh | As expected (auto + manual) | Pass | `live_education_kk.png`, `form_test.py` |
| TC-05 | Content | Education page content | D | Open Білім | KBTU, IT, 3rd year, group, school | As expected | Pass | `live_education_kk.png` |
| TC-06 | Content | Projects page | D | Open Проекты | 4 cards, stack tags, no links | As expected | Pass | `live_projects_ru.png` |
| TC-07 | Responsive | No horizontal scroll | L | `tools/shots.py` at 375 px and 1280 px, `scrollWidth` | = viewport width | 375 / 1280 on all 6 pages | Pass | `evidence/screens/mobile_*.png` |
| TC-08 | Responsive | Mobile layout & menu | D | DevTools iPhone 16 (393 px), iPhone 16 Pro Max (440 px), open ☰ | One column, menu opens | As expected | Pass | `live_mobile_menu_open_kk.png`, `live_mobile_home_ru_440px.png` |
| TC-09 | Forms | Empty / invalid input | L, D | Send empty form; "A", "bad@", "short" | 3 errors in current language, focus on first field | As expected; errors re-translate on language switch | Pass | `live_contact_ru_errors.png`, `form_test.py` |
| TC-10 | Forms | Valid input | L | `form_test.py` (auto) | mailto to owner, body URL-encoded (no header injection with `\nBcc:`) | `mailto:kazygulovnurzhan@gmail.com?subject=…&body=Hello!%0ABcc%3A…` | Pass | console log |
| TC-11 | Accessibility | Keyboard only | L | Tab through Home at 1280 / 375 px, Escape in menu | Skip link first, logical order, visible ring, Escape returns focus | Pass after fix D-07, D-06 | Pass | `keyboard_skiplink_focus.png` |
| TC-12 | Accessibility | Alt text | L | Read `img[alt]` in 3 languages | Meaningful, translated | "Portrait photo of Nurzhan" / RU / KZ | Pass | — |
| TC-13 | Privacy | Search for private data | L | `grep` for phone patterns, address, GPA, IIN on all pages + i18n | No real matches | Only false positives ("addressing" in Computer Networks) | Pass | console log |
| TC-14 | Error handling | 404 page | D | Open `/abc` | Custom 404 in chosen language, link Home | As expected | Pass | `live_404_ru.png` |
| TC-15 | Security | HTTPS on deployed site | D | Open `https://…`; Chrome shows no "Not secure" | Valid certificate | System-wide InfinityFree certificate; `.htaccess` redirects http → https | Pass | `live_home_en_desktop.png` |
| TC-16 | Security | CSP — no violations | L | `tools/csp_nojs_test.py` serves site with the `.htaccess` CSP | 0 console errors | 0 on 6 pages | Pass | console log |
| TC-17 | Security | No secrets in repo | L | `git grep -iE "password|secret|token|api_key|if0_"` | No matches | No matches | Pass | console log |
| TC-18 | Quality | Lighthouse (mobile) | L | Lighthouse 12, Home & Contact | Perf ≥ 85, A11y ≥ 90 | 100 / 100 / 100 / 100 (Perf / A11y / Best practices / SEO) | Pass | `evidence/lighthouse/*.report.html` |
| TC-19 | Dependability | JavaScript disabled | L | `csp_nojs_test.py` with JS off | English content + usable nav | Pass after fix D-05 | Pass | `mobile_nojs_home.png` |
| TC-20 | Usability | Manual test by another person | D | Tester opens site on own phone, tasks: find school, switch to Kazakh, find email | Tasks done without help | *(to fill: name/initials, device, comments)* | *(to fill)* | *(to fill)* |
| TC-21 | Browser compatibility | Chrome (desktop, macOS) | D | Manual | Works | Works | Pass | live screenshots |
| TC-22 | Browser compatibility | Safari or Firefox | D | Manual by student | Works | *(to fill)* | *(to fill)* | *(to fill)* |

**Executed and passed: 19** (TC-01…TC-19, TC-21). TC-20 and TC-22 are filled in by the student.

## 3. Defects found and corrected

| ID | Found by | Defect | Fix | Commit |
|---|---|---|---|---|
| D-01 | TC-07 screenshot | Mobile header: menu button wrapped to second line at 375 px | Smaller gaps/padding | in `v0.1` |
| D-02 | Visual review | Main content had no top padding (CSS specificity) | `main.container` | in `v0.1` |
| D-03 | Visual review | Page visible through translucent open menu | Solid header background | in `v0.1` |
| D-04 | Owner review | Photo crop showed only the face; owner wanted original framing | Full photo, rounded-square frame | `7c14910` |
| D-05 | Agentic review A2 / TC-19 | Without JS the mobile navigation was hidden and unusable | `noscript.css` fallback | `442e4dc` |
| D-06 | Agentic review A3 | Escape closed menu but focus stayed on hidden link | Focus returns to toggle | `726a34e` |
| D-07 | TC-11 | Desktop Tab order (language before nav) did not match visual order | Header DOM reordered | `07cfbc2` |

## 4. Security and dependability review

| Area | Status |
|---|---|
| HTTPS | Free subdomains on InfinityFree are protected by a system-wide certificate (custom certificates are not allowed for them); `.htaccess` forces https. |
| Input validation | Client-side: name 2–60, email regex + max 254, message 10–1000. Output only via `textContent`; mailto parts encoded with `encodeURIComponent` (prevents header injection). No server receives input. |
| Headers | `Content-Security-Policy` (only own scripts/styles/images, no inline code, no framing, no form posts), `X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, `Options -Indexes`. |
| Secret handling | No secrets exist in the site. Hosting password stored only in the student's password manager; not in repo, report or `04_Demo.txt`. The screenshot where the generated hosting password was visible was not used, and the password was regenerated. |
| Authentication | Not implemented (out of scope, see T1). |
| Graceful failure | No-JS → English content + plain nav; localStorage blocked → `?lang=` links; unknown URL → 404 page; missing translation key → English fallback. |
| External links | `target="_blank"` with `rel="noopener noreferrer"`. |
| Backup | Source in GitHub + local copy + release zip `htdocs_upload.zip`; site can be redeployed in ~10 min. |
