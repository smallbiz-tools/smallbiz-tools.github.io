# Corrections navigateur guides/outils — 31/12/2026 (local, aucun push)

Base : copie de `arbre-publication-v2-seo-2026-12-31` (64 HTML : accueil, 31 guides + index, 31 outils).
Corrections appliquées dans `arbre-corrige/` par `corriger.py` (idempotent, 2e passage = 0 modification).

## Défauts corrigés
1. **Guides (31)** : `og:type` en double retiré.
2. **Guides + outils (63)** : favicon et `theme-color` ajoutés (seul l'accueil les avait).
3. **Outils (31)** : canonical, og:url/type/site_name/locale/title/description, twitter:card, robots ajoutés.
4. **Outils (31)** : titres « (local) / (version locale) » nettoyés → « … gratuit — SmallBiz Tools » ;
   étiquette « VERSION LOCALE NON PUBLIÉE » retirée (15) ; pied « version locale » → « calcul sur votre appareil » (16).
5. **Outils 1-16** : touche Entrée dans le formulaire rechargeait la page → `submit` + `preventDefault`.
6. **Outils 17-31** : copie sans Clipboard API (contexte non sécurisé, ancien navigateur) ne faisait rien
   → repli textarea + `execCommand`, message honnête si échec.
7. **Outils (31)** : téléchargement .txt, révocation de l'URL Blob différée de 4 s (Safari/Firefox).
8. **Boutons (78)** : `type="button"` ajouté partout où il manquait.
9. **Champs nombre (7)** : `inputmode="decimal"` pour le clavier mobile.
10. **Guides (32)** : contraste CTA orange `#f97316`→`#c2410c` et badge vert `#16a34a`→`#15803d` (texte blanc).

## Tests
`python3 test_corrections.py` → **64 fichiers, 0 échec**, exit 0.
Contrôles : og:type unique, favicon/theme/canonical présents, aucun bouton sans type, aucune étiquette
locale, contraste guides, submit bloqué (1-16), repli copie (17-31), revoke différé, et syntaxe JS de
chaque script inline vérifiée par Node (`vm.Script`).
Non revérifié ici : rendu navigateur réel/Android des pages corrigées (à faire après publication autorisée).

## Reste / publication
Aucun push, aucune publication, aucune vente. Pour publier : pousser `arbre-corrige/` sur
`smallbiz-tools/smallbiz-tools.github.io` avec autorisation explicite, puis retester en ligne
(accueil, 1 guide, 1 outil 1-16 touche Entrée, 1 outil 17-31 copie) et sur Android.
Conclusion inchangée : prêt techniquement, non prêt commercialement avant couveuse signée + CGV + HT/TTC écrit.
