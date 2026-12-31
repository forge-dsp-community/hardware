"""Einfache 3D-Modelle (VRML) für Teile, zu denen KiCad kein Modell mitbringt. Maße in mm, Koordinaten wie im Footprint (x rechts, y unten, z nach oben).
Umrisse nach dem Bestückungsdruck des Originals, Höhen geschätzt: nur für die Ansicht."""
import math, os
BLK, GRY, SIL, WHT, RED, GLD, BLU, DRK = (.10, .10, .11), (.35, .35, .37), (.75, .75, .77), (.90, .89, .84), (.75, .08, .08), (.83, .68, .21), (.10, .25, .60), (.02, .02, .02)
def box(c, x0, y0, z0, x1, y1, z1): return c, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def zyl(c, x, z, r, y0, y1, n=28):                      # liegender Zylinder entlang y
    p = [(x + r * math.cos(2 * math.pi * i / n), y, z + r * math.sin(2 * math.pi * i / n)) for y in (y0, y1) for i in range(n)]
    return c, p, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
def cinch(): 
    q = [box(BLK, -12.7, -8.0, .1, 12.7, 1.6, 12.5), box(BLK, -12.7, 1.6, 2.2, 12.7, 5.4, 12.5), box(BLK, -13.7, -9.2, .1, 13.7, -8.0, 13.5)]
    for x, c in ((-6.98, WHT), (6.98, RED)): q += [zyl(c, x, 6.5, 5.0, -10.4, -9.2), zyl(SIL, x, 6.5, 4.15, -17.5, -10.4), zyl(DRK, x, 6.5, 3.2, -17.55, -17.5), zyl(GLD, x, 6.5, 1.6, -17.6, -17.55)]
    return q
def rj45():
    q = [box(SIL, -16, -7.3, .1, 16, 13.7, 13.3)]
    for x in (-8, 8): q += [box(DRK, x - 6, 13.7, 2.5, x + 6, 13.75, 9.5), box(DRK, x - 3, 13.7, 1.2, x + 3, 13.75, 2.5), box((.2, .7, .2), x - 6, 13.7, 10.2, x - 3, 13.75, 12), box((.85, .7, .1), x + 3, 13.7, 10.2, x + 6, 13.75, 12)]
    return q
M = {
    'Cinch-Doppel': cinch(), 'RJ45-Doppel': rj45(),
    'Toslink': [box(BLK, -4.85, -12.3, .1, 4.85, 1.3, 10), box(GRY, -3.6, -12.4, 1.8, 3.6, -12.3, 8.4)],
    'TL2201': [box(BLK, -4.25, -4.25, .3, 4.25, 4.25, 8.5), box(WHT, -1.5, -1.5, 8.5, 1.5, 1.5, 12.5)],
    'SIP-8': [box(BLK, -7.05, -11.4, .4, 2.6, 11.4, 11)],
    'Trimmer': [box(BLU, -3.4, -2.4, .2, 3.4, 2.4, 4.5), zyl(GLD, 2.2, 3.4, .8, 2.4, 2.9)],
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
def write(d):
    os.makedirs(d, exist_ok=True); k = 1 / 2.54
    for n, q in M.items():
        o = '#VRML V2.0 utf8\n'
        for c, p, f in q:
            p = [(x * k, -y * k, z * k) for x, y, z in p]; f = aussen(p, f)
            o += 'Shape { appearance Appearance { material Material { diffuseColor %g %g %g ambientIntensity 0.3 specularColor 0.2 0.2 0.2 shininess 0.2 } }\n geometry IndexedFaceSet { solid TRUE coord Coordinate { point [ %s ] }\n coordIndex [ %s ] } }\n' % (*c, ', '.join('%.4f %.4f %.4f' % x for x in p), ', '.join(' '.join(map(str, i)) + ' -1' for i in f))
        open('%s/%s.wrl' % (d, n), 'w').write(o)
