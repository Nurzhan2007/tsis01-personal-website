"""Build 01_Report.pdf and 03_AI_Evidence.pdf from docs/*.md with headless Chrome."""
import pathlib, re, markdown
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
D, S = R / "docs", R / "evidence/screens"
CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'Segoe UI', Roboto, Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1c1f1e; }
h1 { font-size: 18pt; color: #1f6f54; border-bottom: 2px solid #1f6f54; padding-bottom: 4px; page-break-before: always; margin-top: 0; }
h1.first, .title h1 { page-break-before: avoid; }
h2 { font-size: 13pt; margin-top: 18px; color: #1f6f54; } h3 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 8.6pt; page-break-inside: auto; }
th, td { border: 1px solid #cfd8d3; padding: 4px 6px; vertical-align: top; text-align: left; } th { background: #e6f1ec; }
tr { page-break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f2f4f3; padding: 0 3px; border-radius: 3px; }
pre { background: #f2f4f3; padding: 8px; font-size: 8.4pt; white-space: pre-wrap; border-radius: 6px; }
pre code { background: none; padding: 0; }
blockquote { border-left: 4px solid #1f6f54; margin: 8px 0; padding: 2px 10px; background: #f6faf8; }
img { max-width: 100%; display: block; margin: 8px auto; border: 1px solid #e3e6e3; }
.fig { font-size: 8.5pt; color: #555; text-align: center; margin-bottom: 12px; }
.title { text-align: center; padding-top: 70mm; } .title h1 { border: none; font-size: 24pt; }
.title p { font-size: 12pt; margin: 4px; }
.shots { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; } .shots img { max-height: 95mm; object-fit: contain; }
"""
def md(path): return markdown.markdown(path.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
def fig(src, cap): return f'<img src="{src.as_uri()}"><div class="fig">{cap}</div>'
def build(html, out):
    doc = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>"
    tmp = R / "evidence/_report.html"; tmp.write_text(doc, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(); pg.goto(tmp.as_uri()); pg.wait_for_timeout(500)
        pg.pdf(path=str(out), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>",
               footer_template="<div style='font-size:8px;width:100%;text-align:center;color:#777'>Kazygul Nurzhan · Software Engineering TSIS #01 · <span class='pageNumber'></span>/<span class='totalPages'></span></div>",
               margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        b.close()
    tmp.unlink(); print("built", out)

out_dir = R / "deliverables"; out_dir.mkdir(exist_ok=True)
title = """<div class="title"><h1>Vibe-Coded Personal Website</h1>
<p><b>Software Engineering — Teacher-Supervised Individual Study #01</b></p>
<p>Kazakh-British Technical University</p><br>
<p>Student: <b>Kazygul Nurzhan</b>, group IT3-2401AI</p>
<p>Public URL: <b>https://nurzhan-kazygul.freedev.app</b></p>
<p>Repository: REPO_URL</p>
<p>AI platform: Claude (claude.ai), model Claude Opus 5.5</p>
<p>Date: December 2026</p></div>
<h1>Contents</h1><ol><li>T1 Requirements baseline and Agile plan</li><li>T2 Content, privacy and ethics</li><li>T3 Software design and UML</li>
<li>T4 Vibe-coded implementation</li><li>T5 Three-language experience</li><li>T6 Testing, security and quality (traceability, test evidence)</li>
<li>T7 AI workflow and agentic code review</li><li>T8 Deployment, launch evidence and reflection</li></ol>"""
parts = [title]
for f in ["01_requirements", "02_content_privacy_ethics", "03_design", "04_implementation", "05_multilingual", "06_testing", "07_ai_workflow_review", "08_launch"]:
    h = md(D / f"{f}.md")
    if f == "03_design":
        h = h.replace("<h2>3. UML models", fig(D/"diagrams/sitemap.png","Figure 1. Sitemap (Mermaid source: docs/diagrams/sitemap.mmd)")
            + fig(D/"diagrams/wireframes.png","Figure 2. Low-fidelity wireframes, desktop and mobile")
            + fig(D/"diagrams/sequence_language.png","Figure 3. Sequence diagram — language switching (docs/diagrams/sequence_language.mmd)")
            + fig(D/"diagrams/components.png","Figure 4. Component / class diagram (docs/diagrams/components.mmd)") + "<h2>3. UML models", 1)
    if f == "08_launch":
        shots = [("infinityfree_htdocs_uploaded.png","Release files in htdocs"),("live_home_en_desktop.png","Live site, English"),
                 ("live_home_kk_desktop.png","Live site, Kazakh"),("live_education_kk.png","Education, Kazakh"),
                 ("live_projects_ru.png","Projects, Russian"),("live_contact_ru_errors.png","Form validation, Russian"),
                 ("live_404_ru.png","404 page"),("live_mobile_menu_open_kk.png","Mobile menu, Kazakh"),
                 ("live_mobile_home_ru_440px.png","Mobile 440 px, Russian"),("mobile_nojs_home.png","No-JS fallback (local)")]
        g = '<div class="shots">' + "".join(f'<div>{fig(S/n, c)}</div>' for n, c in shots if (S/n).exists()) + "</div>"
        h = h.replace("<h2>3. Hosting limitations", g + "<h2>3. Hosting limitations", 1)
    parts.append(h)
html = "\n".join(parts)
import sys; repo = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/Nurzhan2007/tsis01-personal-website"
html = html.replace("REPO_URL", repo)
build(html, out_dir / "01_Report.pdf")
build(md(D / "03_AI_Evidence.md").replace("<h1>", "<h1 class='first'>", 1), out_dir / "03_AI_Evidence.pdf")
