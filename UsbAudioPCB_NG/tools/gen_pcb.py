# Generate UsbAudioPCB_NG.kicad_pcb: outline and the positions of the mechanical parts from the
# 300 dpi Eagle exports of the original (USB_AUDIO-PADS/TPLACE/BPLACE.png), footprints from the
# KiCad library with the nets of parts.py. Board-local coordinates in mm (origin = top left
# corner of the bounding box, y down), shifted by ORIGIN.
#   /usr/bin/python3 tools/gen_pcb.py            (PLACE_OVERRIDE=variant.json: placement variant)
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
import pcbnew
from parts import P

PROJ = 'UsbAudioPCB_NG'
FPLIB = os.environ.get('KICAD_FPLIB', '/usr/share/kicad/footprints')
ORIGIN = (100.0, 100.0)
SX, SY = 63.5 / 749, 38.1 / 451          # px -> mm (outline 2500 x 1500 mil)
def px(x, y): return ((x - 4) * SX, (y - 9) * SY)
mm = pcbnew.FromMM
def V(x, y): return pcbnew.VECTOR2I(mm(ORIGIN[0] + x), mm(ORIGIN[1] + y))

# outline in mil (Eagle grid of the original), clockwise from the lower left
MIL = 0.0254
OUTLINE = [(0, 1070), (100, 1070), (100, 160), (900, 160), (900, 0), (1480, 0), (1480, 60), (1495, 66), (1615, 66),
           (1630, 60), (1630, 0), (1965, 0), (1965, 160), (2500, 160), (2500, 650), (1870, 650), (1770, 750),
           (1770, 1500), (0, 1500)]
from placement import PLACE, KEEPOUT_B      # ref -> (x, y, rot, side) in board mm
# placement variants (tools/place_search.py): JSON {ref: [x, y, rot, side]} on top of placement.py; the board is
# written into the current directory
if os.environ.get('PLACE_OVERRIDE'):
    import json
    PLACE.update({r: tuple(v) for r, v in json.load(open(os.environ['PLACE_OVERRIDE'])).items()})

b = pcbnew.CreateEmptyBoard()
b.SetCopperLayerCount(4)
# all vias tented (solder mask over the vias next to the pads: no solder wicking into the holes)
_ds = b.GetDesignSettings(); _ds.m_TentViasFront = True; _ds.m_TentViasBack = True
b.SetLayerType(pcbnew.In1_Cu, pcbnew.LT_POWER); b.SetLayerType(pcbnew.In2_Cu, pcbnew.LT_POWER)
pts = [(x * MIL, y * MIL) for x, y in OUTLINE]
def seg(a, c):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.05)); s.SetStart(V(*a)); s.SetEnd(V(*c)); b.Add(s)
def arc(a, m, c):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC); s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.05)); s.SetArcGeometry(V(*a), V(*m), V(*c)); b.Add(s)
# PORT: cut-out open to the bottom edge above X-PDI of the base board, so a 2x3 Dupont plug
# fits on the header with this board mounted (housing ~7.6 x 5.1 mm around 22.42/35.31)
NX0, NX1, NY, R = 18.1, 26.7, 32.5, 0.5
k = math.sqrt(0.5) * R
for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
    if y1 == y2 == 1500 * MIL and x1 > NX1 and x2 < NX0:          # bottom edge, right to left
        seg((x1, y1), (NX1, y1)); seg((NX1, y1), (NX1, NY + R))
        arc((NX1, NY + R), (NX1 - R + k, NY + R - k), (NX1 - R, NY))
        seg((NX1 - R, NY), (NX0 + R, NY))
        arc((NX0 + R, NY), (NX0 + R - k, NY + R - k), (NX0, NY + R))
        seg((NX0, NY + R), (NX0, y1)); seg((NX0, y1), (x2, y2))
    else:
        seg((x1, y1), (x2, y2))

# rule area above X-PDI of the base board: no footprints on side F (faces the base board)
ka = pcbnew.ZONE(b); ka.SetIsRuleArea(True); ka.SetLayer(pcbnew.F_Cu)
ka.SetDoNotAllowFootprints(True); ka.SetDoNotAllowTracks(False); ka.SetDoNotAllowVias(False)
ka.SetDoNotAllowPads(False); ka.SetDoNotAllowZoneFills(False); ka.SetZoneName('X-PDI Mainboard')
x0, y0, x1, y1 = KEEPOUT_B
for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)): ka.AppendCorner(V(x, y), -1)
b.Add(ka)

