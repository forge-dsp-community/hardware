"""Originalkupfer -> Leiterbahnen und Flächen. Jede Kupferinsel des Originals wird einzeln nachgezogen:
   breite Teile werden Zonen, der Rest A* auf 0,05-mm-Raster im Korridor des Originals (45 Grad), mit harten Abständen zu fremden Pads, Vias, Bahnen und zur Kante."""
import heapq, math, collections, multiprocessing as mp
import numpy as np, cv2, numba
from scipy import ndimage as nd
import match
from fp import FPS
from rek import PPM
S = 20; TW = .1524
@numba.njit(cache=True)
def _astar(cost, sx, sy, goal):
    H, W = cost.shape; N = H * W * 9
    dist = np.full(N, 1e18, np.float32); prev = np.full(N, -1, np.int32)
    DX = (1, 1, 0, -1, -1, -1, 0, 1); DY = (0, 1, 1, 1, 0, -1, -1, -1); B = (0.0, 7.0, 30.0)
    q = [(np.float32(0), np.int64(0))]; q.pop()
    for i in range(len(sx)):
        k = (sy[i] * W + sx[i]) * 9 + 8; dist[k] = 0; heapq.heappush(q, (np.float32(0), np.int64(k)))
    while len(q):
        d, k = heapq.heappop(q)
        if d > dist[k]: continue
        c = k // 9; di = k % 9; y = c // W; x = c % W
        if goal[y, x]:
            out = [k]
            while prev[k] >= 0: k = np.int64(prev[k]); out.append(k)
            return out
        for n in range(8):
            bend = 0.0
            if di < 8:
                t = abs(n - di); t = min(t, 8 - t)
                if t > 2: continue
                bend = B[t]
            X = x + DX[n]; Y = y + DY[n]
            if X < 0 or Y < 0 or X >= W or Y >= H: continue
            co = cost[Y, X]
            if not co < 1e9: continue
            v = np.float32(d + co * (1.4142 if n % 2 else 1.0) + bend); K = (Y * W + X) * 9 + n
            if v < dist[K]: dist[K] = v; prev[K] = k; heapq.heappush(q, (v, np.int64(K)))
    return [np.int64(-1)]
def disk(mm): r = int(round(mm * S)); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
class O:                                                # Anschluss oder Hindernis; a = Drehung des Rechtecks
    __slots__ = 'net x y w h layers kind round drill a id sm cast ax ay'.split()       # ax, ay = Anschlusspunkt
    def __init__(s, net, x, y, w, h, layers, kind, rnd=False, drill=0, a=0, id=None, cast=False):
        s.net, s.x, s.y, s.w, s.h, s.layers, s.kind, s.round, s.drill, s.a, s.id = net, x, y, w, h, layers, kind, rnd, drill, a, id; s.cast, s.ax, s.ay = cast, x, y
        r = math.radians(a); s.sm = (abs(w * math.cos(r)) + abs(h * math.sin(r))) / 2, (abs(w * math.sin(r)) + abs(h * math.cos(r))) / 2
