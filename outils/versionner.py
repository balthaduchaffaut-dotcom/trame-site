#!/usr/bin/env python3
"""Colle à site.css et site.js, dans les trois pages, une empreinte de leur contenu : site.css?v=1a2b3c4d.

Pourquoi : le site existe en plusieurs versions qui partagent ces deux noms de fichier, et GitHub Pages
laisse les navigateurs les garder dix minutes. Sans empreinte, après une bascule de version, un visiteur
reçoit la nouvelle page avec l'ancienne feuille de style : un mélange cassé. Avec l'empreinte, l'adresse
change dès que le contenu change, et la page charge toujours les fichiers qui vont avec elle.

À lancer depuis la racine du site après toute modification de site.css ou de site.js :
  python3 outils/versionner.py
outils/verifier.mjs échoue si les empreintes ne sont pas à jour.
"""
import hashlib, re

PAGES = ['index.html', 'tarifs.html', 'cas-usage.html']
V = {f: hashlib.sha1(open(f, 'rb').read()).hexdigest()[:8] for f in ('site.css', 'site.js')}

for p in PAGES:
    s = open(p, encoding='utf-8').read()
    t, n = re.subn(r'(href|src)="(site\.(?:css|js))(?:\?v=[0-9a-f]+)?"', lambda m: f'{m.group(1)}="{m.group(2)}?v={V[m.group(2)]}"', s)
    assert n == 2, f'{p} : {n} lien(s) trouvé(s) au lieu de 2'
    if t != s: open(p, 'w', encoding='utf-8').write(t)
    print(p, 'mis à jour' if t != s else 'déjà à jour')
print(V)
