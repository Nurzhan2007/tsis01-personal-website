# T8. Deployment, Launch Evidence and Reflection

## 1. Deployment

| Item | Value |
|---|---|
| Hosting | InfinityFree free plan (no host or domain bought) |
| Public URL | **https://nurzhan-kazygul.freedev.app** |
| Upload method | InfinityFree File Manager → `htdocs/` → *Upload & Extract* of `htdocs_upload.zip` |
| Launch date | 2026-12-05 |
| Release | Git tag `v1.0`, final commit *(see `04_Demo.txt`)* |
| Repository | https://github.com/Nurzhan2007/tsis01-personal-website *(student to confirm)* |

Steps: create account → free subdomain `nurzhan-kazygul.freedev.app` → File Manager → delete placeholder files → Upload & Extract → test public URL in every language and on mobile.

## 2. Launch evidence (screenshots in `evidence/screens/`)

| File | Shows |
|---|---|
| `infinityfree_account_created.png` | Hosting account created for the subdomain |
| `infinityfree_htdocs_uploaded.png` | Release files in `htdocs` |
| `live_home_en_desktop.png` | Live Home page, English, HTTPS |
| `live_home_kk_desktop.png` | Live Home page, Kazakh |
| `live_education_kk.png` | Education in Kazakh (language persisted) |
| `live_projects_ru.png` | Projects in Russian |
| `live_contact_ru_errors.png` | Form validation messages in Russian |
| `live_404_ru.png` | Custom 404 page |
| `live_mobile_home_ru_440px.png`, `live_mobile_menu_open_kk.png` | Mobile layout and open menu |

## 3. Hosting limitations

- **SSL:** free subdomains cannot receive a custom certificate; InfinityFree protects them with a system-wide certificate automatically.
- **Anti-bot redirect:** the first visit gets `?i=1` appended (InfinityFree browser check); automated tools (curl, crawlers) receive a JavaScript challenge instead of the page, so deployed-site checks were done manually in a browser.
- **Inactivity policy:** an account with no visits for about a month is deactivated and later deleted; the repository is the backup and the site can be redeployed in minutes.
- **No reliable outgoing mail** on the free plan → contact form uses `mailto:` (DD-03).
- `.htaccess` headers depend on Apache modules allowed by the host.

## 4. Reflection (400–600 words)

> ⚠️ Draft prepared from the project facts — **the student must rewrite it in his own words** before submission.

When I started, my first prompt was very short: "let's make a website, I will send the criteria". The most important change from that prompt to the launch was that the assistant did not start with code. It first read the whole assignment, warned me that the deadline was the next day and asked me twelve questions about my real data. Writing the requirements, user stories and privacy table before the code felt slow, but later it saved time: every page, every translation key and every test could be traced back to an acceptance criterion.

The first generated version worked, but it was not finished. I found several problems by looking at screenshots: the menu button broke the mobile header, the main block had no top padding, and the menu was transparent. The photo also changed twice, because the first crop showed only my face, and I wanted the original framing. This showed me that "it runs" is not the same as "it is correct", and that the owner's feedback is part of testing.

What I verified myself: that all personal information is true and safe to publish (no phone, address or grades), that the three languages are complete — an automated script checks all 110 keys in English, Russian and Kazakh — and that Kazakh letters display correctly on the deployed site. I tested the live site in every language, on desktop and in mobile mode, checked the contact form with wrong input and opened a non-existing page to see the 404 page. Lighthouse gave 100 in performance, accessibility, best practices and SEO.

The agentic review was useful but not always right. I accepted four findings: a Content-Security-Policy, a fallback for visitors without JavaScript, returning keyboard focus after closing the menu, and fixing the focus order. One suggestion — generating separate folders for every language — solved a real problem in a bad way, so I corrected it to a simpler solution with a `?lang=` parameter. I rejected adding reCAPTCHA because the form does not send anything to a server and it would add tracking to a site that promises no tracking.

Deployment also taught me something: the hosting rejected my SSL request, and I learned that free subdomains already have a system-wide certificate. The hosting also deletes inactive sites, so the GitHub repository is my real backup.

Remaining limitations: the contact form needs a mail app on the visitor's device; search engines mostly see the English text; the project repositories are not linked yet; and the site depends on free hosting with an inactivity policy.

Next improvement: publish cleaned versions of my project repositories and add them to the Projects page with screenshots, and later add a short blog section about my AI and machine-learning learning path.
