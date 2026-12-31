"""Einfache 3D-Modelle (VRML) für Teile, zu denen KiCad kein Modell mitbringt. Maße in mm, Koordinaten wie im Footprint (x rechts, y unten, z nach oben).
Umrisse nach dem Bestückungsdruck des Originals, Höhen geschätzt oder aus den Ausschnitten des Originalgehäuses: nur für die Ansicht."""
import math, os
BLK, GRY, SIL, WHT, RED, GLD, BLU, DRK = (.10, .10, .11), (.35, .35, .37), (.75, .75, .77), (.90, .89, .84), (.75, .08, .08), (.83, .68, .21), (.10, .25, .60), (.02, .02, .02)
def box(c, x0, y0, z0, x1, y1, z1): return c, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def zyl(c, x, z, r, y0, y1, n=28):                      # liegender Zylinder entlang y
    p = [(x + r * math.cos(2 * math.pi * i / n), y, z + r * math.sin(2 * math.pi * i / n)) for y in (y0, y1) for i in range(n)]
    return c, p, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
def steh(c, x, y, r, z0, z1, r1=None, n=28):            # stehender Zylinder oder Kegelstumpf
    p = [(x + q * math.cos(2 * math.pi * i / n), y + q * math.sin(2 * math.pi * i / n), z) for z, q in ((z0, r), (z1, r1 or r)) for i in range(n)]
    return c, p, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
def cinch():                                            # Gehäuse endet hinter der Blende (y -5,2), Kragen und Hülse gehen durch deren 12,2-mm-Löcher, Achse 8,4 mm über der Platine
    q = [box(WHT, -12.7, -3.8, .1, 12.7, 1.6, 14.4), box(WHT, -12.7, 1.6, 2.2, 12.7, 5.4, 14.4), box(BLK, -13.7, -5.0, .1, 13.7, -3.8, 14.8)]
    for x in (-6.98, 6.98): q += [zyl(BLK, x, 8.4, 5.7, -9.2, -5.0), zyl(GLD, x, 8.4, 4.15, -17.5, -9.2), zyl(DRK, x, 8.4, 3.2, -17.55, -17.5), zyl(GLD, x, 8.4, 1.6, -17.6, -17.55)]
    return q
def leiste_unten():                                     # JP-IN: von unten gesteckt, Stifte zum Rand (x nach außen), Steckbrücke auf 5-6
    q = [box(BLK, 4.0, -3.81, -6.4, 6.5, 3.81, -1.3)]
    for y in (-2.54, 0, 2.54):
        for x, z in ((1.27, -2.6), (-1.27, -5.1)): q += [box(SIL, x - .32, y - .32, z - .32, x + .32, y + .32, 1.2), box(GLD, x, y - .32, z - .32, 12.5, y + .32, z + .32)]
    return q + [box((.10, .30, .75), 6.6, 1.3, -6.4, 13.2, 3.78, -1.3)]
def buchse(nx, ny, p, h):                               # stehende Buchsenleiste, Raster p, Höhe h
    q = [box(BLK, -nx * p / 2, -ny * p / 2, .05, nx * p / 2, ny * p / 2, h)]
    for x, y in ((p * (i - (nx - 1) / 2), p * (j - (ny - 1) / 2)) for i in range(nx) for j in range(ny)): q += [box(SIL, x - .25, y - .15, -2.6, x + .25, y + .15, .05), box(DRK, x - .35, y - .35, h, x + .35, y + .35, h + .01)]
    return q
def wanne():                                            # U$8: 2x5, abgewinkelt, Gehäuse 15 mm breit (am Gerät gemessen), übrige Maße wie die KiCad-Wanne
    q = [box(BLK, 3.1, -7.5, .1, 4.9, 7.5, 9.1), box(BLK, 4.9, -7.5, .1, 12, -6.6, 9.1), box(BLK, 4.9, 6.6, .1, 12, 7.5, 9.1), box(BLK, 4.9, -6.6, .1, 12, 6.6, 1.3), box(BLK, 4.9, -6.6, 7.9, 12, -2.2, 9.1), box(BLK, 4.9, 2.2, 7.9, 12, 6.6, 9.1)]
    for y in range(-2, 3):
        for x, z in ((1.27, 3.4), (-1.27, 5.94)): q += [box(SIL, x - .32, y * 2.54 - .32, -2.8, x + .32, y * 2.54 + .32, z + .32), box(GLD, x, y * 2.54 - .32, z - .32, 11, y * 2.54 + .32, z + .32)]
    return q
def elko(d, h, mantel=SIL, balken=None):                # Balken = Minus (Pad 2, rechts)
    r = d / 2; q = [steh(BLK, 0, 0, r - .3, .1, .6), steh(mantel, 0, 0, r, .6, 1.8), steh(mantel, 0, 0, r - .25, 1.8, 2.3), steh(mantel, 0, 0, r, 2.3, h - .3), steh(SIL, 0, 0, r, h - .3, h, r - .3)]
    if balken: n = [math.radians(a) for a in range(-60, 61, 10)]; m = len(n); q.append((balken, [((r - .35) * math.cos(a), (r - .35) * math.sin(a), z) for z in (h - .02, h + .04) for a in n], [tuple(range(m)), tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]))
    else: q.append(box((.70, .74, .78), r - .25, -r * .3, 2.6, r + .05, r * .3, h - .6))
    return q
