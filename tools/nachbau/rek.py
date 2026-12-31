"""Liest die Eagle-Bilder einer Originalplatine: Kupferinseln je Lage, Vias, Durchsteckpads, SMD-Pads (Lötstopp-Rahmen) und Bauteilkreuze.
   Alle Maße in mm, Ursprung = linke obere Ecke von org (px), y nach unten, Draufsicht (Unterseite in Durchsicht)."""
import glob, heapq, os
import numpy as np, cv2, numba
from PIL import Image
from scipy import ndimage as nd
PPM = 300 / 25.4
@numba.njit(cache=True)
def _side(G, x0, y0, x1, y1):
    H, W = G.shape
    if x0 < 0 or y0 < 0 or x1 >= W or y1 >= H: return 0.0
    m = 1.0
    for y in (y0, y1): m = min(m, G[y, x0:x1 + 1].sum() / (x1 - x0 + 1))
    for x in (x0, x1): m = min(m, G[y0:y1 + 1, x].sum() / (y1 - y0 + 1))
    return m
@numba.njit(cache=True)
def _two(G, x, y):
    out = np.zeros((2, 4), np.int64); best = 0
    for o in range(2):
        for half in range(3, 22):
            for dq in range(-1, 2):
                for i in range(1, 16):
                    for l in range(5, 40):
                        A = (l + 1) * (2 * half + dq + 1)
                        if A <= best: continue
                        q = (x - i - l, y - half, x - i, y + half + dq) if o == 0 else (x - half, y - i - l, x + half + dq, y - i)
                        if _side(G, *q) < .93: continue
                        for di in range(-1, 2):
                            p = (x + i + di, y - half, x + i + l + di, y + half + dq) if o == 0 else (x - half, y + i + di, x + half + dq, y + i + l + di)
                            if _side(G, *p) >= .93: best = A; out[0] = np.array(q); out[1] = np.array(p); break
    return out
@numba.njit(cache=True)
def _flood(d, m):
    """Wasserscheide vom breitesten Kupfer zum schmalsten, 4er-Nachbarschaft; Grenzpunkte werden 0"""
    H, W = d.shape; w = m.copy(); seen = m != 0; q = [(np.float32(0), np.int64(0), np.int64(0))]; q.pop(); n = 0; D = ((0, 1), (1, 0), (0, -1), (-1, 0))
    def_ = m > 0
    for y in range(H):
        for x in range(W):
            if def_[y, x]:
                for a, b in D:
                    Y, X = y + a, x + b
                    if 0 <= Y < H and 0 <= X < W and d[Y, X] > 0 and not seen[Y, X]: seen[Y, X] = True; n += 1; heapq.heappush(q, (-d[Y, X], np.int64(n), np.int64(Y * W + X)))
    while len(q):
        _, _, k = heapq.heappop(q); y, x = k // W, k % W; l = 0; ok = True
        for a, b in D:
            Y, X = y + a, x + b
            if 0 <= Y < H and 0 <= X < W and w[Y, X] > 0:
                if l == 0: l = w[Y, X]
                elif l != w[Y, X]: ok = False
        if not ok: continue
        w[y, x] = l
        for a, b in D:
            Y, X = y + a, x + b
            if 0 <= Y < H and 0 <= X < W and d[Y, X] > 0 and not seen[Y, X]: seen[Y, X] = True; n += 1; heapq.heappush(q, (-d[Y, X], np.int64(n), np.int64(Y * W + X)))
    return w
