# Erzeugt forge_x_core_fir.kicad_pcb aus parts.py: Umriss, Bauteile, Netze, Flächen und die Vias der Kühlfläche.
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew as K
from parts import P, PROJ, OUTLINE, ZONES, VIAS, STUBS, CX, CY
LIB = '/usr/share/kicad/footprints'; mm = K.FromMM; V = lambda x, y: K.VECTOR2I(mm(100 + x), mm(100 + y))
b = K.CreateEmptyBoard(); b.SetCopperLayerCount(4); d = b.GetDesignSettings(); d.m_TentViasFront = d.m_TentViasBack = True
b.SetLayerType(K.In1_Cu, K.LT_POWER); b.SetLayerType(K.In2_Cu, K.LT_POWER)
for p, q in zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]):
    s = K.PCB_SHAPE(b); s.SetShape(K.SHAPE_T_SEGMENT); s.SetLayer(K.Edge_Cuts); s.SetWidth(mm(.05)); s.SetStart(V(*p)); s.SetEnd(V(*q)); b.Add(s)
t = tempfile.mktemp('.net'); subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '-o', t, PROJ + '.kicad_sch'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); t = open(t).read()
SN = {(r, p): re.search(r'\(name "([^"]*)"', k)[1] for k in re.split(r'\n\s*\(net\s', t)[1:] for r, p in re.findall(r'\(node\s*\(ref "([^"]+)"\)\s*\(pin "([^"]+)"', k)}
ID = {m[1]: m[2] for m in re.finditer(r'\(comp\s*\(ref "([^"]+)"\).*?\(tstamps "([^"]+)"\)\s*(?:\(units|\))', t, re.S)}
nets = {}
def net(n):
    if n not in nets: nets[n] = K.NETINFO_ITEM(b, n); b.Add(nets[n])
    return nets[n]
for p in P:
    lib, name = p['fp'].split(':'); f = K.FOOTPRINT(K.FootprintLoad(os.path.abspath(PROJ + '.pretty') if lib == PROJ else f'{LIB}/{lib}.pretty', name))
    f.SetFPID(K.LIB_ID(lib, name)); f.SetReference(p['ref']); f.SetValue(p['val']); f.SetPath(K.KIID_PATH('/' + ID[p['ref']]))
    if p['mpn']:
        f.SetField('MPN', p['mpn'])
        for q in f.GetFields():
            if q.GetName() == 'MPN': q.SetVisible(False)
    b.Add(f)
    for q in f.Pads():
        n = q.GetNumber()
        if n: q.SetNet(net(p['pins'].get(n) or SN[(p['ref'], n)]))
    x, y, rot, side = p['at']; f.SetPosition(V(x, y))
    if side == 'B': f.Flip(f.GetPosition(), K.FLIP_DIRECTION_LEFT_RIGHT)
    f.SetOrientationDegrees(rot)
    if p['ref'][0] in 'RCLDT' or p['ref'] in ('U5', 'U6', 'U7', 'U8'): f.Reference().SetVisible(False)      # zu eng für lesbare Namen, siehe Fab-Lage
    else: f.Reference().SetTextSize(K.VECTOR2I(mm(.8), mm(.8))); f.Reference().SetTextThickness(mm(.12))
for n, x, y in [('GND', CX + x, CY + y) for x in (-2.1, -.7, .7, 2.1) for y in (-2.1, -.7, .7, 2.1)] + VIAS:
    v = K.PCB_VIA(b); v.SetPosition(V(x, y)); v.SetWidth(mm(.5)); v.SetDrill(mm(.25)); v.SetNet(net(n)); v.SetLocked(True); b.Add(v)
for n, l in STUBS:
    for p, q in zip(l, l[1:]): v = K.PCB_TRACK(b); v.SetStart(V(*p)); v.SetEnd(V(*q)); v.SetLayer(K.F_Cu); v.SetWidth(mm(.4)); v.SetNet(net(n)); v.SetLocked(True); b.Add(v)
def ps(poly):
    s = K.SHAPE_POLY_SET(); c = K.SHAPE_LINE_CHAIN()
    for x, y in poly: c.Append(mm(100 + x), mm(100 + y))
    c.SetClosed(True); s.AddOutline(c); return s
HOLD = []
for n, l, pr, poly in ZONES:
    z = K.ZONE(b); z.SetLayer(getattr(K, l)); z.SetNet(net(n)); z.SetAssignedPriority(pr); s = ps(poly); HOLD.append(s)
    z.SetLocalClearance(mm(.15)); z.SetMinThickness(mm(.2)); z.SetIslandRemovalMode(K.ISLAND_REMOVAL_MODE_ALWAYS); z.SetPadConnection(K.ZONE_CONNECTION_FULL if pr == 4 else K.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.2)); z.SetThermalReliefSpokeWidth(mm(.25))
    if l in ('F_Cu', 'B_Cu'): z.SetZoneName('pour')
    z.SetOutline(s); b.Add(z)
def txt(s, x, y, h, l=K.F_SilkS):
    t = K.PCB_TEXT(b); t.SetText(s); t.SetPosition(V(x, y)); t.SetLayer(l); t.SetTextSize(K.VECTOR2I(mm(h), mm(h))); t.SetTextThickness(mm(h * .15)); t.SetMirrored(l == K.B_SilkS); b.Add(t)
txt('X-CORE FIR ENTWURF', 11.5, 11.3, 1); txt('ENTWURF - NICHT FERTIGEN\nStiftleisten nach x_core V3.0\nMARK DUPRAU CC BY-NC-SA 4.0', 14.6, 38.5, 1, K.B_SilkS)
K.ZONE_FILLER(b).Fill(b.Zones()); b.Save(PROJ + '.kicad_pcb')
