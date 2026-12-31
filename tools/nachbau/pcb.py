#!/usr/bin/env python3
"""board.py + layout.json -> KiCad-Platine (läuft im KiCad-Python). Aufruf: pcb.py <Projektordner>"""
import sys, os, json, math, uuid
D = os.path.abspath(sys.argv[1]); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), D + '/tools']
import pcbnew as pn, board as B, match
from fp import FPS
from pcbnew import VECTOR2I, FromMM as mm
NAME, LIB, off = B.NAME, B.LIB, 100.0; uid = lambda s: str(uuid.uuid5(uuid.uuid5(uuid.NAMESPACE_URL, 'forge-nachbau/' + NAME), s))
J = json.load(open(D + '/tools/layout.json')); LN = {'F.Cu': pn.F_Cu, 'In1.Cu': pn.In1_Cu, 'In2.Cu': pn.In2_Cu, 'B.Cu': pn.B_Cu}
getattr(B, 'aenderung', lambda J: None)(J)                 # bewusste Abweichungen vom Originalkupfer
P = lambda x, y: VECTOR2I(mm(round(off + x, 4)), mm(round(off + y, 4)))
f = D + '/' + NAME + '.kicad_pcb'
if os.path.exists(f): os.remove(f)
b = pn.NewBoard(f); b.SetCopperLayerCount(len(B.LAYERS)); s = b.GetDesignSettings(); CLR = getattr(B, 'DRC_CLEAR', .127)
s.m_MinClearance = mm(CLR); s.m_TrackMinWidth = mm(.15); s.m_ViasMinSize = mm(.5); s.m_ViasMinAnnularWidth = mm(.125); s.m_MinThroughDrill = mm(.25)
s.m_CopperEdgeClearance = mm(.2); s.m_HoleClearance = mm(.2); s.m_HoleToHoleMin = mm(.2); s.m_MinResolvedSpokes = 1; s.m_SolderMaskMinWidth = 0; s.m_SolderMaskExpansion = mm(.05)
s.m_MinSilkTextHeight = mm(.5); s.m_MinSilkTextThickness = mm(.08); s.m_TentViasFront = s.m_TentViasBack = True
nc = b.GetAllNetClasses()['Default']; nc.SetClearance(mm(CLR)); nc.SetTrackWidth(mm(.1524)); nc.SetViaDiameter(mm(.65)); nc.SetViaDrill(mm(.3))
t = b.GetTitleBlock(); t.SetTitle(B.TITLE); t.SetRevision(B.REV); t.SetComment(0, 'Original: Mark Duprau, CC BY-NC-SA 4.0'); b.SetTitleBlock(t)
NET = {}; SOLID = set(getattr(B, 'SOLID', ()))          # Pads mit weniger als zwei Wärmestegen: voll angebunden
def net(n):
    if n not in NET: NET[n] = pn.NETINFO_ITEM(b, n); b.Add(NET[n])
    return NET[n]
def seg(a, c):
    if math.hypot(a[0] - c[0], a[1] - c[1]) > 1e-6: g = pn.PCB_SHAPE(b, pn.SHAPE_T_SEGMENT); g.SetStart(P(*a)); g.SetEnd(P(*c)); g.SetLayer(pn.Edge_Cuts); g.SetWidth(mm(.05)); b.Add(g)
for ring in B.OUTLINE:
    at = ring[0]
    for q in ring[1:] + ring[:1]:
        if q[0] == 'arc': g = pn.PCB_SHAPE(b, pn.SHAPE_T_ARC); g.SetArcGeometry(P(*at), P(*q[1]), P(*q[2])); g.SetLayer(pn.Edge_Cuts); g.SetWidth(mm(.05)); b.Add(g); at = q[2]
        else: seg(at, q); at = q
