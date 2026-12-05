"""Automated checks for the contact form, language switching and persistence (Playwright + system Chrome)."""
import sys, subprocess, time
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else None
srv = None
if not BASE:
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "-d", "site"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    BASE = "http://localhost:8765"

results = []
def check(name, cond, detail=""):
    results.append(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 375, "height": 812}, reduced_motion="reduce")
    pg = ctx.new_page()

    # Invalid input -> translated errors, focus on first invalid field
    pg.goto(f"{BASE}/contact.html?lang=ru")
    pg.fill("#name", "A"); pg.fill("#email", "bad@"); pg.fill("#message", "short")
    pg.click("button[type=submit]")
    errs = [pg.inner_text(f"#{i}-error") for i in ("name", "email", "message")]
    check("AC-06 RU errors shown for 3 invalid fields", all(errs), " | ".join(errs))
    check("Focus moves to first invalid field", pg.evaluate("document.activeElement.id") == "name")

    # Language switch re-translates errors
    pg.click(".lang-switch [data-lang=kk]")
    errs_kk = [pg.inner_text(f"#{i}-error") for i in ("name", "email", "message")]
    check("Errors re-translated after switch to KK", errs_kk[0].startswith("Атыңызды"), errs_kk[0])
    check("AC-01 html lang = kk and title translated", pg.evaluate("document.documentElement.lang") == "kk" and "Байланыс" in pg.title(), pg.title())

    # Persistence across pages (AC-02)
    pg.click(".menu-toggle")
    check("Mobile menu opens (aria-expanded)", pg.get_attribute(".menu-toggle", "aria-expanded") == "true")
    pg.click("a[data-nav=projects]")
    check("AC-02 language kept on next page", pg.inner_text("h1") == "Жобалар", pg.inner_text("h1"))

    # Valid input -> mailto with encoded body (AC-07)
    pg.goto(f"{BASE}/contact.html?lang=en")
    pg.evaluate("document.addEventListener('contact:mailto', e => { window.__mailto = e.detail; })")
    pg.fill("#name", "Test User"); pg.fill("#email", "test@example.com")
    pg.fill("#message", "Hello!\nBcc: evil@example.com <b>x</b>")
    pg.click("button[type=submit]")
    status = pg.inner_text("#form-status")
    check("AC-07 success status shown for valid input", status.startswith("Your mail app"), status)
    href = pg.evaluate("window.__mailto") or ""
    check("mailto link to owner with encoded body", href.startswith("mailto:kazygulovnurzhan@gmail.com?subject=") and "%0ABcc%3A" in href and "\n" not in href, href[:90])
    check("No error messages for valid input", not any(pg.inner_text(f"#{i}-error") for i in ("name", "email", "message")))
    ctx.close(); b.close()

if srv: srv.terminate()
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
