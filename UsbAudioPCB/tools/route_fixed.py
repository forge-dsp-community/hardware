# Hand-laid copper: the USB high-speed pairs (all on B over the GND field of In2, no vias), the ground vias along
# them and under the hub. Coordinates in board mm. Everything else is laid by tools/router.
#   python3 tools/route_fixed.py UsbAudioPCB.kicad_pcb
import sys, math
import pcbnew
W = 0.25
TRACKS = {
    # hub upstream port - choke
    'USB.UP.DM': [[(34.25, 20.75), (34.25, 21.05), (34.55, 21.35), (37.65, 21.35), (37.85, 21.15), (38.25, 21.15)]],
    'USB.UP.DP': [[(33.75, 20.75), (33.75, 21.35), (34.15, 21.75), (37.65, 21.75), (37.85, 21.95), (38.25, 21.95)]],
    # choke - ESD (the lines run through its pads) - USB-B socket
    'USB.B.DM': [[(40.15, 21.15), (40.55, 21.15), (40.75, 21.35), (42.95, 21.35), (43.45, 20.85), (43.45, 19.62), (43.25, 19.42), (43.25, 18.05),
                  (44.85, 16.45), (44.85, 15.0), (45.059, 14.784)]],
    'USB.B.DP': [[(40.15, 21.95), (40.55, 21.95), (40.75, 21.75), (43.116, 21.75), (43.85, 21.016), (43.85, 20.05), (44.15, 19.75), (44.15, 19.62),
                  (44.35, 19.42), (44.35, 17.72), (46.2, 15.87), (46.2, 13.5), (45.485, 12.784), (45.059, 12.784)]],
    # hub port 1 - XMOS
    'USB.1.DP': [[(31.05, 19.05), (30.45, 19.05), (30.4, 19.1), (25.6, 19.1), (22.04, 15.54), (19.9, 15.54)]],
    'USB.1.DM': [[(31.05, 19.55), (30.45, 19.55), (30.4, 19.5), (25.434, 19.5), (21.974, 16.04), (19.9, 16.04)]],
}
GND_VIAS = [(40.75, 18.82), (32.4, 18.2), (33.6, 18.2), (33.0, 18.8), (32.4, 19.4), (33.6, 19.4), (24.9, 17.15), (27.2, 18.4), (23.7, 18.6), (35.4, 22.4), (38.9, 22.6),
            (42.0, 20.6), (42.4, 19.0), (44.4, 20.6), (42.0, 22.4), (43.8, 18.3)]
# supply path of the XMOS: several vias at the load switch and at the buck converter
POWER = [('XMOS.1V0', 0.8, [(36.45, 14.6), (36.6, 16.0)]), ('XMOS.1V0', 0.5, [(36.45, 12.7), (37.7, 12.7)]), ('XMOS.1V0', 0.5, [(36.45, 13.5), (37.7, 13.5)]),
         ('XMOS.1V0', 0.5, [(36.45, 14.3), (37.7, 14.3)]), ('+3V3', 0.5, [(31.15, 1.2), (30.4, 1.2), (30.4, 1.9), (31.15, 1.9)]),
         ('XMOS.3V3', 0.5, [(31.15, 4.3), (30.5, 4.3), (30.5, 4.95)])]
POWER_VIAS = [('XMOS.1V0', (37.7, 12.7)), ('XMOS.1V0', (37.7, 13.5)), ('XMOS.1V0', (37.7, 14.3)), ('+3V3', (30.4, 1.2)), ('+3V3', (30.4, 1.9)),
              ('XMOS.3V3', (30.5, 4.3)), ('XMOS.3V3', (30.5, 4.95))]
V33_VIAS = [(39.4, 13.9), (40.4, 13.9), (39.4, 14.9), (40.4, 14.9), (36.8, 23.1), (37.5, 23.1), (38.2, 23.1)]      # both ends of the +3V3 bridge on F
# kept free of other tracks on B (router only): choke with both pairs, ESD part, crystal
KEEP_B = [[(33.4, 20.9), (42.9, 20.9), (42.9, 16.9), (44.4, 15.6), (46.5, 15.6), (46.5, 16.4), (44.6, 18.2), (44.6, 21.4), (43.4, 22.3), (33.4, 22.3)],
          [(25.1, 19.9), (29.3, 19.9), (29.3, 23.1), (25.1, 23.1)], [(20.4, 15.3), (22.3, 15.3), (25.7, 18.8), (30.5, 18.8), (30.5, 19.8), (25.2, 19.8), (21.8, 16.3), (20.4, 16.3)]]
