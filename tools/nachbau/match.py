"""Ordnet die Bauteile des Schaltplans den Plätzen auf der Originalplatine zu und prüft jedes Pad gegen das Originalkupfer.
   Teil: dict(ref, value, fp, side, nets={pin: netz oder None}, mpn, at=(x_mm, y_mm, drehung) oder None)
   Zweipolige Teile ohne 'at' werden über die Netze gefunden, die übrigen werden vorgegeben."""
import math, sys
from fp import FPS
PPM = 300 / 25.4
def tr(x, y, rot, mir):
    """Footprint -> Platine wie KiCad: Unterseite an der x-Achse gespiegelt, dann gegen den Uhrzeigersinn gedreht"""
    if mir: y = -y
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); return c * x + s * y, -s * x + c * y
def pads(p):
    x, y, r = p['at']
    for q in FPS[p['fp']]['pads']:
        a, b = tr(q['x'], q['y'], r, p['side'] == 'B'); w, h = q['w'], q['h']
        yield q, round(x + a, 4), round(y + b, 4), w, h, r + q.get('a', 0)
def side(p): return 'B.Cu' if p['side'] == 'B' else 'F.Cu'
def original(parts):
    """Teile, wie sie auf der Originalplatine liegen: ohne die mit eigenem Platz (neu=(x, y, Drehung) in mm), Netze mit orig={Pad: Netz} auf dem alten Stand"""
    for p in parts:
        if 'neu' in p: p['at'] = p['neu']
    return [dict(p, nets={**p['nets'], **p.get('orig', {})}) for p in parts if 'neu' not in p]