VIA = {9: (.65, .3), 10: (.7, .35), 11: (.75, .4), 12: (.85, .5), 13: (.95, .6), 14: (1.0, .6), 15: (1.1, .7), 16: (1.2, .8), 17: (1.3, .8)}
class Layout:
    def __init__(s, B, rek, I, size):
        """I: Netz auf der Originalplatine -> Name; size = (B, H) mm"""
        s.B, s.rek, s.I = B, rek, I; s.LAY = list(B.LAYERS); s.W, s.H = int(size[0] * S) + 1, int(size[1] * S) + 1; s.CL = getattr(B, 'CLEAR', .135)
        s.OB = []; s.VIAS = []; s.names = dict(I); G = lambda l: s.names.setdefault(l, 'N$%d' % (len(s.names) + 1))
        for p in B.PARTS:
            for q, x, y, w, h, r in match.pads(p):
                net = p['nets'].get(q['num']) or 'nc_%s_%s' % (p['ref'], q['num']); lay = s.LAY if q['kind'] in ('tht', 'npth') else ({'smdF': 'F.Cu', 'smdB': 'B.Cu'}.get(q['kind'], match.side(p)),)
                if p['nets'].get(q['num']) is None and q['kind'] != 'npth':
                    l = rek.net(lay[0], x, y) if q['kind'] != 'tht' else next((rek.find(v['key']) for v in rek.th if math.hypot(v['x'] - x, v['y'] - y) < .3), None)
                    if l is not None and l not in s.names: s.names[l] = net
                d = q['drill']; d = min(d) if isinstance(d, (tuple, list)) else d
                s.OB.append(O(None if q['kind'] == 'npth' else net, x, y, w, h, lay, 'npth' if q['kind'] == 'npth' else 'pad', q['shape'] == 'circle', d, r % 180, (p['ref'], q['num']), bool(q.get('cast'))))
        th = [(o.x, o.y, o.w, o.h) for o in s.OB if o.drill]
        for v in rek.vias + rek.th:
            if any(abs(v['x'] - a) < max(.35, w / 2 - .2) and abs(v['y'] - b) < max(.35, h / 2 - .2) for a, b, w, h in th): continue
            if v.get('th'): print('Durchsteckpad ohne Bauteil', v['x'], v['y'])
            n = s.names.get(rek.find(v['key'])) or G(rek.find(v['key'])); d, dr = getattr(B, 'VIA', VIA).get(v['w'], (round(v['w'] / PPM - .1, 2), max(.3, round(v['dr'] / PPM, 1))))
            x, y = v['x'], v['y']
            s.VIAS.append(dict(x=x, y=y, dia=d, drill=dr, net=n)); s.OB.append(O(n, x, y, d, d, s.LAY, 'via', True, dr))
        for i, a in enumerate(s.VIAS):                  # Bohrungen mindestens 0,22 mm auseinander
            for c in s.VIAS[:i]:
                while math.hypot(a['x'] - c['x'], a['y'] - c['y']) - (a['drill'] + c['drill']) / 2 < .22 and max(a['drill'], c['drill']) > .3: v = a if a['drill'] > c['drill'] else c; v['drill'] = round(v['drill'] - .05, 2)
        s.edge = s._edge(); s.YY, s.XX = np.mgrid[0:s.H, 0:s.W].astype(np.float32) / S
        for o in s.OB:                                  # Pads auf der Kante: innen anschließen
            if o.cast:
                sl, m = s.shape(o, -.12, (0, s.H, 0, s.W)); m = m & (s.edge[sl] > getattr(B, 'EDGE', .22) + TW / 2 + .03)
                if m.any(): d = np.hypot(s.XX[sl] - o.x, s.YY[sl] - o.y); d[~m] = 9; i = np.unravel_index(d.argmin(), d.shape); o.ax, o.ay = float(s.XX[sl][i]), float(s.YY[sl][i])
        s.lab, s.net = {}, {}
        for L in s.LAY:
            M = np.float32([[S / PPM, 0, -rek.org[0] * S / PPM], [0, S / PPM, -rek.org[1] * S / PPM]])
            # jede Insel einzeln vergrößern würde lange dauern: Netzbild mit nächstem Nachbarn, Kanten mit linearer Maske glätten
            near = cv2.warpAffine(rek.lab[L].astype(np.float32), M, (s.W, s.H), flags=cv2.INTER_NEAREST).astype(np.int32)
            soft = cv2.warpAffine(rek.cu[L].astype(np.float32), M, (s.W, s.H), flags=cv2.INTER_LINEAR) > .5
            i = nd.distance_transform_edt(near == 0, return_distances=False, return_indices=True); s.lab[L] = np.where(soft, near[tuple(i)], 0)
            s.net[L] = {c: s.names.get(rek.find((L, c))) or G(rek.find((L, c))) for c in range(1, rek.n[L] + 1)}
    def _edge(s):
        """Abstand zur Platinenkante"""
        m = np.zeros((s.H, s.W), np.uint8)
        for k, r in enumerate(s.B.OUTLINE): cv2.fillPoly(m, [np.round(np.array(flat(r)) * S * 16).astype(np.int32)], 0 if k else 1, shift=4)
        m = np.pad(m, 1); return cv2.distanceTransform(m, cv2.DIST_L2, 5)[1:-1, 1:-1] / S
    def shape(s, o, g, w):
        """Bereich mit Abstand < g zum Objekt im Fenster w=(y0,y1,x0,x1)"""
        y0, y1 = max(w[0], int((o.y - o.sm[1] - g) * S) - 1), min(w[1], int((o.y + o.sm[1] + g) * S) + 2); x0, x1 = max(w[2], int((o.x - o.sm[0] - g) * S) - 1), min(w[3], int((o.x + o.sm[0] + g) * S) + 2)
        if y0 >= y1 or x0 >= x1: return None
        X, Y = s.XX[y0:y1, x0:x1] - o.x, s.YY[y0:y1, x0:x1] - o.y
        if o.round: m = np.hypot(X, Y) < o.w / 2 + g
        else:
            if o.a: r = math.radians(o.a); X, Y = X * math.cos(r) - Y * math.sin(r), X * math.sin(r) + Y * math.cos(r)
            m = np.hypot(np.maximum(abs(X) - o.w / 2, 0), np.maximum(abs(Y) - o.h / 2, 0)) < g
        return (slice(y0 - w[0], y1 - w[0]), slice(x0 - w[2], x1 - w[2])), m
    def run(s, lagen=(), alt=None, workers=4):
        """lagen: nur diese neu rechnen, die übrigen aus alt übernehmen"""
        global _S
        _S = s
        with mp.get_context('fork').Pool(workers) as p: res = p.map(_layer, [L for L in s.LAY if not lagen or L in lagen])
        T, Z = [[q for q in alt[k] if lagen and q['layer'] not in lagen] if alt else [] for k in ('tracks', 'zones')]
        for L, t, z, bad in res:
            T += t; Z += z; print(' ', L, 'Bahnen', len(t), 'Flächen', len(z), 'offen', len(bad))
            for b in bad: print('     !!', b)
        return dict(vias=s.VIAS, tracks=T, zones=Z)
    def layer(s, L):
        lab = s.lab[L]; obs = [o for o in s.OB if L in o.layers]; jobs = []; zones = []; big = getattr(s.B, 'ZONE_MIN', 1.05)
        for c, sl in enumerate(nd.find_objects(lab), 1):
            if sl is None: continue
            n = s.net[L][c]; w = (max(0, sl[0].start - 24), min(s.H, sl[0].stop + 24), max(0, sl[1].start - 24), min(s.W, sl[1].stop + 24))
            m = (lab[w[0]:w[1], w[2]:w[3]] == c).astype(np.uint8)
            near = [o for o in obs if o.net == n and w[0] <= o.y * S <= w[1] and w[2] <= o.x * S <= w[3]]
            pa = np.zeros_like(m); term = []
            for o in near:
                q = s.shape(o, .12, w)
                if q is None: continue
                if o.kind == 'pad': pa[q[0]] |= q[1].astype(np.uint8)
                y, x = int(round(o.y * S)) - w[0], int(round(o.x * S)) - w[2]; r = 4 if o.kind == 'via' else 6
                if 0 <= y < m.shape[0] and 0 <= x < m.shape[1] and m[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].any(): term.append(o)
            # Flächen: Stellen breiter als big, die nicht nur aus dem eigenen Pad bestehen, samt angrenzendem Kupfer ab 0,6 mm Breite
            core = cv2.erode(m, disk(big / 2)) & (1 - pa); zm = np.zeros_like(m)
            if core.any():
                op = cv2.morphologyEx(m, cv2.MORPH_OPEN, disk(.15 if n in getattr(s.B, 'PLANES', ()) else .3)); ol, k = nd.label(op)
                for i in np.unique(ol[core > 0]):
                    if i: r = ol == i; zm |= r.astype(np.uint8) if (r & (pa == 0)).sum() / S / S > .8 else 0
            if zm.any():
                z = cv2.dilate(cv2.morphologyEx(zm, cv2.MORPH_CLOSE, disk(.6)), disk(.05)); other = lab[w[0]:w[1], w[2]:w[3]]; zz = np.zeros_like(m)
                cs, hi = cv2.findContours(z, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); g = []
                for i, q in enumerate(cs):
                    if hi[0][i][3] >= 0 or cv2.contourArea(q) / S / S < .4: continue
                    a = cv2.approxPolyDP(q, 1.4, True)[:, 0, :]
                    if len(a) < 3: continue
                    t = np.zeros_like(m); cv2.fillPoly(t, [a.astype(np.int32)], 1); hol = []; k = hi[0][i][2]
                    while k >= 0:                       # Aussparungen im Original (über 1 mm²) auch hier freihalten
                        e = cv2.approxPolyDP(cs[k], 1.4, True)[:, 0, :]
                        if cv2.contourArea(cs[k]) / S / S > 1 and len(e) > 2: hol.append([[round((x + w[2]) / S, 3), round((y + w[0]) / S, 3)] for x, y in e.tolist()]); u = np.zeros_like(m); cv2.fillPoly(u, [e.astype(np.int32)], 1); cv2.polylines(u, [e.astype(np.int32)], True, 0); t &= 1 - u
                        k = hi[0][k][0]
                    zz |= t
                    zones.append(dict(layer=L, net=n, pts=[[round((x + w[2]) / S, 3), round((y + w[0]) / S, 3)] for x, y in a.tolist()], holes=hol, area=cv2.contourArea(q) / S / S))
                zm = zz & m if not getattr(s.B, 'ZFULL', 0) else zz
            jobs.append(dict(L=L, n=n, c=c, w=w, m=m, zm=zm, term=term))
        ROUT = []; bad = []
        def obst(j, wd):
            w = j['w']; g = s.CL + wd / 2; b = s.edge[w[0]:w[1], w[2]:w[3]] < getattr(s.B, 'EDGE', .22) + wd / 2 - .001
            for o in obs:
                if o.net == j['n'] and o.kind != 'npth': continue
                q = s.shape(o, g + (.07 if o.kind == 'npth' else 0), w)
                if q is not None: b[q[0]] |= q[1]
            for n2, w2, a, c in ROUT:
                if n2 == j['n']: continue
                e = w2 / 2 + g; x0, x1 = max(w[2], int((min(a[0], c[0]) - e) * S)), min(w[3], int((max(a[0], c[0]) + e) * S) + 2); y0, y1 = max(w[0], int((min(a[1], c[1]) - e) * S)), min(w[1], int((max(a[1], c[1]) + e) * S) + 2)
                if x0 < x1 and y0 < y1: b[y0 - w[0]:y1 - w[0], x0 - w[2]:x1 - w[2]] |= _sd(s.XX[y0:y1, x0:x1], s.YY[y0:y1, x0:x1], a, c) < e - 1e-6
            return b
        def route(j, relax=0):
            w, m, zm = j['w'], j['m'], j['zm']; h, wd_ = m.shape; groups = []
            pt = lambda o: (min(max(int(round(o.ax * S)) - w[2], 0), wd_ - 1), min(max(int(round(o.ay * S)) - w[0], 0), h - 1))
            zl, k = nd.label(zm); touch = set()
            for o in j['term']:
                x, y = pt(o); q = s.shape(o, 0, w)
                if zm.any() and (zm[y, x] or q and q[1].any() and zm[q[0]][q[1]].mean() > .5): continue
                g = next((g for g in groups if any(isinstance(p, O) and ((o.id and p.id == o.id) or L_touch(o, p)) for p in g)), None)
                g.append(o) if g else groups.append([o])
            if j['n'] in getattr(s.B, 'PLANES', ()) and k: groups.insert(0, [zl > 0])   # Flächen hängen über Vias an der Innenlage zusammen
            else: groups += [[zl == i] for i in range(1, k + 1)]
            if len(groups) < 2: return True
            corr = cv2.dilate(m, disk((.2, .35, 1.2)[relax])) > 0; dt = cv2.distanceTransform(m, cv2.DIST_L2, 5) / S
            def gm(g):
                z = np.zeros((h, wd_), bool)
                for o in g:
                    if isinstance(o, O): x, y = pt(o); z[y, x] = True
                    else: e = cv2.erode(o.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; z |= e if e.any() else o
                return z
            tree = groups.pop(0); pts = np.zeros((h, wd_), bool); good = True; OBC = {}
            b = obst(j, TW); base = np.where(m > 0, 1 + 3 * np.clip(.1 - dt, 0, .1) / .1, 6.0); base = np.where(corr & ~b, base, np.inf)
            while groups:
                own = [gm(g) for g in groups]; goal = np.any(own, 0); st = gm(tree) | pts; cost = base.copy(); u = st | goal; cost[u & ~b] = np.minimum(cost[u & ~b], 1.0)
                ys, xs = np.nonzero(st); p = _path(cost, xs, ys, goal)
                if p is None:
                    good = False
                    if relax < 2: return False
                    bad.append((L, j['n'], [name(o) for o in tree][:3], [[name(o) for o in g][:2] for g in groups][:3])); tree = groups.pop(0); continue
                i = next(i for i, z in enumerate(own) if z[p[-1][1], p[-1][0]]); tree = tree + groups.pop(i); q = _simp(p)
                mid = p[len(p) // 5: max(len(p) * 4 // 5, 1)] or p; v = [2 * dt[y, x] for x, y in mid if m[y, x]]; ww = np.percentile(v, 40) if v else TW
                WS = (1.0, .8, .6, .5, .4, .3, .254, .2, TW); W_ = next((c for c in WS if ww >= c + .04), TW)
                for a, c in zip(q, q[1:]):              # so breit wie das Original, wo der Abstand reicht
                    N = max(abs(a[0] - c[0]), abs(a[1] - c[1])); wd = W_
                    while wd > TW:
                        bb = OBC.setdefault(wd, None)
                        if bb is None: bb = OBC[wd] = obst(j, wd)
                        if not any(bb[a[1] + round((c[1] - a[1]) * i / N), a[0] + round((c[0] - a[0]) * i / N)] for i in range(N + 1)): break
                        wd = WS[WS.index(wd) + 1]
                    ROUT.append((j['n'], wd, ((a[0] + w[2]) / S, (a[1] + w[0]) / S), ((c[0] + w[2]) / S, (c[1] + w[0]) / S)))
                for x, y in p: pts[y, x] = True
            return good
        name = lambda o: '%s@%.1f,%.1f' % (o.id and '.'.join(o.id) or 'Via', o.x, o.y) if isinstance(o, O) else 'Fläche'
        L_touch = lambda a, b: a.kind == 'pad' and b.kind == 'via' and abs(a.x - b.x) < a.sm[0] and abs(a.y - b.y) < a.sm[1] or b.kind == 'pad' and a.kind == 'via' and abs(a.x - b.x) < b.sm[0] and abs(a.y - b.y) < b.sm[1]
        js = sorted((j for j in jobs if j['term']), key=lambda j: (j['zm'].any(), len(j['term']), j['m'].sum()))
        for it in range(getattr(s.B, 'ITER', {}).get(L, 4)):
            ROUT.clear(); again = [j for j in js if not route(j)]
            if not again: break
            js = again + [j for j in js if not any(j is a for a in again)]
        for j in again:
            n = len(ROUT)
            if not route(j, 1): del ROUT[n:]; route(j, 2)
        def snap(n, a):
            for o in obs:
                if o.net == n and abs(o.ax - a[0]) < .04 and abs(o.ay - a[1]) < .04: return (round(o.ax, 3), round(o.ay, 3))
            return (round(a[0], 3), round(a[1], 3))
        T = []
        for n, wd, a, c in ROUT:
            A, C = snap(n, a), snap(n, c); a, c = [round(v, 3) for v in a], [round(v, 3) for v in c]
            if math.hypot(a[0] - c[0], a[1] - c[1]) < 1.5: a, c = A, C      # lange Stücke nicht schräg ziehen, sondern im Pad anstückeln
            for u, v in ((A, a), (c, C)):
                if tuple(u) != tuple(v): T.append(dict(layer=L, net=n, w=wd, a=u, b=v))
            if a != c: T.append(dict(layer=L, net=n, w=wd, a=a, b=c))
        return L, T, zones, bad
def _layer(L): return _S.layer(L)
def _sd(X, Y, a, b):
    ax, ay, bx, by = *a, *b; L2 = (bx - ax) ** 2 + (by - ay) ** 2; t = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / L2, 0, 1) if L2 else 0
    return np.hypot(X - ax - t * (bx - ax), Y - ay - t * (by - ay))
def _path(cost, xs, ys, goal):
    if not goal.any() or not len(xs): return None
    f = cost < 1e9
    if not (goal & f).any(): return None
    Y, X = np.nonzero(f); y0, y1, x0, x1 = Y.min(), Y.max() + 1, X.min(), X.max() + 1; k = (xs >= x0) & (xs < x1) & (ys >= y0) & (ys < y1)
    if not k.any(): return None
    r = _astar(cost[y0:y1, x0:x1].astype(np.float32), xs[k] - x0, ys[k] - y0, (goal & f)[y0:y1, x0:x1].copy())
    if r[0] < 0: return None
    w = x1 - x0; out = []
    for k in r[::-1]:
        c = (int(k // 9 % w + x0), int(k // 9 // w + y0))
        if not out or out[-1] != c: out.append(c)
    return out
def _simp(p):
    out = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        if (b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1]): out.append(b)
    return out + [p[-1]]
def flat(ring):
    """Umriss: Punkte (x, y) oder Bögen ('arc', Mitte-Punkt, Ende) -> Polygonzug"""
    out = []
    for q in ring:
        if q[0] != 'arc': out.append(q); continue
        a, m, c = out[-1], q[1], q[2]; d = 2 * (a[0] * (m[1] - c[1]) + m[0] * (c[1] - a[1]) + c[0] * (a[1] - m[1])); A, M_, C_ = (p[0] ** 2 + p[1] ** 2 for p in (a, m, c))
        ox, oy = (A * (m[1] - c[1]) + M_ * (c[1] - a[1]) + C_ * (a[1] - m[1])) / d, (A * (c[0] - m[0]) + M_ * (a[0] - c[0]) + C_ * (m[0] - a[0])) / d; R = math.hypot(a[0] - ox, a[1] - oy)
        t0, t1, t2 = (math.atan2(p[1] - oy, p[0] - ox) for p in (a, m, c)); dm, de = (t1 - t0) % (2 * math.pi), (t2 - t0) % (2 * math.pi); de = de if dm < de else de - 2 * math.pi
        out += [(ox + R * math.cos(t0 + de * i / 24), oy + R * math.sin(t0 + de * i / 24)) for i in range(1, 25)]
    return out