SH = json.load(open(D + '/tools/.sheets.json')); FP = {}; NCN = getattr(B, 'NCNAME', {}); UN = {}
for p in B.PARTS:
    p['at'] = p.get('neu') or J['pos'][p['ref']]; p['sheet'] = SH[p['ref']][0]; fp = pn.FootprintLoad(D + '/' + LIB + '.pretty', p['fp']); fp.SetFPID(pn.LIB_ID(LIB, p['fp'])); x, y, r = p['at']
    b.Add(fp); fp.SetPosition(P(x, y))
    if p['side'] == 'B': fp.Flip(P(x, y), pn.FLIP_DIRECTION_TOP_BOTTOM)
    fp.SetOrientationDegrees(r); fp.SetReference(p['ref']); fp.SetValue(p['value']); fp.SetPath(pn.KIID_PATH(''.join('/' + uid(q) for q in ([p['sheet']] if p.get('sheet') else []) + ['sym' + p['ref']])))
    fp.SetSheetname('/' + (p.get('sheet') + '/' if p.get('sheet') else '')); fp.SetSheetfile((p.get('sheet') or NAME) + '.kicad_sch')
    fd = pn.PCB_FIELD(fp, pn.FIELD_T_USER, 'MPN'); fd.SetText(p['mpn']); fd.SetVisible(False); fd.SetLayer(pn.F_Fab if p['side'] == 'F' else pn.B_Fab); fp.Add(fd)
    if p.get('dnp'): fp.SetDNP(True); fp.SetExcludedFromBOM(True); fp.SetExcludedFromPosFiles(True); fp.Models().clear()
    FP[p['ref']] = fp; want = [(q['num'], x, y) for q, x, y, *_ in match.pads(p)]
    for pad in fp.Pads():
        k = pad.GetNumber()
        if not k: continue
        if p['ref'] + '.' + k in SOLID or p['fp'] in getattr(B, 'SOLIDFP', ()): pad.SetLocalZoneConnection(pn.ZONE_CONNECTION_FULL)
        n = p['nets'].get(k); UN['nc_%s_%s' % (p['ref'], k)] = 'unconnected-(%s-%s-Pad%s)' % (p['ref'], NCN.get((p['ref'], k)) or SH[p['ref']][1][k].replace('/', '{slash}'), k) if (p['ref'], k) in NCN or SH[p['ref']][1].get(k, '~') not in ('~', '', k) else 'unconnected-(%s-Pad%s)' % (p['ref'], k)
        pad.SetNet(net(n or UN['nc_%s_%s' % (p['ref'], k)])); q = pad.GetPosition()
        assert any(n == k and math.hypot(q.x / 1e6 - off - a, q.y / 1e6 - off - c) < .02 for n, a, c in want), (p['ref'], k)
nn = lambda n: UN.get(n, n)
for v in J['vias']:
    i = pn.PCB_VIA(b); i.SetPosition(P(v['x'], v['y'])); i.SetWidth(mm(v['dia'])); i.SetDrill(mm(v['drill'])); i.SetNet(net(nn(v['net']))); b.Add(i)
for q in J['tracks']: i = pn.PCB_TRACK(b); i.SetStart(P(*q['a'])); i.SetEnd(P(*q['b'])); i.SetWidth(mm(q['w'])); i.SetLayer(LN[q['layer']]); i.SetNet(net(nn(q['net']))); b.Add(i)
for pr, z in enumerate(sorted(J['zones'], key=lambda z: -z['area'])):
    i = pn.ZONE(b); i.SetLayer(LN[z['layer']]); i.SetNet(net(nn(z['net']))); i.SetAssignedPriority(pr); i.SetLocalClearance(mm(max(.15, CLR))); i.SetMinThickness(mm(.15))
    i.SetThermalReliefGap(mm(.15)); i.SetThermalReliefSpokeWidth(mm(.3)); i.SetPadConnection(pn.ZONE_CONNECTION_THERMAL); i.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_ALWAYS)
    if z['net'].startswith('N$'): i.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_NEVER)      # freies Kupfer des Originals
    i.SetZoneName('%s_%s_%d' % (z['net'], z['layer'].split('.')[0], pr)); o = i.Outline(); o.NewOutline()
    for x, y in z['pts']: o.Append(P(x, y))
    for h in z.get('holes', ()):
        o.NewHole()
        for x, y in h: o.Append(mm(round(off + x, 4)), mm(round(off + y, 4)), -1, o.HoleCount(0) - 1)
    b.Add(i)
b.BuildConnectivity()

