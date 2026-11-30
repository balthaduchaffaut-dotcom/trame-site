#!/usr/bin/env python3
"""Dessine les coins en pixels : un angle de section qui se défait en points sur la grille.

Plein dans l'angle, de plus en plus clairsemé en s'en éloignant, avec quelques points détachés.
Cases de 8 px (deux unités). Le tirage est fixé par la graine : relancer redonne les mêmes dessins.
Sortie : assets/pixels/coin-*.svg, un seul tracé par fichier, coordonnées entières (aucun joint).
"""
import math, random

CASE = 8
PAPIER, PECHE = '#FFFCF6', '#F6C3A7'

def coin(nom, cols, rows, angle, couleur, graine, portee=1.0):
    random.seed(graine)
    g = [[False] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            # distance à l'angle, mesurée en diagonale aplatie : le dessin suit le bord du haut plus que celui du côté
            d = math.hypot(c / (cols * portee), r / (rows * portee * 0.72))
            p = 1.0 if d < 0.30 else max(0.0, 1.0 - (d - 0.30) / 0.62) ** 1.7
            g[r][c] = random.random() < p
    # quelques perles détachées, loin de l'angle
    for _ in range(max(2, cols // 5)):
        c, r = random.randrange(cols // 3, cols), random.randrange(rows // 4, rows)
        if math.hypot(c / cols, r / rows) < 1.05: g[r][c] = True
    d = []
    for r in range(rows):
        c = 0
        while c < cols:
            if g[r][c]:
                c2 = c
                while c2 < cols and g[r][c2]: c2 += 1
                x0, x1 = (c, c2) if 'l' in angle else (cols - c2, cols - c)
                y = r if 't' in angle else rows - 1 - r
                d.append(f'M{x0 * CASE} {y * CASE}h{(x1 - x0) * CASE}v{CASE}h-{(x1 - x0) * CASE}z'); c = c2
            else: c += 1
    w, h = cols * CASE, rows * CASE
    open(f'assets/pixels/{nom}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges"><path fill="{couleur}" d="{"".join(d)}"/></svg>\n')
    print(f'{nom}.svg : {w} × {h} px')

if __name__ == '__main__':
    coin('coin-tl-papier', 26, 22, 'tl', PAPIER, 11)        # Intégrations, en haut à gauche
    coin('coin-br-peche', 26, 22, 'br', PECHE, 23)          # Intégrations, en bas à droite
    coin('coin-br-peche-2', 26, 22, 'br', PECHE, 41)        # clôtures en braise, en bas à droite
    coin('coin-tl-peche-petit', 10, 15, 'tl', PECHE, 5)     # Comment ça marche, en haut à gauche