def rj45():
    q = [box(SIL, -16, -7.3, .1, 16, 13.7, 13.3)]
    for x in (-8, 8): q += [box(DRK, x - 6, 13.7, 2.5, x + 6, 13.75, 9.5), box(DRK, x - 3, 13.7, 1.2, x + 3, 13.75, 2.5), box((.2, .7, .2), x - 6, 13.7, 10.2, x - 3, 13.75, 12), box((.85, .7, .1), x + 3, 13.7, 10.2, x + 6, 13.75, 12)]
    return q
def draht(*b):                                          # Drahtbrücken an JP1: (x, y0, y1)
    return [t for x, a, e in b for t in (zyl(SIL, x, .95, .3, a - .3, e + .3), *(box(SIL, x - .3, y - .3, -1.8, x + .3, y + .3, .95) for y in (a, e)), *(box(SIL, x - .6, y - .6, .03, x + .6, y + .6, .4) for y in (a, e)))]
def led(c, h=26.0):                                      # 3-mm-LED auf langen Beinen, Spitze bündig mit dem Gehäusedeckel (h über der Platine)
    return [box(SIL, x - .25, -.25, -1.8, x + .25, .25, h - 5) for x in (-1.27, 1.27)] + [steh(c, 0, 0, 1.9, h - 5, h - 4), steh(c, 0, 0, 1.5, h - 4, h - 1.3), steh(c, 0, 0, 1.5, h - 1.3, h - .5, 1.1), steh(c, 0, 0, 1.1, h - .5, h, .3)]
M = {
    'Drahtbruecken-I': draht((1.27, -3.81, -1.27), (-1.27, -3.81, -1.27), (-1.27, 1.27, 3.81)),
    'Massedraht': [steh((.80, .45, .25), 0, 0, .7, -2.3, 18.3)],         # 1,4 mm, für 15,9 mm Abstand der Aufsatzplatine
    'Cinch-Doppel': cinch(), 'RJ45-Doppel': rj45(),
    'Toslink': [box(BLK, -4.85, -12.3, .1, 4.85, 1.3, 9.7), box(GRY, -3.6, -12.4, 1.8, 3.6, -12.3, 8.4)],
    'TL2201': [box(BLK, -4.25, -4.25, .3, 4.25, 4.25, 8.5), steh(BLK, 0, 0, 1.5, 8.5, 10.5), steh(BLK, 0, 0, 3.6, 10.5, 14)],
    'SIP-8': [box(BLK, -7.05, -11.4, .4, 2.6, 11.4, 11)],
    'Trimmer': [box((.80, .72, .56), -3.2, -2.2, .1, 3.2, 2.2, 6.8), steh(GLD, 2.1, 1.35, .8, 6.8, 7.3), box(DRK, 1.4, 1.25, 7.3, 2.8, 1.45, 7.32)],
    'Elko-14': elko(13, 20, BLK), 'Elko-10': elko(10, 16, BLK), 'Elko-8': elko(8, 12.5, BLK), 'Elko-10-P': elko(10, 12.5, SIL, (.05, .45, .80)), 'Elko-6.3-P': elko(6.3, 9, SIL, (.50, .38, .70)),
    'Stiftleiste-unten': leiste_unten(), 'Buchsenleiste-2x03-2mm': buchse(2, 3, 2.0, 4.5), 'Wanne-2x05': wanne(),
    'Stiftwanne-4': [box(BLK, -8.1, -11.0, .3, 8.1, -1.8, 8.0)] + [t for i in range(4) for x in ((i - 1.5) * 3.81,) for t in (box(GLD, x - .5, -.5, -1.8, x + .5, .5, 3.9), box(GLD, x - .5, -1.8, 2.9, x + .5, .5, 3.9))],
    'DCW08': [box(BLK, -10.15, -15.9, .5, 10.15, 15.9, 12.7)],
    **{'LED-3mm-' + n: led(c) for n, c in (('gruen', (.1, .65, .15)), ('gelb', (.95, .78, .05)), ('rot', (.85, .05, .05)))},
    'FFC-16-stehend': [box(WHT, -2.0, -5.6, .1, 2.0, 5.6, 4.2), box((.45, .25, .1), -1.3, -5.2, 4.2, .9, 5.2, 5.0)],
}
def aussen(p, f):
    """Flächen so umlaufen, dass sie nach außen zeigen (alle Körper sind konvex)"""
    m = [sum(q[i] for q in p) / len(p) for i in range(3)]; o = []
    for i in f:
        a, b, c = (p[k] for k in i[:3]); u = [b[k] - a[k] for k in range(3)]; v = [c[k] - a[k] for k in range(3)]
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        o.append(i if sum(n[k] * (a[k] - m[k]) for k in range(3)) > 0 else i[::-1])
    return o
def write(d, M=M):
    os.makedirs(d, exist_ok=True); k = 1 / 2.54
    for n, q in M.items():
        o = '#VRML V2.0 utf8\n'
        for c, p, f in q:
            p = [(x * k, -y * k, z * k) for x, y, z in p]; f = aussen(p, f)
            o += 'Shape { appearance Appearance { material Material { diffuseColor %g %g %g ambientIntensity 0.3 specularColor 0.2 0.2 0.2 shininess 0.2 } }\n geometry IndexedFaceSet { solid TRUE coord Coordinate { point [ %s ] }\n coordIndex [ %s ] } }\n' % (*c, ', '.join('%.4f %.4f %.4f' % x for x in p), ', '.join(' '.join(map(str, i)) + ' -1' for i in f))
        open('%s/%s.wrl' % (d, n), 'w').write(o)
