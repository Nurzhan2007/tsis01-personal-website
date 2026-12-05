"""Serve site with the same CSP as .htaccess; check for CSP violations, no-JS nav, Escape focus, ?lang links."""
import re, sys, threading, http.server, functools, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent / "site"
csp = re.search(r'Content-Security-Policy "([^"]+)"', (root / ".htaccess").read_text()).group(1)
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", csp); super().end_headers()
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("localhost", 8767), functools.partial(H, directory=str(root)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = "http://localhost:8767"; ok = []
def check(n, c, d=""): ok.append(c); print(("PASS " if c else "FAIL ") + n + (f"  [{d}]" if d else ""))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 375, "height": 812}); pg = ctx.new_page()
    errs = []; pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
    for name in ["index", "education", "projects", "activities", "contact", "404"]:
        pg.goto(f"{B}/{name}.html?lang=kk"); pg.wait_for_timeout(200)
    check("No CSP violations / console errors on 6 pages", not errs, "; ".join(errs)[:200])
    pg.goto(f"{B}/index.html"); pg.click(".lang-switch [data-lang=ru]")
    href = pg.get_attribute("a[data-nav=contact]", "href")
    check("Internal links carry ?lang after switch", href == "contact.html?lang=ru", href)
    check("Footer privacy link keeps hash", pg.get_attribute(".footer-links a[href*=privacy]", "href") == "contact.html?lang=ru#privacy")
    pg.click(".menu-toggle"); pg.keyboard.press("Escape")
    check("Escape closes menu and focus returns to toggle",
          pg.get_attribute(".menu-toggle", "aria-expanded") == "false" and pg.evaluate("document.activeElement.classList.contains('menu-toggle')"))
    ctx.close()
    ctx2 = b.new_context(viewport={"width": 375, "height": 812}, java_script_enabled=False); pg2 = ctx2.new_page()
    pg2.goto(f"{B}/index.html")
    check("No-JS: nav links visible on mobile", pg2.is_visible("a[data-nav=education]"))
    check("No-JS: language switch hidden", not pg2.is_visible(".lang-switch"))
    check("No-JS: content visible (English fallback)", pg2.is_visible("#hero-title") and "3rd-year" in pg2.inner_text("main"))
    pg2.screenshot(path=str(root.parent / "evidence/screens/mobile_nojs_home.png"))
    b.close()
srv.shutdown(); print(f"\n{sum(ok)}/{len(ok)} passed"); sys.exit(0 if all(ok) else 1)
