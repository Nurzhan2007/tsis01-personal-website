import sys, subprocess, time
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "-d", "site"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for vw, vh, tag in [(1280, 800, "desktop"), (375, 812, "mobile")]:
        ctx = b.new_context(viewport={"width": vw, "height": vh}, reduced_motion="reduce")
        pg = ctx.new_page()
        pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
        pg.on("pageerror", lambda e: errors.append(str(e)))
        for page in sys.argv[1:]:
            name, lang = page.split(":")
            pg.goto(f"http://localhost:8765/{name}.html?lang={lang}")
            pg.wait_for_timeout(300)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            print(tag, name, lang, "title=", pg.title(), "| scrollWidth=", sw, "| htmllang=", pg.evaluate("document.documentElement.lang"))
            pg.screenshot(path=f"evidence/screens/{tag}_{name}_{lang}.png", full_page=True)
        ctx.close()
    b.close()
srv.terminate()
print("errors:", errors)
