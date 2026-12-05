"""Render docs/diagrams/*.mmd and wireframes.svg to PNG with headless Chrome (needs `npm i mermaid` in /tmp)."""
import pathlib, json
from playwright.sync_api import sync_playwright
d = pathlib.Path(__file__).resolve().parent.parent / "docs/diagrams"
mjs = pathlib.Path("/tmp/node_modules/mermaid/dist/mermaid.min.js").read_text()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
    for f in sorted(d.glob("*.mmd")):
        pg.set_content(f"<html><body style='margin:0;background:#fff'><div id=o></div><script>{mjs}</script></body></html>")
        svg = pg.evaluate("""async (src) => { mermaid.initialize({startOnLoad:false, theme:'neutral'});
            const r = await mermaid.render('g', src); document.getElementById('o').innerHTML = r.svg; return true; }""", f.read_text())
        pg.locator("#o svg").screenshot(path=str(f.with_suffix(".png")))
        print("rendered", f.name)
    pg.set_content(f"<html><body style='margin:0'>{(d/'wireframes.svg').read_text()}</body></html>")
    pg.locator("svg").screenshot(path=str(d / "wireframes.png")); print("rendered wireframes.svg")
    b.close()
