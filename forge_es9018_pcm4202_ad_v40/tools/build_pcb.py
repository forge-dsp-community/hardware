#!/usr/bin/env python3
"""parts.py + layout.json -> KiCad-Platine (läuft im KiCad-Python). Aufruf: build_pcb.py <Projektordner>"""
import sys, os, json, math, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew as pn, parts
from pcbnew import VECTOR2I, FromMM as mm
D = sys.argv[1]; NAME = 'forge_es9018_pcm4202_ad_v40'; LIB = 'forge_ad_da'; O = 100.0
NS = uuid.UUID('6f1d3c1e-4202-4918-9018-000000000040'); uid = lambda s: str(uuid.uuid5(NS, s))
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layout.json'))); L = {'F.Cu': pn.F_Cu, 'In1.Cu': pn.In1_Cu, 'In2.Cu': pn.In2_Cu, 'B.Cu': pn.B_Cu}
P = lambda x, y: VECTOR2I(mm(round(O + x, 4)), mm(round(O + y, 4)))
f = D + '/' + NAME + '.kicad_pcb'
if os.path.exists(f): os.remove(f)
b = pn.NewBoard(f); b.SetCopperLayerCount(4)
s = b.GetDesignSettings()
s.m_MinClearance = mm(0.127); s.m_TrackMinWidth = mm(0.15); s.m_ViasMinSize = mm(0.5); s.m_ViasMinAnnularWidth = mm(0.125); s.m_MinThroughDrill = mm(0.25)
s.m_CopperEdgeClearance = mm(0.2); s.m_HoleClearance = mm(0.2); s.m_HoleToHoleMin = mm(0.2); s.m_SolderMaskMinWidth = 0; s.m_SolderMaskExpansion = mm(0.05)
s.m_MinSilkTextHeight = mm(0.5); s.m_MinSilkTextThickness = mm(0.08); s.m_TentViasFront = s.m_TentViasBack = True
nc = b.GetAllNetClasses()['Default']; nc.SetClearance(mm(0.127)); nc.SetTrackWidth(mm(0.1524)); nc.SetViaDiameter(mm(0.65)); nc.SetViaDrill(mm(0.3))
t = b.GetTitleBlock(); t.SetTitle('Forge ES9018/PCM4202 AD/DA V4.0 - Nachbau'); t.SetRevision('4.0'); t.SetComment(0, 'Original: Mark Duprau, CC BY-NC-SA 4.0'); b.SetTitleBlock(t)
NET = {}
sf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'solid.json'); SOLID = set(json.load(open(sf))) if os.path.exists(sf) else set()   # Pads mit weniger als zwei Wärmestegen: voll angebunden
def net(n):
    if n not in NET: NET[n] = pn.NETINFO_ITEM(b, n); b.Add(NET[n])
    return NET[n]

# ---- Umriss
def seg(a, c): g = pn.PCB_SHAPE(b, pn.SHAPE_T_SEGMENT); g.SetStart(P(*a)); g.SetEnd(P(*c)); g.SetLayer(pn.Edge_Cuts); g.SetWidth(mm(0.05)); b.Add(g)
def arc(a, m, c): g = pn.PCB_SHAPE(b, pn.SHAPE_T_ARC); g.SetArcGeometry(P(*a), P(*m), P(*c)); g.SetLayer(pn.Edge_Cuts); g.SetWidth(mm(0.05)); b.Add(g)
X0, Y0, X1, Y1 = 0.127, 0.087, 53.044, 56.221
at = (X0, Y0)
for k in range(6):
    x, r = 10.41 + 7.62 * k, 0.96; seg(at, (x - r, Y0)); seg((x - r, Y0), (x - r, 4.62 - r)); arc((x - r, 4.62 - r), (x, 4.62), (x + r, 4.62 - r)); seg((x + r, 4.62 - r), (x + r, Y0)); at = (x + r, Y0)
seg(at, (X1, Y0)); seg((X1, Y0), (X1, Y1)); at = (X1, Y1)
for k in (3, 2, 1, 0):
    x, r = 12.955 + 10.16 * k, 0.975; seg(at, (x + r, Y1)); seg((x + r, Y1), (x + r, 47.55 + r)); arc((x + r, 47.55 + r), (x, 47.55), (x - r, 47.55 + r)); seg((x - r, 47.55 + r), (x - r, Y1)); at = (x - r, Y1)
seg(at, (X0, Y1)); seg((X0, Y1), (X0, Y0))

