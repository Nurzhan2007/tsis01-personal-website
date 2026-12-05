"""Check that every translation key exists in all languages and every key used in HTML is defined."""
import json, re, subprocess, pathlib, sys
site = pathlib.Path(__file__).resolve().parent.parent / "site"
js = (site / "js/i18n.js").read_text(encoding="utf-8")
data = json.loads(subprocess.check_output(["node", "-e",
    js.replace("const I18N", "global.I18N") + ";console.log(JSON.stringify(I18N))"]))
keys = set().union(*[set(d) for d in data.values()])
ok = True
for lang, d in data.items():
    miss = keys - set(d)
    empty = [k for k, v in d.items() if not v.strip()]
    print(f"{lang}: {len(d)} keys, missing={sorted(miss)}, empty={empty}")
    ok &= not miss and not empty
used = set()
for f in site.glob("*.html"):
    h = f.read_text(encoding="utf-8")
    used |= set(re.findall(r'data-i18n="([^"]+)"', h))
    for a in re.findall(r'data-i18n-attr="([^"]+)"', h):
        used |= {p.split(":")[1] for p in a.split(";")}
    page = re.search(r'data-page="([^"]+)"', h).group(1)
    used |= {f"meta.{page}.title", f"meta.{page}.desc"}
undefined = used - keys
print("used in HTML but undefined:", sorted(undefined))
ok &= not undefined
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
