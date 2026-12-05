# T2. Content, Privacy and Ethics

## 1. Content inventory (all three languages)

Every text item exists in EN, RU and KZ in `js/i18n.js`. Status: ✅ ready, 🔍 needs student review of translation, ⏳ waiting for input.

| # | Content item | Page | EN | RU | KZ | Source / owner |
|---|---|---|---|---|---|---|
| C-01 | Name, title ("AI / Software Engineering student") | Home | ✅ | ✅ | 🔍 | Student |
| C-02 | Short introduction | Home | ✅ | ✅ | 🔍 | Student (AI-drafted, student-reviewed) |
| C-03 | Future plans | Home | ✅ | ✅ | 🔍 | Student |
| C-04 | Profile photo | Home | ⏳ | ⏳ | ⏳ | Student's own photo, owner: Nurzhan Kazygul |
| C-05 | University, major, group/year | Education | ✅ | ✅ | 🔍 | Student |
| C-06 | Previous school | Education | ✅ | ✅ | 🔍 | Student |
| C-07 | 8 completed subjects + descriptions | Education | ✅ | ✅ | 🔍 | Student (course names), descriptions written by student with AI help |
| C-08 | 4 projects (MotoHelp, Online Class Schedule, Smart Campus, Student Marks Analyzer) | Projects | ✅ | ✅ | 🔍 | Student / team projects |
| C-09 | Hobbies and interests | Activities | ✅ | ✅ | 🔍 | Student |
| C-10 | Achievements (completed team projects) | Activities | ✅ | ✅ | 🔍 | Student — only verifiable items |
| C-11 | Extracurricular activities | Activities | ✅ | ✅ | 🔍 | Student |
| C-12 | Contact links + privacy statement | Contact | ✅ | ✅ | 🔍 | Student |
| C-13 | Navigation labels, buttons, form validation messages, page titles, meta descriptions | All | ✅ | ✅ | 🔍 | Student |
| C-14 | Icons | All | ✅ | — | — | Inline SVG drawn for this project (no third-party icon set) |
| C-15 | Font | All | — | — | — | System font stack (no external font, no licence needed) |
| C-16 | External links (GitHub profile, LinkedIn, Telegram); no project repository links | Contact | — | — | — | Student's own accounts |

No photographs or names of other people are published. Team projects are described as team work, without classmates' names (no permission collected).

## 2. Classification of personal details

| Detail | Class | Decision / reason |
|---|---|---|
| Full name (Nurzhan Kazygul) | Public | Needed for a personal site |
| University (KBTU), major, year | Public | Required content |
| Group code (IT3-2401AI) | Public | Low risk, used only on Education page |
| Previous school (school-lyceum No. 266, Kazaly district) | Public | Required content; town-level only |
| Interests, hobbies, projects | Public | Required content |
| Email (kazygulovnurzhan@gmail.com) | Public | Contact method; shown as link, not stored anywhere else |
| GitHub, LinkedIn, Telegram username | Public | Professional links |
| Profile photo | Public | Own photo, student consents |
| Phone number | Omitted | Not needed; brief forbids |
| Home address, exact city district | Omitted | Brief forbids |
| Date of birth, IIN / ID numbers | Omitted | Identity-theft risk |
| Grades, GPA, transcripts, diplomas, certificates scans | Omitted | Brief forbids |
| Photos of classmates, family, friends | Omitted | No written permission |
| Teammates' names in team projects | Omitted | No permission collected |

There is no "private" (authenticated) area, so nothing is classified as private-but-published.

## 3. Privacy and ethical risk assessment

| Risk | Description | Mitigation |
|---|---|---|
| Oversharing | Personal sites often leak phone, address, birth date, or school documents; these enable spam, doxxing and identity theft. | Classification table above; pre-launch checklist (test T-12) searches pages for digits patterns of phone numbers and for "address", "GPA". |
| Copyright | Downloaded photos, icons, fonts or templates may be copyrighted. | Only own photo, self-drawn inline SVG icons, system fonts; no copied templates. Licence listed in README. |
| False claims | AI assistants tend to invent achievements, certificates, percentages or "years of experience". | Every claim traced to the student (column "Source / owner"); achievements section contains only items the student can prove; AI text reviewed line by line; team projects marked as team work. |
| Bias in generated text | Generated text can be exaggerated, gendered, culturally narrow, or weaker in Kazakh than in English. | Plain neutral wording; Kazakh and Russian versions reviewed by the student (native speaker) — not just machine translation. |
| Account security | Hosting, GitHub and email accounts could be taken over, leading to site defacement. | Unique passwords, 2FA on GitHub and Google; no passwords in repo or in `04_Demo.txt`; hosting credentials never committed. |
| Contact spam | A published email attracts spam bots. | Form uses `mailto:` (nothing stored on server); email shown as a normal link — accepted trade-off, Gmail spam filter. |

## 4. Contact method

The Contact page offers: email link, GitHub, LinkedIn, Telegram (username only) and a client-side form that opens the visitor's own mail program. No phone number, no server database, no third-party form service. The privacy statement says: *"This site does not use cookies or analytics and does not store any data you enter. The form only prepares an e-mail in your own mail app. Your language choice is saved only in your browser."*
