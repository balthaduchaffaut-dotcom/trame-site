#!/usr/bin/env python3
"""Découpe et met en couleur les poses du renard d'une planche au trait (ChatGPT).

Le dessin n'est pas retouché : on garde le trait tel quel (net, sans gris), on remplit l'intérieur en pêche
et on pose les deux pommettes crème sous les yeux, comme sur les sprites d'origine. Pas de recalage sur une
grille : le renard n'en a pas. Le script affiche l'épaisseur du trait de chaque pose et la largeur --rw à
laquelle ce trait vaut 4 px (à reporter dans site.css).

Usage : python3 outils/poses.py planche.png assets/renard 3x2 pointe,loupe:.80:.42,fiche:.62:.72,salue,-,-
Un nom suivi de :x:y remplit en crème (papier) la zone fermée qui contient ce point, donné en fraction de la
largeur et de la hauteur de la pose découpée : la fiche que tient le renard, le verre de la loupe. « - » saute une case.
"""
import sys, os, collections
from PIL import Image

ENCRE, PECHE, CREME = (35, 35, 35, 255), (246, 195, 167, 255), (255, 252, 246, 255)

def composantes(masque, w, h):
    vu = [[False] * w for _ in range(h)]; res = []
    for y in range(h):
        for x in range(w):
            if masque[y][x] and not vu[y][x]:
                pile = [(x, y)]; vu[y][x] = True; pts = []
                while pile:
                    a, b = pile.pop(); pts.append((a, b))
                    for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= c < w and 0 <= d < h and masque[d][c] and not vu[d][c]: vu[d][c] = True; pile.append((c, d))
                res.append(pts)
    return res

def pose(im, creme=None):
    w, h = im.size; px = im.load()
    encre = [[sum(px[x, y]) < 380 for x in range(w)] for y in range(h)]
    # dehors : tout ce qui n'est pas encre et touche le bord de la case
    dehors = [[False] * w for _ in range(h)]
    pile = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while pile:
        x, y = pile.pop()
        if 0 <= x < w and 0 <= y < h and not dehors[y][x] and not encre[y][x]:
            dehors[y][x] = True; pile += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); o = out.load()
    for y in range(h):
        for x in range(w):
            if encre[y][x]: o[x, y] = ENCRE
            elif not dehors[y][x]: o[x, y] = PECHE
    # épaisseur du trait
    n = collections.Counter()
    for y in range(0, h, 2):
        r = 0
        for x in range(w):
            if encre[y][x]: r += 1
            elif r: n[r] += 1; r = 0
    n = {k: v for k, v in n.items() if k >= 8}; m = max(n, key=n.get)
    trait = sum(k * v for k, v in n.items() if abs(k - m) <= 2) / sum(v for k, v in n.items() if abs(k - m) <= 2)
    # les yeux : deux petits traits verticaux, isolés, à la même hauteur
    cs = [c for c in composantes(encre, w, h) if 40 < len(c) < trait * trait * 4]
    bo = [(min(p[0] for p in c), min(p[1] for p in c), max(p[0] for p in c), max(p[1] for p in c)) for c in cs]
    yeux = [b for b in bo if (b[3] - b[1]) > 1.4 * (b[2] - b[0]) and all(o[x, y] != (0, 0, 0, 0) for x, y in ((b[0] - 4, b[1]), (b[2] + 4, b[3])))]
    paire = None
    for a in yeux:
        for b in yeux:
            if a[0] < b[0] and abs(a[1] - b[1]) < trait and trait * 1.5 < b[0] - a[0] < trait * 6: paire = (a, b)
    if paire:
        for k, (x0, y0, x1, y1) in enumerate(paire):
            e = x1 - x0 + 1; lx = round(2 * e); ht = round(e)
            cx0 = x0 - round(.65 * e) - lx if k == 0 else x1 + round(.65 * e) + 1
            cy0 = y1 - round(.35 * e)
            for y in range(cy0, cy0 + ht):
                for x in range(cx0, cx0 + lx):
                    if 0 <= x < w and 0 <= y < h and o[x, y] == PECHE: o[x, y] = CREME
    # rogner
    xs = [x for x in range(w) if any(o[x, y][3] for y in range(h))]; ys = [y for y in range(h) if any(o[x, y][3] for x in range(w))]
    out = out.crop((min(xs), min(ys), max(xs) + 1, max(ys) + 1))
    if creme:
        w, h = out.size; o = out.load(); x0, y0 = int(creme[0] * w), int(creme[1] * h)
        # le point donné peut tomber sur un trait : on prend la case pêche la plus proche
        x0, y0 = min(((x, y) for y in range(max(0, y0 - 30), min(h, y0 + 30)) for x in range(max(0, x0 - 30), min(w, x0 + 30)) if o[x, y] == PECHE), key=lambda p: (p[0] - x0) ** 2 + (p[1] - y0) ** 2)
        pile = [(x0, y0)]
        while pile:
            x, y = pile.pop()
            if 0 <= x < w and 0 <= y < h and o[x, y] == PECHE: o[x, y] = CREME; pile += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return out, trait, bool(paire)

def main(src, dst, grille, noms):
    im = Image.open(src).convert('RGB'); w, h = im.size; nx, ny = (int(v) for v in grille.split('x'))
    for k, nom in enumerate(noms.split(',')):
        if not nom or nom == '-': continue
        nom, *pt = nom.split(':'); i, j = k % nx, k // nx
        s, t, yeux = pose(im.crop((i * w // nx, j * h // ny, (i + 1) * w // nx, (j + 1) * h // ny)), [float(v) for v in pt] if pt else None)
        f = os.path.join(dst, nom + '.png'); s.save(f, optimize=True)
        print(f'{f} : {s.width}×{s.height}, trait {t:.1f} px, --rw:{round(s.width * 4 / t)}px, pommettes {"oui" if yeux else "non"}')

if __name__ == '__main__':
    main(*sys.argv[1:5])
