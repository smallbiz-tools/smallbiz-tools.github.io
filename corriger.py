#!/usr/bin/env python3
"""Corrections navigateur guides/outils — local uniquement, aucun push."""
import pathlib, re, html
BASE = pathlib.Path(__file__).parent / "arbre-corrige"
SITE = "https://smallbiz-tools.github.io"
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'%3E%3Crect width=\'100\' height=\'100\' rx=\'22\' fill=\'%236d28d9\'/%3E%3Ctext x=\'50\' y=\'68\' font-size=\'52\' text-anchor=\'middle\' fill=\'white\' font-family=\'sans-serif\' font-weight=\'bold\'%3ES%3C/text%3E%3C/svg%3E">'
counts = {}
def bump(k, n=1): counts[k] = counts.get(k, 0) + n

for p in sorted(BASE.rglob("*.html")):
    rel = p.relative_to(BASE).as_posix()
    t = orig = p.read_text(encoding="utf-8")
    # 1. og:type en double (guides)
    seen = False
    def dedup(m):
        global seen
        if seen: bump("og_type_doublon_retire"); return ""
        seen = True; return m.group(0)
    t = re.sub(r'<meta property="og:type" content="website">\s*', dedup, t)
    # 2. favicon + theme-color manquants
    if 'rel="icon"' not in t:
        t = t.replace("</head>", FAVICON + '<meta name="theme-color" content="#6d28d9"></head>', 1) \
            if "</head>" in t else t.replace("<style>", FAVICON + '<meta name="theme-color" content="#6d28d9"><style>', 1)
        bump("favicon_theme_ajoutes")
    # 3. outils : canonical/og/twitter + titres "local"
    if rel.startswith("outils/"):
        url = f"{SITE}/{rel}"
        title = re.search(r"<title>(.*?)</title>", t, re.S).group(1)
        clean = re.sub(r"\s*\((?:version )?local[e]?\)\s*", " ", title).strip()
        clean = clean.replace(" — SmallBiz Tools", " gratuit — SmallBiz Tools") if "gratuit" not in clean else clean
        if clean != title:
            t = t.replace(f"<title>{title}</title>", f"<title>{clean}</title>", 1); bump("titre_outil_nettoye")
        if " · VERSION LOCALE NON PUBLIÉE" in t:
            t = t.replace(" · VERSION LOCALE NON PUBLIÉE", ""); bump("etiquette_locale_retiree")
        if "version locale, rien n'est envoyé" in t:
            t = t.replace("version locale, rien n'est envoyé", "calcul sur votre appareil, rien n'est envoyé")
            bump("pied_version_locale_corrige")
        desc = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
        meta = (f'<link rel="canonical" href="{url}">'
                f'<meta property="og:url" content="{url}"><meta property="og:type" content="website">'
                f'<meta property="og:site_name" content="SmallBiz Tools"><meta property="og:locale" content="fr_FR">'
                f'<meta property="og:title" content="{html.escape(clean, quote=True)}">'
                f'<meta property="og:description" content="{desc}">'
                f'<meta name="twitter:card" content="summary"><meta name="robots" content="index,follow">')
        if 'rel="canonical"' not in t:
            t = re.sub(r'(<meta name="description" content="[^"]*">)', r"\1" + meta, t, count=1)
            bump("canonical_og_outil_ajoutes")
        # 4. Entrée dans un formulaire ne doit pas recharger la page (outils 1-16)
        if "form.addEventListener('input',render);" in t and "addEventListener('submit'" not in t:
            t = t.replace("form.addEventListener('input',render);",
                          "form.addEventListener('input',render);form.addEventListener('submit',e=>e.preventDefault());")
            bump("submit_preventDefault")
        # 5. téléchargement : révocation différée (Safari/Firefox)
        if "a.click();URL.revokeObjectURL(a.href)" in t:
            t = t.replace("a.click();URL.revokeObjectURL(a.href)",
                          "a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000)")
            bump("revoke_differe")
        # 6. copie sans Clipboard API (contexte non sécurisé) : repli textarea (outils 17-31)
        old = "function copier(){const t=$('resultat').innerText;navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>msg('Copié ✓')).catch(()=>msg('Copie impossible ici : sélectionnez le texte.'));}"
        new = ("function copier(){const t=$('resultat').innerText;"
               "const repli=()=>{const ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';"
               "document.body.appendChild(ta);ta.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}ta.remove();"
               "msg(ok?'Copié ✓':'Copie impossible ici : sélectionnez le texte.');};"
               "if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(()=>msg('Copié ✓')).catch(repli);}else{repli();}}")
        if old in t: t = t.replace(old, new); bump("copie_repli")
    # 7. boutons sans type (soumission implicite / comportement navigateur)
    t, n = re.subn(r"<button(?![^>]*\btype=)", '<button type="button"', t)
    bump("button_type_ajoute", n)
    t = t.replace("'<button class=\"sec\" onclick=\"supprimer('", "'<button type=\"button\" class=\"sec\" onclick=\"supprimer('")
    # 8. clavier décimal mobile sur champs nombre
    t, n = re.subn(r'(<input[^>]*type="number"(?![^>]*inputmode=)[^>]*?)>', r'\1 inputmode="decimal">', t)
    bump("inputmode_decimal", n)
    # 9. contraste CTA/badge guides (blanc sur orange/vert trop clair)
    if rel.startswith("guides/"):
        t2 = t.replace("background:#f97316;color:#fff", "background:#c2410c;color:#fff") \
              .replace("background:#16a34a;color:#fff", "background:#15803d;color:#fff")
        if t2 != t: bump("contraste_guide_corrige")
        t = t2
    if t != orig: p.write_text(t, encoding="utf-8"); bump("fichiers_modifies")
print(counts)