nets = {}
def net(name):
    if name not in nets:
        n = pcbnew.NETINFO_ITEM(b, name); b.Add(n); nets[name] = n
    return nets[name]

# net names of the unused pins and the symbol paths from the schematic, so that board and schematic agree
import re, subprocess, tempfile
_tmp = tempfile.mktemp('.net'); subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '-o', _tmp, f'{PROJ}.kicad_sch'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
_t = open(_tmp).read(); os.remove(_tmp)
SCHNET = {}
for blk in re.split(r'\n\s*\(net\s', _t)[1:]:
    nn = re.search(r'\(name "([^"]*)"', blk)[1]
    for ref, pin in re.findall(r'\(node\s*\(ref "([^"]+)"\)\s*\(pin "([^"]+)"', blk): SCHNET[(ref, pin)] = nn
SYMID = {m[1]: m[2] for m in re.finditer(r'\(comp\s*\(ref "([^"]+)"\).*?\(tstamps "([^"]+)"\)\s*(?:\(units|\))', _t, re.S)}

missing = []
for p in P:
    lib, name = p['fp'].split(':')
    path = f'{FPLIB}/{lib}.pretty' if lib != PROJ else os.path.abspath(f'{PROJ}.pretty')
    fp = pcbnew.FootprintLoad(path, name)
    if fp is None: raise SystemExit('footprint not found: ' + p['fp'])
    fp = pcbnew.FOOTPRINT(fp)          # FootprintLoad hands out the cached instance
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetReference(p['ref']); fp.SetValue(p['val'])
    if p['lcsc']:
        fp.SetField('LCSC', p['lcsc'])
        for f in fp.GetFields():
            if f.GetName() == 'LCSC': f.SetVisible(False)
    if p['ref'][0] in 'RCDL' and p['ref'] != 'L1': fp.Reference().SetTextSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); fp.Reference().SetTextThickness(mm(0.12))
    if p['ref'] in SYMID: fp.SetPath(pcbnew.KIID_PATH('/' + SYMID[p['ref']]))
    fp.SetDNP(p['dnp'])
    b.Add(fp)
    for pad in fp.Pads():
        n = pad.GetNumber()
        if not n: continue
        nn = p['pins'].get(n)
        if nn is None and n not in ('SH', 'MP'):
            raise SystemExit(f'{p["ref"]}: pad {n} not in netlist')
        if nn: pad.SetNet(net(nn))
        elif (p['ref'], n) in SCHNET: pad.SetNet(net(SCHNET[(p['ref'], n)]))
    if p['ref'] not in PLACE:
        missing.append(p['ref']); continue
    x, y, rot, side = PLACE[p['ref']]
    fp.SetPosition(V(x, y))
    if side == 'B': fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    fp.SetOrientationDegrees(rot)
if missing: print('not placed:', ' '.join(missing))

# ---- legalize: push movable parts out of overlaps (courtyard boxes per side, THT pads on the other side)
KO = [mm(ORIGIN[0] + KEEPOUT_B[0]), mm(ORIGIN[1] + KEEPOUT_B[1]), mm(ORIGIN[0] + KEEPOUT_B[2]), mm(ORIGIN[1] + KEEPOUT_B[3])]
FIXED = {'X101', 'X102', 'X103', 'X104', 'X105', 'X106', 'X107', 'SW101', 'IC101'}
GAP = 0
outline = pcbnew.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(outline, False)
fps = {fp.GetReference(): fp for fp in b.GetFootprints()}
def boxes(fp):
    side = 'B' if fp.IsFlipped() else 'F'
    out = []
    cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == 'B' else pcbnew.F_CrtYd)
    if cy.OutlineCount():
        bb = cy.BBox(); w = mm(0.03)   # bbox includes half the 0.05 mm courtyard line
        out.append((side, bb.GetLeft() + w, bb.GetTop() + w, bb.GetRight() - w, bb.GetBottom() - w))
    for p in fp.Pads():
        if p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
            bb = p.GetBoundingBox(); bb.Inflate(mm(0.2))
            out.append(('F' if side == 'B' else 'B', bb.GetLeft(), bb.GetTop(), bb.GetRight(), bb.GetBottom()))
    return out