class Rek:
    def __init__(s, d, prefix, layers, org, lsuf=None, pads='PADS', vias='VIAS', bridges={}, cut=(), seeds={}, arm=4, heal={}):
        """layers: {'F.Cu': 'TOP', ...};  bridges {Lage: px}: Brücken bis zu dieser Fläche auftrennen (Spalte schmaler als ein Bildpunkt);  cut: [(Lage, (x, y), (x, y))];
           seeds {Lage: [Linienzug, ...]}: Leiterbahnen, deren Spalt zur Fläche im Bild stellenweise zugelaufen ist, per Wasserscheide trennen; letzter Eintrag = Liste von Punkten der Fläche;
           heal {Lage: px}: im Bild unterbrochene, 1 Bildpunkt breite Isolationsspalte über Lücken bis zu dieser Länge schließen"""
        s.d, s.prefix, s.org, s.layers, s.arm = d, prefix, org, layers, arm
        im = lambda n: np.asarray(Image.open(os.path.join(d, prefix + n + '.png')).convert('RGB')).astype(int)
        s.cu = {}; s.lab = {}; s.n = {}
        for L, suf in layers.items():
            a = im('-' + suf); s.cu[L] = (a.max(2) - a.min(2)) > 45
            if L in bridges: s._unbridge(L, bridges[L])
            for q in cut: 
                if q[0] == L: t = np.zeros(s.cu[L].shape, np.uint8); cv2.line(t, q[1], q[2], 1, 1); s.cu[L] &= t == 0
            if L in heal: s._heal(L, heal[L])
            if L in seeds: s._split(L, seeds[L])
            s.lab[L], s.n[L] = nd.label(s.cu[L])
        s.H, s.W = s.cu['F.Cu'].shape; s.comp = im('')
        g = lambda n: (lambda a: (a[..., 1] - a[..., 0]) > 45)(im('-' + n)) if os.path.exists(os.path.join(d, prefix + '-' + n + '.png')) else np.zeros((s.H, s.W), bool)
        s.vias = s.rings(g(vias)); s.th = s.rings(g(pads)) if pads else []
        for v in s.th: v['th'] = True
        s._nets(); s._g = s._gray(); s.cross = s._crosses()
    def _split(s, L, lines):
        a = s.cu[L]; m = np.zeros(a.shape, np.int32); near = np.zeros(a.shape, np.uint8)
        for q in lines[-1]: cv2.circle(m, q, 2, 1, -1)
        for i, q in enumerate(lines[:-1]): cv2.polylines(m, [np.int32(q)], False, i + 2, 1); cv2.polylines(near, [np.int32(q)], False, 1, 29)
        m[(near == 0) & a] = 1; d = cv2.distanceTransform(a.astype(np.uint8), cv2.DIST_L2, 5); d = np.minimum(d, 6)
        m[~a] = 0; w = _flood(d.astype(np.float32), m)
        g, n = nd.label(a); w[a & (nd.maximum(m, g, np.arange(n + 1))[g] == 0)] = 1   # Inseln ohne Saatpunkt bleiben, wie sie sind
        k = np.zeros(a.shape, np.uint8)
        for q in lines[:-1]: cv2.polylines(k, [np.int32(q)], False, 1, 1, cv2.LINE_4)   # Mittellinie lückenlos
        s.cu[L] = a & ((w > 0) | (k > 0))
    def _heal(s, L, D):
        W = ~s.cu[L]; k = np.ones((3, 3), np.uint8); fat = cv2.morphologyEx(W.astype(np.uint8), cv2.MORPH_OPEN, k) > 0; n8 = nd.convolve(W.astype(int), k, mode='constant') - 1
        E = np.argwhere(W & ~fat & (n8 <= 1)); wide = np.argwhere(W & ~nd.binary_erosion(W)); t = np.zeros(W.shape, np.uint8)
        from scipy.spatial import cKDTree
        T = cKDTree(wide)
        for y, x in E:                                  # Spaltende: in gerader Fortsetzung zum nächsten Spaltpunkt; Einzelpunkt: nach beiden Seiten
            q = W[max(0, y - 1):y + 2, max(0, x - 1):x + 2].copy(); d = None
            if n8[y, x] == 1: j = np.argwhere(q); j = j + (max(0, y - 1), max(0, x - 1)); j = j[(j != (y, x)).any(1)][0]; d = np.array((y - j[0], x - j[1]))
            c = sorted((np.hypot(*(wide[j] - (y, x))), j) for j in T.query_ball_point((y, x), D)); c = [q for q in c if q[0] > 1.5]
            for _ in range(2 if d is None else 1):
                q = next((wide[j] for r, j in c if d is None or (wide[j] - (y, x)) @ d > .5 * r * np.hypot(*d)), None)
                if q is None: break
                cv2.line(t, (int(x), int(y)), (int(q[1]), int(q[0])), 1, 1); d = np.array((y, x)) - q
        s.cu[L] &= t == 0
    def _unbridge(s, L, mx):
        a = s.cu[L]; o = cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0; lab, n = nd.label(a & ~o)
        k = nd.sum_labels(np.ones_like(lab), lab, np.arange(n + 1)) <= mx; k[0] = False; s.cu[L] = a & ~k[lab]
    def mm(s, x, y): return round((x - s.org[0]) / PPM, 3), round((y - s.org[1]) / PPM, 3)
    def px(s, x, y): return x * PPM + s.org[0], y * PPM + s.org[1]
    def rings(s, m):
        """Ringe -> Mitte, Außenmaß, Bohrung; aneinanderstoßende Vias werden am Lochraster getrennt"""
        f = nd.binary_fill_holes(m); lab, n = nd.label(f); out = []
        for i, sl in enumerate(nd.find_objects(lab), 1):
            r = lab[sl] == i; h, w = r.shape; y0, x0 = sl[0].start, sl[1].start
            if r.sum() < 9: continue
            hol, k = nd.label(r & ~m[sl])
            if k > 1:                                   # mehrere Löcher = mehrere Vias
                for hs in nd.find_objects(hol):
                    cy, cx = (hs[0].start + hs[0].stop) / 2, (hs[1].start + hs[1].stop) / 2; dr = max(hs[0].stop - hs[0].start, hs[1].stop - hs[1].start)
                    e = 0; Y, X = int(cy), int(cx)
                    while Y - e >= 0 and r[Y - e, X] and X - e >= 0 and r[Y, X - e] and X + e < w and r[Y, X + e] and Y + e < h and r[Y + e, X]: e += 1
                    out.append(dict(px=(x0 + cx - .5, y0 + cy - .5), w=2 * e - 1, h=2 * e - 1, dr=dr))
                continue
            dr = max(hol.nonzero()[0].ptp() if 0 else (np.ptp(q) + 1 for q in hol.nonzero())) if k else 0
            if k == 0 and max(w, h) > 1.6 * min(w, h) or max(w, h) > 1.6 * min(w, h) and dr < 4:
                q = min(w, h); nx, ny = max(1, round(w / q)), max(1, round(h / q))
                for a in range(nx):
                    for b in range(ny): out.append(dict(px=(x0 + (a + .5) * w / nx - .5, y0 + (b + .5) * h / ny - .5), w=q, h=q, dr=dr))
                continue
            out.append(dict(px=(x0 + w / 2 - .5, y0 + h / 2 - .5), w=w, h=h, dr=dr))
        for o in out: o['x'], o['y'] = s.mm(*o['px']); o['sq'] = bool(m[int(o['px'][1] - o['h'] / 2 + 1.5), int(o['px'][0] - o['w'] / 2 + 1.5)])
        return out
    def _nets(s):
        P = {}
        def fi(a):
            P.setdefault(a, a)
            while P[a] != a: P[a] = P[P[a]]; a = P[a]
            return a
        for k, v in enumerate(s.vias + s.th):
            x, y = int(round(v['px'][0])), int(round(v['px'][1])); v['on'] = {}
            for L in s.lab:
                c = s.at(L, x, y)
                if c: v['on'][L] = c; P[fi((L, c))] = fi(('v', k))
            v['key'] = ('v', k)
        s.find = fi
    def at(s, L, x, y, r=1):
        """Kupferinsel an der Stelle (px), sonst häufigste im Umkreis r"""
        x, y = int(round(x)), int(round(y))
        if not (0 <= y < s.H and 0 <= x < s.W): return 0
        if s.lab[L][y, x]: return int(s.lab[L][y, x])
        q = s.lab[L][max(0, y - r):y + r + 1, max(0, x - r):x + r + 1]; q = q[q > 0]
        return int(np.bincount(q).argmax()) if q.size else 0
    def net(s, L, x, y):
        """Netzkennung am Punkt (mm)"""
        c = s.at(L, *s.px(x, y)); return s.find((L, c)) if c else None
    def _gray(s):
        a = s.comp; sp = a.max(2) - a.min(2); me = a.mean(2); return (sp < 50) & (me > 70) & (me < 175) | (a.max(2) < 62)
    def two(s, x, y):
        """zweipoliges Bauteil am Kreuz (px): größtes Paar grauer Lötstopp-Rahmen, symmetrisch zur Mitte -> [(cx, cy, w, h)] * 2 in px"""
        r = _two(s._g, x, y)
        return [((a + c) / 2, (b + d) / 2, c - a - 1, d - b - 1) for a, b, c, d in r.tolist()] if r[0, 2] else None
    def _crosses(s):
        """schwarze Kreuze = Bauteilursprung"""
        D = s.comp.max(2) < 62; out = []
        def run(y, x, dy, dx):
            n = 0
            while 0 <= y + dy * (n + 1) < s.H and 0 <= x + dx * (n + 1) < s.W and D[y + dy * (n + 1), x + dx * (n + 1)] and n < 40: n += 1
            return n
        ys, xs = np.nonzero(D)
        for y, x in zip(ys, xs):
            r = [run(y, x, *k) for k in ((-1, 0), (1, 0), (0, -1), (0, 1))]
            if min(r) >= s.arm and max(r) - min(r) <= 1 and not D[y - 1, x - 1] and not D[y + 1, x + 1] and not D[y - 1, x + 1] and not D[y + 1, x - 1]: out.append((int(x), int(y), max(r)))
        return out
