#!/usr/bin/env python3
import pathlib, re, subprocess, json, sys
BASE = pathlib.Path(__file__).parent / "arbre-corrige"
files = sorted(BASE.rglob("*.html"))
fails = []
def check(cond, msg):
    if not cond: fails.append(msg)
check(len(files) == 64, f"64 html attendus, {len(files)}")
for p in files:
    rel = p.relative_to(BASE).as_posix(); t = p.read_text(encoding="utf-8")
    check(t.count('property="og:type"') <= 1, f"{rel}: og:type en double")
    check('rel="icon"' in t, f"{rel}: favicon absent")
    check('name="theme-color"' in t, f"{rel}: theme-color absent")
    check('rel="canonical"' in t, f"{rel}: canonical absent")
    check(not re.search(r"<button(?![^>]*\btype=)", t), f"{rel}: button sans type")
    check("VERSION LOCALE" not in t and "(local)" not in t and "version locale" not in t.lower(),
          f"{rel}: étiquette locale restante")
    if rel.startswith("guides/"):
        check("#f97316;color:#fff" not in t and "#16a34a;color:#fff" not in t, f"{rel}: contraste CTA/badge")
    if rel.startswith("outils/"):
        n = int(rel.split("/")[1][:2])
        if n <= 16:
            check("addEventListener('submit',e=>e.preventDefault())" in t, f"{rel}: submit non bloqué")
        else:
            check("const repli=" in t, f"{rel}: copie sans repli")
        check("setTimeout(()=>URL.revokeObjectURL" in t, f"{rel}: revoke non différé")
    # syntaxe JS de chaque script inline (hors JSON-LD)
    for i, js in enumerate(re.findall(r"<script>(.*?)</script>", t, re.S)):
        r = subprocess.run(["node", "-e", "new (require('vm').Script)(require('fs').readFileSync(0,'utf8'))"],
                           input=js.encode(), capture_output=True)
        check(r.returncode == 0, f"{rel} script{i}: {r.stderr.decode()[:200]}")
print(f"{len(files)} fichiers, échecs: {len(fails)}")
for f in fails: print("FAIL", f)
sys.exit(1 if fails else 0)