def inside(fp):
    side = 'B' if fp.IsFlipped() else 'F'
    cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == 'B' else pcbnew.F_CrtYd)
    bb = cy.BBox()
    return all(outline.Contains(pcbnew.VECTOR2I(x, y)) for x, y in
               ((bb.GetLeft(), bb.GetTop()), (bb.GetRight(), bb.GetTop()), (bb.GetLeft(), bb.GetBottom()), (bb.GetRight(), bb.GetBottom())))
IGNORE = {frozenset(('X103', 'X102')), frozenset(('X105', 'SW101'))}   # bodies touch by design (as the original)
# greedy: fixed parts first, then by size (big first); a part that overlaps something already
# placed goes to the nearest free spot on a spiral around its wanted position
def area(r):
    bb = fps[r].GetCourtyard(pcbnew.B_CrtYd if fps[r].IsFlipped() else pcbnew.F_CrtYd).BBox()
    return bb.GetWidth() * bb.GetHeight()
order = [r for r in sorted(fps) if r in FIXED] + sorted((r for r in fps if r not in FIXED), key=lambda r: -area(r))
placed = []
def clash(r):
    for sa, ax0, ay0, ax1, ay1 in boxes(fps[r]):
        for o in placed:
            if frozenset((r, o)) in IGNORE: continue
            for sb, bx0, by0, bx1, by1 in boxes(fps[o]):
                if sa == sb and min(ax1, bx1) - max(ax0, bx0) > GAP and min(ay1, by1) - max(ay0, by0) > GAP:
                    return o
    return None
step = mm(0.2)
spiral = [(0, 0)] + [(dx, dy) for rad in range(1, 40) for dx in range(-rad, rad + 1) for dy in range(-rad, rad + 1)
                     if max(abs(dx), abs(dy)) == rad]
spiral.sort(key=lambda d: d[0] ** 2 + d[1] ** 2)
TRUST = os.environ.get('PLACE_LEGALIZE') != '1'     # default: keep placement.py as it is, the DRC checks it
for r in order:
    if r not in FIXED and not TRUST:
        home = fps[r].GetPosition()
        why = clash(r)
        if why and inside(fps[r]): print('  clash', r, 'with', why)
        elif not inside(fps[r]): print('  outside', r)
        for dx, dy in spiral:
            fps[r].SetPosition(pcbnew.VECTOR2I(home.x + dx * step, home.y + dy * step))
            if inside(fps[r]) and clash(r) is None: break
        else:
            fps[r].SetPosition(home); print('  no free spot for', r)
    placed.append(r)
for r in sorted(fps):
    if r in FIXED or r not in PLACE: continue
    p = fps[r].GetPosition(); x, y = pcbnew.ToMM(p.x) - ORIGIN[0], pcbnew.ToMM(p.y) - ORIGIN[1]
    if abs(x - PLACE[r][0]) > 0.05 or abs(y - PLACE[r][1]) > 0.05: print(f'  moved {r}: {PLACE[r][0]:.2f},{PLACE[r][1]:.2f} -> {x:.2f},{y:.2f}')

# ---- copper zones of placement.py. They are made disjoint here (higher priority cut out of lower ones).
from placement import ZONES
def polyset(poly):
    ps = pcbnew.SHAPE_POLY_SET(); c = pcbnew.SHAPE_LINE_CHAIN()
    for x, y in poly: c.Append(mm(ORIGIN[0] + x), mm(ORIGIN[1] + y))
    c.SetClosed(True); ps.AddOutline(c); return ps
shapes = []
for name, layer, prio, poly in ZONES:
    ps = polyset(poly)
    for n2, l2, p2, poly2 in ZONES:
        if l2 == layer and p2 > prio: ps.BooleanSubtract(polyset(poly2))
    shapes.append((name, layer, prio, ps))
KEEP = []                                   # SetOutline keeps a pointer: the poly sets must stay alive
for name, layer, prio, ps in shapes:
    for oi in range(ps.OutlineCount()):     # one zone per piece: SetOutline keeps only the first outline
        one = pcbnew.SHAPE_POLY_SET(); one.AddOutline(ps.Outline(oi)); KEEP.append(one)
        for h in range(ps.HoleCount(oi)): one.AddHole(ps.Hole(oi, h))
        z = pcbnew.ZONE(b); z.SetLayer(getattr(pcbnew, layer)); z.SetNet(net(name)); z.SetAssignedPriority(prio)
        if layer in ('F_Cu', 'B_Cu') and prio == 0: z.SetZoneName('pour ' + layer[0])       # the router looks through it
        z.SetLocalClearance(mm(0.2)); z.SetMinThickness(mm(0.2)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.3))
        z.SetOutline(one)
        b.Add(z)