def solve(rek, parts, crosses=None, classes=None, verbose=True, skip=(), tol=.2, extra=(), near=None):
    M, I = {}, {}; bad = []
    def put(M, I, n, l, why=''):
        if n is None or l is None: return n is None
        if M.get(n, l) != l or I.get(l, n) != n: bad.append((why, n, M.get(n), l, I.get(l))); return False
        M[n] = l; I[l] = n; return True
    def look(p, q, x, y):
        L = {'smdF': 'F.Cu', 'smdB': 'B.Cu'}.get(q['kind'], side(p))
        if q['kind'] == 'tht': return next((rek.find(v['key']) for v in rek.th + rek.vias if math.hypot(v['x'] - x, v['y'] - y) < .3), None) or rek.net(L, x, y)
        return rek.net(L, x, y)
    # Drehung None: die Lage nehmen, bei der Pins mit gleichem Netz auf einer Insel liegen und verschiedene getrennt sind
    for p in parts:
        if p.get('at') and p['at'][2] is None:
            sc = []
            for r in getattr(p.get('rots'), '__iter__', lambda: iter((0, 90, 180, 270)))():
                p['at'] = (p['at'][0], p['at'][1], r); a = {}; b = {}; e = 0
                for q, x, y, *_ in pads(p):
                    if not q['num']: continue
                    n = p['nets'].get(q['num']); l = look(p, q, x, y)
                    if n is None: n = ('nc', q['num'])
                    if l is None: e += 1; continue
                    e += (a.setdefault(n, l) != l) + (b.setdefault(l, n) != n) + (M.get(n, l) != l)
                sc.append((e, r))
            e, r = min(sc); p['at'] = (*p['at'][:2], r); print('Drehung', p['ref'], r, 'Abweichungen je Lage', sorted(sc)) if e or sorted(sc)[1][0] == 0 else None
            for q, x, y, *_ in pads(p):                 # Netze gleich merken
                n = p['nets'].get(q['num']); l = look(p, q, x, y)
                if n and l and e == 0: M.setdefault(n, l); I.setdefault(l, n)
    for p in parts:
        if p.get('at'):
            for q, x, y, w, h, r in pads(p):
                if q['num'] == '' : continue
                L = {'smdF': 'F.Cu', 'smdB': 'B.Cu'}.get(q['kind'], side(p)); n = p['nets'].get(q['num'])
                if q['kind'] == 'tht':
                    l = next((rek.find(v['key']) for v in rek.th + rek.vias if math.hypot(v['x'] - x, v['y'] - y) < .3), None) or rek.net(L, x, y)
                else: l = rek.net(L, x, y)
                if l is None and n is not None: bad.append((p['ref'] + '.' + q['num'], n, 'kein Kupfer', x, y))
                elif n is None:
                    if l in I: bad.append((p['ref'] + '.' + q['num'], None, 'offen im Schaltplan, Kupfer aber', I[l]))
                else: put(M, I, n, l, p['ref'] + '.' + q['num'])
    cand = []
    for i, c in enumerate(rek.cross if crosses is None else crosses):
        if i in skip: continue
        t = rek.two(*c[:2])
        if not t: continue
        (x0, y0, w0, h0), (x1, y1, w1, h1) = t; P = [rek.mm(x0, y0), rek.mm(x1, y1)]; pit = math.hypot(x1 - x0, y1 - y0) / PPM
        if any(math.hypot(p['at'][0] - (P[0][0] + P[1][0]) / 2, p['at'][1] - (P[0][1] + P[1][1]) / 2) < .4 for p in parts if p.get('at')): continue
        ver = abs(y1 - y0) > abs(x1 - x0); w, h = ((h0, w0) if ver else (w0, h0)); mid = rek.mm(*c[:2])
        cand.append(dict(P=P, pit=pit, w=w / PPM, h=h / PPM, ver=ver, i=i, px=c[:2], mid=mid, side='F', net=[rek.net('F.Cu', *q) for q in P]))
    for px0, px1, sd in extra:                            # von Hand gemessene Padpaare (px): ((x, y), (x, y), Seite)
        P = [rek.mm(*px0), rek.mm(*px1)]; d = math.hypot(px1[0] - px0[0], px1[1] - px0[1]) / PPM
        cand.append(dict(P=P, pit=d, w=None, h=None, i=None, px=px0, mid=((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2), side=sd, net=[rek.net('F.Cu' if sd == 'F' else 'B.Cu', *q) for q in P]))
    def fits(p, c):
        a = FPS[p['fp']]['pads']; pt = abs(a[1]['x'] - a[0]['x']); return p['side'] == c['side'] and abs(pt - c['pit']) < tol and (c['h'] is None or abs(a[0]['h'] - c['h']) < .45 and abs(a[0]['w'] - c['w']) < .5)
    todo = [p for p in parts if not p.get('at')]
    def opts(p, M, I, free):
        o = {}
        for k in free:
            c = cand[k]
            if not fits(p, c): continue
            for f in ((0, 1), (1, 0)):
                a = [(p['nets']['1'], c['net'][f[0]]), (p['nets']['2'], c['net'][f[1]])]
                if all(l is not None and M.get(n, l) == l and I.get(l, n) == n for n, l in a) and (a[0][0] == a[1][0]) == (a[0][1] == a[1][1]): o.setdefault(tuple(sorted(a, key=str)), []).append((k, f))
        return o
    best = [None, -1]; nodes = [0]
    def go(M, I, free, todo, res):
        M, I, free, todo, res = dict(M), dict(I), set(free), list(todo), dict(res); nodes[0] += 1
        while todo:
            O = [(p, opts(p, M, I, free)) for p in todo]
            if len(res) > best[1]: best[0], best[1], best[2:] = (M, I, free, res), len(res), [[(p['ref'], p['nets']) for p, o in O if not o]]
            if any(not o for _, o in O): return None
            one = [(p, o) for p, o in O if len(o) == 1]
            if one:
                p, o = min(one, key=lambda t: len(next(iter(t[1].values()))))
            else:
                p, o = min(O, key=lambda t: len(t[1]))
                if nodes[0] > 3000: return None
                for a, ks in o.items():
                    k, f = ks[0]; M2, I2 = dict(M), dict(I)
                    for n, l in a: M2[n] = l; I2[l] = n
                    r = go(M2, I2, free - {k}, [q for q in todo if q is not p], {**res, p['ref']: (k, f)})
                    if r: return r
                return None
            a, ks = next(iter(o.items())); k, f = ks[0]
            for n, l in a: M[n] = l; I[l] = n
            free.discard(k); todo = [q for q in todo if q is not p]; res[p['ref']] = (k, f)
        return M, I, free, res
    r = go(M, I, range(len(cand)), todo, {}); ok = bool(r)
    if not r: r = best[0] or (M, I, set(range(len(cand))), {})
    M, I, free, res = r
    for p in parts:
        if p['ref'] in res:
            k, f = res[p['ref']]; c = cand[k]; a, b = c['P'][f[0]], c['P'][f[1]]
            ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0])); p['at'] = (*c['mid'], round(ang / 90) % 4 * 90)
    if near:                                              # austauschbare Teile (gleiches Gehäuse, gleiche Netze) dem genannten Baustein zuordnen, zu dem sie im Schaltplan gehören
        G = {}; pos = {p['ref']: p['at'] for p in parts if p.get('at')}
        for p in parts:
            if p['ref'] in res: G.setdefault((p['fp'], p['side'], p['nets']['1'], p['nets']['2']), []).append(p)
        for g in G.values():
            if len(g) < 2: continue
            from scipy.optimize import linear_sum_assignment
            A = [p['at'] for p in g]; W = [[math.hypot(a[0] - pos[near[p['ref']]][0], a[1] - pos[near[p['ref']]][1]) + .01 * abs(i - j) if p['ref'] in near else 0 for j, a in enumerate(A)] for i, p in enumerate(g)]
            for i, j in zip(*linear_sum_assignment(W)): g[i]['at'] = A[j]
    if verbose:
        print('Zuordnung', 'vollständig' if ok else 'UNVOLLSTÄNDIG', '%d/%d' % (len(res), len(res) + sum(not p.get('at') for p in parts)), 'freie Plätze', [(cand[k]['px'], round(cand[k]['pit'], 2), [I.get(n, n) for n in cand[k]['net']]) for k in free], 'Konflikte', len(bad), 'Knoten', nodes[0])
        for b in bad: print('  !!', b)
        if not ok: print('  ohne Platz:', best[2] if len(best) > 2 else '')
    return ok and not bad, M, I