# ---- Bauteile
FP = {}
for p in parts.PARTS:
    fp = pn.FootprintLoad(D + '/' + LIB + '.pretty', p['fp']); fp.SetFPID(pn.LIB_ID(LIB, p['fp'])); x, y, r = J['pos'][p['ref']]
    b.Add(fp); fp.SetPosition(P(x, y))
    if p['side'] == 'B' and p['fp'] != 'EDGE': fp.Flip(P(x, y), pn.FLIP_DIRECTION_TOP_BOTTOM)
    fp.SetOrientationDegrees(r); fp.SetReference(p['ref']); fp.SetValue(p['value']); fp.SetPath(pn.KIID_PATH('/' + uid('sym' + p['ref'])))
    fp.SetSheetname('/'); fp.SetSheetfile(NAME + '.kicad_sch')
    fd = pn.PCB_FIELD(fp, pn.FIELD_T_USER, 'MPN'); fd.SetText(p['mpn'] if p['mpn'] != '-' else ''); fd.SetVisible(False); fd.SetLayer(pn.F_Fab if p['side'] == 'F' else pn.B_Fab); fp.Add(fd)
    if p.get('dnp'): fp.SetDNP(True); fp.SetExcludedFromBOM(True); fp.SetExcludedFromPosFiles(True)
    FP[p['ref']] = fp
    for pad in fp.Pads():
        n = p['pads'].get(pad.GetNumber())
        if not n: continue
        if p['ref'] + '.' + pad.GetNumber() in SOLID or p['fp'] == 'EDGE': pad.SetLocalZoneConnection(pn.ZONE_CONNECTION_FULL)
        pad.SetNet(net(n[0] or 'unconnected-(%s-%s-Pad%s)' % (p['ref'], parts.NCNAME.get((p['ref'], pad.GetNumber())), pad.GetNumber())))
        if p['fp'] != 'EDGE':
            q = pad.GetPosition(); e = math.hypot(q.x / 1e6 - O - n[1], q.y / 1e6 - O - n[2])
            if e > 0.25 and (p['ref'], pad.GetNumber()) not in (('X103', '2'), ('U202', '2')): print('!! Padlage', p['ref'], pad.GetNumber(), '%.2f mm' % e)

# ---- Vias, Bahnen, Flächen
for v in J['vias']:
    i = pn.PCB_VIA(b); i.SetPosition(P(v['x'], v['y'])); i.SetWidth(mm(v['dia'])); i.SetDrill(mm(v['drill'])); i.SetNet(net(v['net']))
    if v['net'] in ('OVF-DA_LOCK', 'AUTOMUTE') and 25 < v['x'] or v['net'] == 'AUTOMUTE': i.SetFrontTentingMode(pn.TENTING_MODE_NOT_TENTED)
    b.Add(i)
for q in J['tracks']:
    i = pn.PCB_TRACK(b); i.SetStart(P(*q['a'])); i.SetEnd(P(*q['b'])); i.SetWidth(mm(q['w'])); i.SetLayer(L[q['layer']]); i.SetNet(net(q['net'])); b.Add(i)
for pr, z in enumerate(sorted(J['zones'], key=lambda z: -z['area'])):
    i = pn.ZONE(b); i.SetLayer(L[z['layer']]); i.SetNet(net(z['net'])); i.SetAssignedPriority(pr); i.SetLocalClearance(mm(0.15)); i.SetMinThickness(mm(0.15))
    i.SetThermalReliefGap(mm(0.15)); i.SetThermalReliefSpokeWidth(mm(0.3)); i.SetPadConnection(pn.ZONE_CONNECTION_THERMAL); i.SetIslandRemovalMode(pn.ISLAND_REMOVAL_MODE_ALWAYS)
    i.SetZoneName('%s_%s_%d' % (z['net'], z['layer'].split('.')[0], pr)); o = i.Outline(); o.NewOutline()
    for x, y in z['pts']: o.Append(P(x, y))
    b.Add(i)
b.BuildConnectivity()