filler = pcbnew.ZONE_FILLER(b); filler.Fill(b.Zones())
b.Save(f'{PROJ}.kicad_pcb')
# no model for the ASE oscillator footprint in the KiCad library: same 3225 package as the crystals
t = open(f'{PROJ}.kicad_pcb').read()
t = t.replace('Oscillator.3dshapes/Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm.step', 'Crystal.3dshapes/Crystal_SMD_3225-4Pin_3.2x2.5mm.step')
# parts without a model in the KiCad packages: same body with another pad size, or a simplified body from tools/models3d.py
t = t.replace('QFN-24-1EP_4x4mm_P0.5mm_EP2.5x2.5mm.step', 'QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step')
for _old, _new in (('Connector_USB.3dshapes/USB_B_OST_USB-B1HSxx_Horizontal', 'USB_B_vereinfacht'), ('Connector_Card.3dshapes/microSD_HC_Hirose_DM3BT-DSF-PEJS', 'microSD_DM3BT_vereinfacht'),
                   ('Button_Switch_SMD.3dshapes/SW_Push_1P1T-MP_NO_Horizontal_Alps_SKRTLAE010', 'SW_SKRTLAE010_vereinfacht'), ('Connector_USB.3dshapes/USB_Micro-B_Molex-105017-0001', 'USB_Micro-B_105017_vereinfacht'),
                   ('Package_DFN_QFN.3dshapes/Texas_UQFN-10_1.5x2mm_P0.5mm', 'UQFN-10_1.5x2mm_vereinfacht')):
    assert _old in t, _old
    t = t.replace('${KICAD10_3DMODEL_DIR}/' + _old + '.step', '${KIPRJMOD}/3d/' + _new + '.step')
# layer stack JLC04161H-7628 (1.6 mm, 4 layers); USB90 = 0.25 mm / 0.15 mm gap over 0.21 mm prepreg: about 91 ohm
STACK = [('F.SilkS', 'Top Silk Screen'), ('F.Paste', 'Top Solder Paste'), ('F.Mask', 'Top Solder Mask', 0.0152, None, 3.8),
         ('F.Cu', 'copper', 0.035), ('dielectric 1', 'prepreg', 0.2104, '7628', 4.4), ('In1.Cu', 'copper', 0.0152),
         ('dielectric 2', 'core', 1.065, 'FR4', 4.6), ('In2.Cu', 'copper', 0.0152), ('dielectric 3', 'prepreg', 0.2104, '7628', 4.4),
         ('B.Cu', 'copper', 0.035), ('B.Mask', 'Bottom Solder Mask', 0.0152, None, 3.8), ('B.Paste', 'Bottom Solder Paste'), ('B.SilkS', 'Bottom Silk Screen')]
def _layer(l):
    out = f'\t\t\t(layer "{l[0]}"\n\t\t\t\t(type "{l[1]}")\n'
    if len(l) > 2: out += f'\t\t\t\t(thickness {l[2]})\n'
    if len(l) > 3 and l[3]: out += f'\t\t\t\t(material "{l[3]}")\n'
    if len(l) > 4: out += f'\t\t\t\t(epsilon_r {l[4]})\n\t\t\t\t(loss_tangent 0.02)\n'
    return out + '\t\t\t)\n'
t = t.replace('\t(setup\n', '\t(setup\n\t\t(stackup\n' + ''.join(map(_layer, STACK)) + '\t\t\t(copper_finish "ENIG")\n\t\t\t(dielectric_constraints yes)\n\t\t)\n', 1)
# pin headers X101/X104: plastic body on the top side, pins through the board down to the
# base board (model turned over: rotate 180 about y, shifted by one pitch and the board thickness)
import re as _re
t = _re.sub(r'(\(model "[^"]*PinHeader_2x0[26]_P2\.54mm_Vertical\.step"\s*\(offset\s*\(xyz )[^)]*(\)\s*\)\s*\(scale\s*\(xyz [^)]*\)\s*\)\s*\(rotate\s*\(xyz )[^)]*',
            r'\g<1>2.54 0 -1.6\g<2>0 -180 0', t)
open(f'{PROJ}.kicad_pcb', 'w').write(t)
print('saved', len(P), 'footprints')
