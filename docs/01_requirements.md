# T1. Requirements Baseline and Agile Plan

**Project:** Personal portfolio website of Nurzhan Kazygul
**Course:** Software Engineering — TSIS #01 (Vibe-Coded Personal Website)
**Version:** 1.0 (baseline, 2026-12-05)

## 1. Vision

A small, fast, three-language (Kazakh / Russian / English) personal website that presents Nurzhan Kazygul as an AI / Software Engineering student at KBTU: education, studied subjects, projects, interests and future plans, with a safe way to make contact.

## 2. Target audience and user goals

| Audience | Goal on the site |
|---|---|
| Teachers and TAs of KBTU | Check content, engineering quality and that all three languages work |
| Recruiters / internship mentors | Quickly understand skills, projects and how to contact |
| Classmates and project teammates | Find GitHub / LinkedIn, see past projects |
| Kazakh- or Russian-speaking visitors (incl. family) | Read the whole site in their own language |

## 3. Scope

**In scope**
- 5 public pages: Home, Education, Projects, Activities, Contact.
- Language switcher (KZ / RU / EN) on every page; choice remembered between pages.
- Responsive layout (mobile 360 px → desktop 1440 px), light minimal design with subtle animations.
- Contact form that validates input in the browser and opens the visitor's own mail client (no server-side storage).
- Deployment on InfinityFree free subdomain with HTTPS.

**Out of scope / exclusions**
- Authentication and private areas (optional in the brief; excluded to avoid a cosmetic login and an extra attack surface).
- Database, CMS, blog, comments, analytics, cookies for tracking.
- Paid hosting, paid domain, paid AI subscriptions.
- Publishing grades, documents, phone number, home address or ID numbers.

## 4. Constraints

- Hosting: InfinityFree free plan (static files + PHP, no Node.js, `mail()` not reliable) → static HTML/CSS/JS.
- Deadline: 2026-12-06 23:59 (≈ 1.5 days of work).
- Single developer; AI coding assistant used for generation, all output reviewed by the student.
- No paid fonts/images; every external asset must have a known licence.

## 5. Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | Deadline is very close | High | High | Small scope, static site, 2 short iterations |
| R-02 | Oversharing personal data | Medium | High | Privacy classification (T2), review before deploy |
| R-03 | Wrong / unnatural Kazakh or Russian translation | Medium | Medium | Student reviews every string; one native-speaker tester |
| R-04 | InfinityFree outage or SSL delay | Medium | Medium | Keep local backup + GitHub repo; screenshots as soon as site is live |
| R-05 | AI generates fabricated claims or unused code | Medium | Medium | Manual inspection, agentic review (T7) |

## 6. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The site shall have a Home page with photo placeholder, name, short introduction and future plans. | Must |
| FR-02 | The site shall have an Education page showing KBTU, major, group/year and previous school. | Must |
| FR-03 | The Education page shall list completed subjects with a one-sentence accurate description each. | Must |
| FR-04 | The site shall have a Projects page with each project's name, description, tech stack and type (personal / team). Repository links are added only when the student confirms the repository is safe to publish (none in v1.0). | Must |
| FR-05 | The site shall have an Activities page with hobbies, interests, achievements and extracurricular activities. | Must |
| FR-06 | The site shall have a Contact page with email, GitHub, LinkedIn, Telegram and a short privacy statement. | Must |
| FR-07 | Every page shall show a language switcher (KZ / RU / EN) that changes all visible text, page title and meta description without reloading to another page. | Must |
| FR-08 | The selected language shall be remembered (localStorage) and applied on every page; a `?lang=` URL parameter shall override it. | Must |
| FR-09 | The contact form shall validate name, email and message and show validation messages in the current language. | Must |
| FR-10 | On valid submission the contact form shall open a pre-filled e-mail in the visitor's mail client; no data is stored on the server. | Should |
| FR-11 | The navigation shall highlight the current page and collapse into a menu button on screens < 768 px. | Must |
| FR-12 | A custom 404 page shall link back to Home in all three languages. | Could |

## 7. Non-functional requirements

| ID | Category | Requirement | How verified |
|---|---|---|---|
| NFR-01 | Responsiveness | Layout works without horizontal scroll from 360 px to 1440 px width. | DevTools device mode, real phone |
| NFR-02 | Usability | Any page is reachable from any other page in ≤ 1 click; language switch in ≤ 1 click. | Manual test, tester feedback |
| NFR-03 | Accessibility | WCAG 2.1 AA basics: correct `lang`, alt text, labels on form fields, contrast ≥ 4.5:1, keyboard navigation, visible focus, `prefers-reduced-motion` respected. Lighthouse Accessibility ≥ 90. | Lighthouse, keyboard test |
| NFR-04 | Privacy | No phone, address, grades, ID or documents published; no tracking cookies or analytics. | Content review checklist (T2) |
| NFR-05 | Security | Site served only over HTTPS; no secrets in repo; no third-party scripts; form input never inserted as HTML. | Browser padlock, repo scan, code review |
| NFR-06 | Performance | Each page < 500 KB total, Lighthouse Performance ≥ 85 on mobile. | Lighthouse |
| NFR-07 | Maintainability | All texts in one translation file (`js/i18n.js`), one shared CSS and JS; adding a language = adding one object. | Code review |
| NFR-08 | Encoding / i18n | UTF-8 everywhere; Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) display correctly on the deployed site. | Deployed-site check |