# no foreign vias in the neck of the 1.0 V plane between XMOS and buck converter (router only)
KEEP_VIA = [[(19.2, 11.9), (31.0, 11.9), (31.0, 13.6), (19.2, 13.6)]]
# straps, reset and VBUS divider of the hub (right side of IC115), its supply pins: (net, layer, width, line)
HUB = [('HUB.CFG_SEL', 'B', .15, [(34.95, 17.55), (35.5, 17.55), (35.5, 18.05), (34.95, 18.05)]), ('HUB.CFG_SEL', 'B', .15, [(35.5, 17.55), (35.97, 17.55)]),
       ('HUB.CFG_SEL', 'F', .15, [(35.97, 17.55), (35.6, 17.55), (35.41, 17.36)]),
       ('HUB.RST', 'B', .15, [(34.95, 18.55), (36.2, 18.55), (36.5, 18.25), (37.07, 18.25), (37.07, 17.94), (37.3, 17.71), (38.86, 17.71), (39.09, 17.94), (39.09, 18.25)]),
       ('HUB.VBUS_DET', 'B', .15, [(34.95, 19.05), (36.2, 19.05), (36.55, 19.4), (37.04, 19.4), (37.04, 19.74), (37.25, 19.95), (38.88, 19.95), (39.09, 19.74), (39.09, 19.4)]),
       ('HUB.NON_REM0', 'B', .15, [(34.95, 19.55), (35.75, 19.55), (35.95, 19.6)]),
       ('HUB.NON_REM0', 'F', .15, [(35.95, 19.6), (35.3, 20.25), (35.3, 20.89), (34.59, 21.6)]),
       ('+3V3', 'B', .3, [(34.95, 20.05), (35.6, 20.05), (36.05, 20.5), (36.62, 20.5)]), ('+3V3', 'F', .4, [(36.05, 20.5), (36.9, 20.5)]),
       ('+3V3', 'F', .4, [(35.61, 21.6), (36.9, 21.6)])]
HUB_VIAS = [('HUB.CFG_SEL', (35.97, 17.55)), ('HUB.NON_REM0', (35.95, 19.6)), ('+3V3', (36.05, 20.5))]
GND_STUBS = [((38.03, 18.25), (38.03, 19.4)), ((38.03, 18.82), (40.75, 18.82)), ((43.8, 18.775), (43.8, 18.3))]     # SC102
if __name__ == '__main__':
    b = pcbnew.LoadBoard(sys.argv[1]); mm = pcbnew.FromMM; V = lambda p: pcbnew.VECTOR2I(mm(100 + p[0]), mm(100 + p[1]))
    for net, lines in TRACKS.items():
        for l in lines:
            for a, c in zip(l, l[1:]):
                t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu); t.SetWidth(mm(W)); t.SetNet(b.FindNet(net)); t.SetLocked(True); b.Add(t)
        print(net, 'length %.2f mm' % sum(math.dist(a, c) for l in lines for a, c in zip(l, l[1:])))
    for net, w, l, lay in [(n, w, l, 'B') for n, w, l in POWER] + [(n, w, l, y) for n, y, w, l in HUB]:
        for a, c in zip(l, l[1:]):
            t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu if lay == 'B' else pcbnew.F_Cu); t.SetWidth(mm(w)); t.SetNet(b.FindNet(net)); t.SetLocked(True); b.Add(t)
    for a, c in GND_STUBS:
        t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu); t.SetWidth(mm(0.2)); t.SetNet(b.FindNet('GND')); t.SetLocked(True); b.Add(t)
    for net, p in [('GND', p) for p in GND_VIAS] + [('+3V3', p) for p in V33_VIAS] + POWER_VIAS + HUB_VIAS:
        v = pcbnew.PCB_VIA(b); v.SetPosition(V(p)); v.SetWidth(mm(0.5)); v.SetDrill(mm(0.25)); v.SetNet(b.FindNet(net)); v.SetLocked(True); b.Add(v)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(sys.argv[1])