# ---- Bestückungsdruck: Bezeichner auf freie Plätze, Beschriftung wie im Original
class Silk:
    strict = True
    def __init__(s, side):
        s.side, s.occ = side, []; cu, si = (pn.F_Cu, pn.F_SilkS) if side == 'F' else (pn.B_Cu, pn.B_SilkS); s.layer = si
        for r, fp in FP.items():
            for pad in fp.Pads():
                if pad.IsOnLayer(cu): s.add(pad.GetBoundingBox(), 0.13)
            for g in fp.GraphicalItems():
                if g.GetLayer() == si: s.add(g.GetBoundingBox(), 0.08)
        for v in b.GetTracks():
            if isinstance(v, pn.PCB_VIA) and v.GetFrontTentingMode() == pn.TENTING_MODE_NOT_TENTED: s.add(v.GetBoundingBox(), 0.12)
        for k in range(6): s.occ.append((9.3 + 7.62 * k, 0, 11.52 + 7.62 * k, 4.8))
        for k in range(4): s.occ.append((11.8 + 10.16 * k, 47.4, 14.1 + 10.16 * k, 57))
        s.occ.append((48.8, 50.8, 50.0, 52.0)); s.body = []
        for r, fp in FP.items():
            if parts.BYREF[r]['side'] == side and r != 'X100' and 'SLOT' not in parts.BYREF[r]['fp']: q = fp.GetCourtyard(pn.F_CrtYd if side == 'F' else pn.B_CrtYd).BBox(); s.body.append((q.GetLeft() / 1e6 - O, q.GetTop() / 1e6 - O, q.GetRight() / 1e6 - O, q.GetBottom() / 1e6 - O))
    def add(s, bb, m): s.occ.append((bb.GetLeft() / 1e6 - O - m, bb.GetTop() / 1e6 - O - m, bb.GetRight() / 1e6 - O + m, bb.GetBottom() / 1e6 - O + m))
    def free(s, x, y, w, h):
        a = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        return a[0] > 0.35 and a[1] > 0.3 and a[2] < 52.8 and a[3] < 56 and not any(a[0] < o[2] and a[2] > o[0] and a[1] < o[3] and a[3] > o[1] for o in s.occ + (s.body if s.strict else []))
    def text(s, txt, cx, cy, size, rng, item=None, rots=(0, 90)):
        """nächster freier Platz um (cx, cy); item = Bezeichner eines Footprints"""
        w0, h0 = 0.93 * size * max(map(len, txt.split('\n'))) + 0.05, size * (1.25 + 1.62 * txt.count('\n')); c = []
        for rot in rots:
            w, h = (w0, h0) if rot == 0 else (h0, w0)
            for i in range(-int(rng / .15), int(rng / .15) + 1):
                for j in range(-int(rng / .15), int(rng / .15) + 1):
                    if math.hypot(i, j) * .15 <= rng: c.append((math.hypot(i, j) * .15 + (.3 if rot else 0), rot, i * .15, j * .15, w, h))
        for _, rot, dx, dy, w, h in sorted(c):
            if s.free(cx + dx, cy + dy, w, h):
                t = item or pn.PCB_TEXT(b); t.SetText(txt); t.SetLayer(s.layer); t.SetTextSize(VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(max(0.1, size * .15)))
                t.SetPosition(P(cx + dx, cy + dy)); t.SetTextAngleDegrees(rot); t.SetMirrored(s.side == 'B'); t.SetVisible(True)
                t.SetHorizJustify(pn.GR_TEXT_H_ALIGN_CENTER); t.SetVertJustify(pn.GR_TEXT_V_ALIGN_CENTER)
                if item: item.SetKeepUpright(False)
                else: b.Add(t)
                s.occ.append((cx + dx - w / 2, cy + dy - h / 2, cx + dx + w / 2, cy + dy + h / 2)); return True
        return False
F, B = Silk('F'), Silk('B'); miss = []
for r in ('JP1', 'JP2', 'JP3'):
    p = parts.BYREF[r]; x, y = p['pads']['2'][1:]
    F.text('L', x, y - 2.1, 0.8, 1.2, rots=(0,)); F.text('H', x, y + 2.1, 0.8, 1.2, rots=(0,)); F.text({'JP1': 'FS0', 'JP2': 'FS1', 'JP3': 'HPFD'}[r], x - 1.9, y, 0.8, 2.5)
for v in J['vias']:
    if v['net'] == 'AUTOMUTE': F.text('A.MUTE', v['x'], v['y'], 0.8, 4)
F.text('LOCK', 31.1, 38.5, 0.8, 4)
F.text('GND', 35.0, 35.6, 0.7, 2); F.text('AGND', 38.2, 38.2, 0.7, 2)
F.text('ES9018/PCM4202 AD/DA V4.0\nMARK DUPRAU, CC BY-NC-SA 4.0\nKiCad-Nachbau', 26, 28.5, 0.9, 14, rots=(0,))
for k in range(4): F.text('DAC %d/%d' % (2 * k + 1, 2 * k + 2), 17.5 + 10.16 * k, 47.3, 0.8, 5)
for k, (c, n) in enumerate((('R', 3), ('L', 3), ('R', 2), ('L', 2), ('R', 1), ('L', 1))): F.text('AD%d %s' % (n, c), 14 + 7.62 * k if k < 5 else 51, 3, 0.8, 5)
F.text('1', 45.13, 42.4, 0.8, 2); F.text('AVCC: 1-2', 45.13, 44, 0.7, 5)
order = sorted(parts.PARTS, key=lambda p: (p['ref'][:2] not in ('IC', 'U2', 'X1', 'JP'), -len(p['pads'])))
for p in order:
    r = p['ref']; fp = FP[r]; S = F if p['side'] == 'F' else B
    pts = [q[1:] for q in p['pads'].values()]; cx, cy = sum(a for a, _ in pts) / len(pts), sum(c for _, c in pts) / len(pts)
    if r == 'X100': cx, cy = 3.2, 27
    # erst neben den Bauteilen, notfalls unter dem Bauteil (vor dem Bestücken lesbar)
    if not any(setattr(S, 'strict', k) or S.text(r, cx, cy, z, g, fp.Reference()) for k, z, g in ((1, 0.8, 3.0), (1, 0.6, 3.0), (1, 0.5, 3.0), (0, 0.6, 2.8), (0, 0.5, 3.2))): miss.append(r)
print('Bezeichner ohne Platz im Druck:', len(miss), miss)
pn.ZONE_FILLER(b).Fill(b.Zones()); pn.SaveBoard(f, b); print('Netze', len(NET), 'Bauteile', len(FP))