## 8. User stories and acceptance criteria

**US-01** — As a *teacher*, I want to switch the site language on any page, so that I can check all three versions.
- **AC-01:** *Given* I am on any page in English, *when* I click "ҚАЗ", *then* all navigation, headings, body text and the browser tab title appear in Kazakh.
- **AC-02:** *Given* I chose Russian on Home, *when* I open the Projects page, *then* it is shown in Russian without choosing again.

**US-02** — As a *recruiter*, I want to see the student's education quickly, so that I know their study background.
- **AC-03:** *Given* I open the Education page, *when* it loads, *then* I see KBTU, the major, the year of study and the previous school.

**US-03** — As a *recruiter*, I want to see projects with stack and links, so that I can evaluate practical skills.
- **AC-04:** *Given* I open Projects, *when* I read a project card, *then* it shows name, description and technologies, and a GitHub link opens in a new tab only for public repositories.

**US-04** — As a *visitor on a phone*, I want the site to fit my screen, so that I can read it without zooming.
- **AC-05:** *Given* a 360 px wide screen, *when* I open any page, *then* there is no horizontal scrolling and the menu is available via a menu button.

**US-05** — As a *visitor*, I want to contact the student without exposing their phone number, so that I can reach them safely.
- **AC-06:** *Given* I leave the email field empty or invalid, *when* I press Send, *then* I see an error message in the current language and nothing is sent.
- **AC-07:** *Given* all fields are valid, *when* I press Send, *then* my mail client opens with the subject and message pre-filled.

**US-06** — As a *keyboard or screen-reader user*, I want accessible navigation, so that I can use the site without a mouse.
- **AC-08:** *Given* I use only the Tab key, *when* I move through a page, *then* every link, button and field receives a visible focus outline in a logical order.
- **AC-09:** *Given* a screen reader, *when* it reads an image, *then* it announces meaningful alternative text in the current language.

**US-07** — As the *site owner*, I want my private data to stay private, so that publishing the site is safe.
- **AC-10:** *Given* the deployed site, *when* I search all pages for phone numbers, home address and grades, *then* none are found.

## 9. Prioritized backlog

| # | Item | Linked IDs | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Page skeleton, shared header/footer, navigation | FR-01, FR-11 | Must | 1 |
| B-02 | i18n engine + KZ/RU/EN dictionary | FR-07, FR-08, NFR-07 | Must | 1 |
| B-03 | Home, Education, Projects, Activities content | FR-01–FR-05 | Must | 1 |
| B-04 | Contact page + validated mailto form | FR-06, FR-09, FR-10 | Must | 1 |
| B-05 | Responsive layout, mobile menu | NFR-01 | Must | 1 |
| B-06 | Accessibility pass (focus, alt, contrast, reduced motion) | NFR-03 | Must | 2 |
| B-07 | Animations (fade-in on scroll) | — | Should | 2 |
| B-08 | 404 page | FR-12 | Could | 2 |
| B-09 | Tests, agentic review fixes | NFR-02–NFR-06 | Must | 2 |
| B-10 | Deployment to InfinityFree + HTTPS | NFR-05, NFR-08 | Must | 2 |

## 10. Iterations and checkpoint log

| Iteration | Dates | Goal | Checkpoint |
|---|---|---|---|
| Iteration 1 | 2026-12-05 | Requirements, design, first AI-generated version (B-01…B-05) | CP-01 Requirements, CP-02 Design, CP-03 Prototype |
| Iteration 2 | 2026-12-06 | Quality, review fixes, deployment (B-06…B-10) | CP-04 Quality, CP-05 Launch |

**Change log after checkpoints** (filled during the work):

| Checkpoint | What changed |
|---|---|
| CP-01 | Authentication removed from scope (optional; a cosmetic login gives no credit). Major confirmed as "Information Technology", 3rd year. Achievements limited to completed team projects (no certificates to show). Project repository links removed — student decided not to publish them in v1.0. |
| CP-02 | *(to fill)* |
| CP-03 | *(to fill)* |
| CP-04 | *(to fill)* |
| CP-05 | *(to fill)* |
