#!/usr/bin/env python3
"""Recale un dessin en pixel art (sorti de ChatGPT) sur sa propre grille et sur la palette du site.

ChatGPT dessine de « gros pixels » qui ne tombent jamais sur une grille exacte : cases un peu inégales,
bords lissés, teintes voisines de la palette. Ce script retrouve la grille du dessin (pas et décalage,
d'après l'épaisseur du trait et la position des bords), puis donne à chaque case une couleur de la
palette. Il ne rééchantillonne pas : une case du dessin d'origine donne une case en sortie.

Sortie : PNG à 1 px par case. Le papier autour du dessin est transparent ; le papier enfermé dans le
dessin reste opaque. À afficher en image-rendering:pixelated, à 4, 6 ou 8 px par case.

Usage :
  python3 outils/recaler.py source.png sortie.png            une image entière
  python3 outils/recaler.py planche.png dossier/ 3x3 a,b,c…  une planche en grille, un fichier par case
Option : --pas 21 (taille d'une case dans la source, si la mesure automatique se trompe).
"""
import sys, os, collections
from PIL import Image

PAL = [(255, 252, 246), (35, 35, 35), (246, 195, 167), (164, 64, 35)]  # papier, encre, pêche, braise
PAPIER, ENCRE, PECHE, BRAISE = 0, 1, 2, 3

def classe(p, _cache={}):
    """Couleur de palette d'un pixel. Les gris des bords lissés vont au papier ou à l'encre, jamais à la pêche."""
    c = _cache.get(p)
    if c is None:
        r, g, b = p; hi, lo = max(p), min(p)
        if hi < 120: c = ENCRE
        elif hi - lo < 34: c = PAPIER if hi > 150 else ENCRE
        elif hi < 222 and hi - lo > 90: c = BRAISE
        else: c = PECHE
        _cache[p] = c
    return c

def carte(im):
    w, h = im.size
    d = [classe(p) for p in im.getdata()]
    return [d[y * w:(y + 1) * w] for y in range(h)], w, h

def trait(g, w, h):
    """Épaisseur du trait d'encre : la longueur de passage la plus fréquente."""
    n = collections.Counter()
    for y in range(0, h, 3):
        r = 0
        for v in g[y]:
            if v == ENCRE: r += 1
            elif r: n[r] += 1; r = 0
    for x in range(0, w, 3):
        r = 0
        for y in range(h):
            if g[y][x] == ENCRE: r += 1
            elif r: n[r] += 1; r = 0
    n = {k: v for k, v in n.items() if k >= 6}
    m = max(n, key=n.get)
    proches = {k: v for k, v in n.items() if abs(k - m) <= max(2, m * .12)}
    return sum(k * v for k, v in proches.items()) / sum(proches.values())

def bords(g, w, h):
    ex, ey = [0] * (w + 1), [0] * (h + 1)
    for y in range(0, h, 2):
        l = g[y]
        for x in range(1, w):
            if l[x] != l[x - 1]: ex[x] += 1
    for y in range(1, h):
        a, b = g[y - 1], g[y]
        ey[y] = sum(1 for x in range(0, w, 2) if a[x] != b[x])
    return ex, ey

def grille(e, s0):
    """Pas et décalage qui font tomber le plus de bords sur les lignes de la grille."""
    n = len(e); best = (-1, s0, 0)
    doux = [e[max(0, i - 1)] * .5 + e[i] + e[min(n - 1, i + 1)] * .5 for i in range(n)]
    s = s0 * .86
    while s <= s0 * 1.16:
        for o10 in range(0, int(s * 2)):
            o = o10 / 2; t = 0; k = 0; x = o
            while x < n:
                t += doux[int(round(x))] if int(round(x)) < n else 0; k += 1; x += s
            if k and t / k > best[0]: best = (t / k, s, o)
        s += .04
    return best[1], best[2]

def recaler(im, pas=None):
    im = im.convert('RGB'); g, w, h = carte(im)
    s0 = pas or trait(g, w, h)
    ex, ey = bords(g, w, h)
    sx, ox = grille(ex, s0); sy, oy = grille(ey, s0)
    cols, rows = int((w - ox) / sx) + 2, int((h - oy) / sy) + 2
    out = [[PAPIER] * cols for _ in range(rows)]
    for j in range(rows):
        y0, y1 = oy + (j - 1) * sy, oy + j * sy
        ya, yb = max(0, int(y0 + sy * .18)), min(h, int(y1 - sy * .18) + 1)
        if ya >= yb: continue
        for i in range(cols):
            x0, x1 = ox + (i - 1) * sx, ox + i * sx
            xa, xb = max(0, int(x0 + sx * .18)), min(w, int(x1 - sx * .18) + 1)
            if xa >= xb: continue
            n = [0, 0, 0, 0]; t = 0
            for y in range(ya, yb):
                l = g[y]
                for x in range(xa, xb): n[l[x]] += 1; t += 1
            if n[ENCRE] >= t * .42: out[j][i] = ENCRE
            else:
                n[ENCRE] = 0; out[j][i] = max(range(4), key=lambda k: n[k])
    # rogner au dessin
    js = [j for j in range(rows) if any(out[j])]; is_ = [i for i in range(cols) if any(out[j][i] for j in range(rows))]
    out = [r[min(is_):max(is_) + 1] for r in out[min(js):max(js) + 1]]
    rows, cols = len(out), len(out[0])
    # papier du dehors : transparent (remplissage depuis les bords)
    dehors = [[False] * cols for _ in range(rows)]
    pile = [(i, j) for i in range(cols) for j in (0, rows - 1)] + [(i, j) for j in range(rows) for i in (0, cols - 1)]
    while pile:
        i, j = pile.pop()
        if 0 <= i < cols and 0 <= j < rows and not dehors[j][i] and out[j][i] == PAPIER:
            dehors[j][i] = True; pile += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    res = Image.new('RGBA', (cols, rows), (0, 0, 0, 0)); o = res.load()
    for j in range(rows):
        for i in range(cols):
            if not dehors[j][i]: o[i, j] = PAL[out[j][i]] + (255,)
    return res, (sx + sy) / 2

def main(a):
    pas = None
    if '--pas' in a: k = a.index('--pas'); pas = float(a[k + 1]); del a[k:k + 2]
    src, dst = a[0], a[1]
    im = Image.open(src).convert('RGB')
    if len(a) > 2:  # planche : on mesure le pas sur la planche entière, puis on recale chaque case
        nx, ny = (int(v) for v in a[2].split('x')); noms = a[3].split(',')
        if pas is None: g, w, h = carte(im); pas = trait(g, w, h)
        w, h = im.size; os.makedirs(dst, exist_ok=True)
        for k, nom in enumerate(noms):
            if not nom or nom == '-': continue
            i, j = k % nx, k // nx
            r, s = recaler(im.crop((i * w // nx, j * h // ny, (i + 1) * w // nx, (j + 1) * h // ny)), pas)
            f = os.path.join(dst, nom + '.png'); r.save(f, optimize=True)
            print(f'{f} : {r.width}×{r.height} cases (pas {s:.1f} px)')
    else:
        r, s = recaler(im, pas); r.save(dst, optimize=True)
        print(f'{dst} : {r.width}×{r.height} cases (pas {s:.1f} px)')

if __name__ == '__main__':
    main(sys.argv[1:])
