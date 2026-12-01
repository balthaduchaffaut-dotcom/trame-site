#!/usr/bin/env python3
"""Découpe les logos des outils dans le tableau des connexions d'origine (identite-et-design/trame konnect.png).

Les logos sont des marques : on ne les pixelise pas. On les reprend tels quels, sur fond papier exact,
pour les poser dans les cases en pixels du tableau des intégrations (voir .konnect dans site.css).

Usage : python3 outils/logos.py "../identite-et-design/trame konnect.png" assets/integrations
"""
import sys, os
from PIL import Image

NOMS = [['slack', 'teams', 'figma', 'miro'], ['notion', 'drive', 'hubspot', 'salesforce'], ['asana', 'zapier', 'github', 'jira']]
XS, YS = [180, 432, 1243, 1493], [206, 462, 720]   # centres approximatifs des cases, image de 1672 px de large
PAPIER = (255, 252, 246)

def sombre(p): return sum(p) < 240

def main(src, dst):
    im = Image.open(src).convert('RGB'); px = im.load(); k = im.width / 1672
    os.makedirs(dst, exist_ok=True)
    for j, y in enumerate(YS):
        for i, x in enumerate(XS):
            cx, cy = int(x * k), int(y * k); d0, d1, o = int(66 * k), int(108 * k), int(72 * k)
            # contour intérieur de la case, cherché du centre vers le dehors, sur des lignes qui évitent le logo
            g = next(cx - d for d in range(d0, d1) if sombre(px[cx - d, cy - o]))
            r = next(cx + d for d in range(d0, d1) if sombre(px[cx + d, cy - o]))
            h = next(cy - d for d in range(d0, d1) if sombre(px[cx - o, cy - d]))
            b = next(cy + d for d in range(d0, d1) if sombre(px[cx - o, cy + d]))
            mx, my, c = (g + r) // 2, (h + b) // 2, int(min(r - g, b - h) * .44)
            t = im.crop((mx - c, my - c, mx + c, my + c))
            # le crème de l'image devient le papier exact du site, sans toucher aux couleurs franches
            f = t.getpixel((2, 2)); q = t.load()
            for yy in range(t.height):
                for xx in range(t.width):
                    p = q[xx, yy]; w = max(0, min(1, (min(p) - 150) / (min(f) - 150)))
                    q[xx, yy] = tuple(min(255, round(p[n] + (PAPIER[n] - f[n]) * w)) for n in range(3))
            t = t.resize((128, 128), Image.LANCZOS)
            out = os.path.join(dst, NOMS[j][i] + '.webp'); t.save(out, quality=92, method=6)
            print(out, 'case', (g, h, r, b), 'fond', f)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
