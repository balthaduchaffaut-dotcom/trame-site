#!/usr/bin/env python3
"""Version d'essai « canevas » d'une illustration au trait : on la ramène sur une grille de points.

Chaque case de la grille prend une des couleurs de la palette (encre, pêche, braise) ou reste vide
(papier, rendu transparent). Une case devient encre dès qu'un trait la traverse assez : les lignes
restent continues. Sortie : PNG à 1 px par case, à afficher en image-rendering:pixelated avec
4 px par case. Ce sont des essais : les versions définitives se redessinent (voir PROMPTS-VISUELS.md).

Usage : python3 outils/pixeliser.py source.jpg sortie.png largeur_en_cases [seuil_encre]
"""
import sys
from PIL import Image

PAL = {'papier': (255, 252, 246), 'encre': (35, 35, 35), 'peche': (246, 195, 167), 'braise': (164, 64, 35)}

def proche(p):
    return min(PAL, key=lambda k: sum((p[i] - PAL[k][i]) ** 2 for i in range(3)))

def pixeliser(src, dst, cols, seuil=0.3):
    im = Image.open(src).convert('RGB'); w, h = im.size
    # rogner au dessin (tout ce qui n'est pas du papier)
    px = im.load()
    xs = [x for x in range(0, w, 2) for y in range(0, h, 4) if proche(px[x, y]) != 'papier']
    ys = [y for y in range(0, h, 2) for x in range(0, w, 4) if proche(px[x, y]) != 'papier']
    x0, x1, y0, y1 = max(0, min(xs) - 4), min(w, max(xs) + 5), max(0, min(ys) - 4), min(h, max(ys) + 5)
    im = im.crop((x0, y0, x1, y1)); w, h = im.size; px = im.load()
    c = w / cols; rows = round(h / c)
    out = Image.new('RGBA', (cols, rows), (0, 0, 0, 0)); o = out.load()
    for j in range(rows):
        for i in range(cols):
            n = {k: 0 for k in PAL}; t = 0
            for y in range(int(j * c), min(h, int((j + 1) * c))):
                for x in range(int(i * c), min(w, int((i + 1) * c))):
                    n[proche(px[x, y])] += 1; t += 1
            if not t: continue
            if n['encre'] / t >= seuil: k = 'encre'
            else:
                del n['encre']; k = max(n, key=n.get)
            if k != 'papier': o[i, j] = PAL[k] + (255,)
    out.save(dst, optimize=True)
    print(f'{dst} : {cols}×{rows} cases')

if __name__ == '__main__':
    pixeliser(sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else 0.3)