# ---- Bestückungsdruck: Bezeichner auf freie Plätze, Beschriftung aus board.TEXTS
from layout_ring import inside
class Silk:
    def __init__(s, side):
        s.side, s.occ, s.body, s.strict = side, [], [], True; cu, si, cy = (pn.F_Cu, pn.F_SilkS, pn.F_CrtYd) if side == 'F' else (pn.B_Cu, pn.B_SilkS, pn.B_CrtYd); s.layer = si
        for r, fp in FP.items():
            for pad in fp.Pads():
                if pad.IsOnLayer(cu): s.add(s.occ, pad.GetBoundingBox(), .13)
            for g in fp.GraphicalItems():
                if g.GetLayer() == si: s.add(s.occ, g.GetBoundingBox(), .08)
            if fp.GetCourtyard(cy).OutlineCount(): s.add(s.body, fp.GetCourtyard(cy).BBox(), 0)
    def add(s, l, q, m): l.append((q.GetLeft() / 1e6 - off - m, q.GetTop() / 1e6 - off - m, q.GetRight() / 1e6 - off + m, q.GetBottom() / 1e6 - off + m))
    def free(s, x, y, w, h):
        a = (x - w / 2, y - h / 2, x + w / 2, y + h / 2); e = .25
        if any(a[0] < o[2] and a[2] > o[0] and a[1] < o[3] and a[3] > o[1] for o in s.occ): return False
        if s.strict and any(a[0] < o[2] and a[2] > o[0] and a[1] < o[3] and a[3] > o[1] for o in s.body): return False
        N = lambda u, v: [u - e + (v - u + 2 * e) * i / k for k in [2 * int((v - u) / 1.6 + 1)] for i in range(k + 1)]
        return all(inside(B.OUTLINE, X, Y) for X in N(a[0], a[2]) for Y in N(a[1], a[3]))
    def text(s, txt, cx, cy, size, rng, item=None, rots=(0, 90)):
        w0, h0 = getattr(B, 'SILKW', .93) * size * max(map(len, txt.split('\n'))) + .05, size * (1.25 + 1.62 * txt.count('\n')); c = []; g = .2; N = int(rng / g)
        for rot in rots:
            w, h = (w0, h0) if rot == 0 else (h0, w0)
            c += [(math.hypot(i, j) * g + (.3 if rot else 0), rot, i * g, j * g, w, h) for i in range(-N, N + 1) for j in range(-N, N + 1) if math.hypot(i, j) * g <= rng]
        for _, rot, dx, dy, w, h in sorted(c):
            if s.free(cx + dx, cy + dy, w, h):
                t = item or pn.PCB_TEXT(b); t.SetText(txt); t.SetLayer(s.layer); t.SetTextSize(VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(max(.1, size * .15)))
                t.SetPosition(P(cx + dx, cy + dy)); t.SetTextAngleDegrees(rot); t.SetMirrored(s.side == 'B'); t.SetVisible(True); t.SetHorizJustify(pn.GR_TEXT_H_ALIGN_CENTER); t.SetVertJustify(pn.GR_TEXT_V_ALIGN_CENTER)
                if item: item.SetKeepUpright(False)
                else: b.Add(t)
                s.occ.append((cx + dx - w / 2 - .15, cy + dy - h / 2, cx + dx + w / 2 + .15, cy + dy + h / 2) if w > h else (cx + dx - w / 2, cy + dy - h / 2 - .15, cx + dx + w / 2, cy + dy + h / 2 + .15)); return True
        return False
SK = {'F': Silk('F'), 'B': Silk('B')}; miss = []
for q in getattr(B, 'TEXTS', ()):
    if not SK[q[0]].text(*q[1:5], q[5] if len(q) > 5 else 6, rots=(0,) if '\n' in q[1] else (0, 90)): print('Text ohne Platz', q[1])
for p in sorted(B.PARTS, key=lambda p: -len(p['nets'])):
    if p['fp'] in getattr(B, 'NOREF', ()): FP[p['ref']].Reference().SetVisible(False); continue
    S_ = SK[p['side']]; q = FP[p['ref']].GetBoundingBox(False); R_ = 2.5 + max(q.GetWidth(), q.GetHeight()) / 2e6; cx, cy = q.GetCenter().x / 1e6 - off, q.GetCenter().y / 1e6 - off
    if not any(setattr(S_, 'strict', k) or S_.text(p['ref'], cx, cy, z, g, FP[p['ref']].Reference()) for k, z, g in ((1, .8, 3.0), (1, .6, 3.0), (1, .5, 3.2), (0, .6, 2.8), (0, .5, 3.4), (1, .8, R_), (1, .6, R_), (0, .6, R_))): miss.append(p['ref'])
print('Bezeichner ohne Platz im Druck:', len(miss), miss)
pn.ZONE_FILLER(b).Fill(b.Zones()); pn.SaveBoard(f, b); print('Netze', len(NET), 'Bauteile', len(FP))
if B.SIZE[0] > 180 or B.SIZE[1] > 100: s = open(f).read(); open(f, 'w').write(s.replace('(paper "A4")', '(paper "A3")', 1))
