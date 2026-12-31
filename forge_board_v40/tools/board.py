"""Grundplatine V4.0 (FORGE_BASE_II, Serie 96): Bauteile und Netze nach dem Original-Schaltplan (einzige Quelle für Schaltplan und Platine)."""
import math
from fp import F, two, dual, quad, hdr, pad, line, circ, box
NAME, LIB = 'forge_board_v40', 'forge_board'
TITLE, REV, PAPER = 'Grundplatine V4.0, Nachbau', '4.0', 'A3'
SRC, PREFIX = 'board/V40', 'FORGE_BASE_II'
LAYERS = {'F.Cu': 'TOP', 'In1.Cu': 'ROUTE2', 'In2.Cu': 'ROUTE3', 'B.Cu': 'BOTTOM'}
ORG = (116.5, 101.5); PX = 11.811
mm = lambda x, y: (round((x - ORG[0]) / PX, 3), round((y - ORG[1]) / PX, 3))
at = lambda x, y, r=None: (*mm(x, y), r)
Q = lambda v: round(v / PX, 3)
# ---- Umriss: Platte, Ausschnitt für die Wandlerkarte mit den Schlitzen der Eingangs- und Ausgangskarten, Schlitz MCLK
IN_X = [1421.5 + 90 * i for i in range(6)]; OUT_X = [1451.5 + 120 * i for i in range(4)]; R_ = 11
o = [mm(1298.5, 465)]
for x in IN_X: o += [mm(x - R_, 465), mm(x - R_, 326.5), ('arc', mm(x, 315.5), mm(x + R_, 326.5)), mm(x + R_, 465)]
o += [mm(1926.5, 465), mm(1926.5, 1130)]
for x in OUT_X[::-1]: o += [mm(x + R_, 1130), mm(x + R_, 1316.5), ('arc', mm(x, 1327.5), mm(x - R_, 1316.5)), mm(x - R_, 1130)]
o += [mm(1298.5, 1130)]
OUTLINE = [[mm(*q) for q in ((116.5, 101.5), (2006.5, 101.5), (2006.5, 1510), (116.5, 1510))], o,
           [mm(907.5, 860), ('arc', mm(918.5, 849), mm(929.5, 860)), mm(929.5, 1022.5), ('arc', mm(918.5, 1033.5), mm(907.5, 1022.5))]]
SIZE = mm(2008, 1511)
# ---- Gehäuse
F('L-SRR1260', two(10.0, 3.3, 5.7), (12.5, 12.5), 'Inductor_SMD.3dshapes/L_Bourns_SRR1260.step', 'Speicherdrossel Bourns SRR1260', silk='corners')
F('R1210', two(2.8, 1.65, 2.7), (3.2, 2.6), 'Resistor_SMD.3dshapes/R_1210_3225Metric.step', 'Widerstand oder Ferrit 1210')
F('R1206', two(2.8, 1.65, 1.8), (3.2, 1.6), 'Resistor_SMD.3dshapes/R_1206_3216Metric.step', 'Widerstand 1206')
F('C1206', two(2.8, 1.65, 1.8), (3.2, 1.6), 'Capacitor_SMD.3dshapes/C_1206_3216Metric.step', 'Kondensator 1206')
F('F1206', two(2.8, 1.65, 1.8), (3.2, 1.6), 'Resistor_SMD.3dshapes/R_1206_3216Metric.step', 'Sicherung 1206')
F('D-SMB', two(4.3, 2.2, 2.6), (4.6, 3.6), 'Diode_SMD.3dshapes/D_SMB.step', 'Diode SMB, Pad 1 = Kathode', 'bar')
F('R2512', two(5.6, 1.95, 3.3), (6.3, 3.2), 'Resistor_SMD.3dshapes/R_2512_6332Metric.step', 'Widerstand 2512')
F('D-SMA', two(4.1, 2.1, 2.2), (4.4, 2.7), 'Diode_SMD.3dshapes/D_SMA.step', 'Diode SMA, Pad 1 = Kathode', 'bar')
F('LED0805', two(2.03, 1.15, 1.15), (2.0, 1.25), 'LED_SMD.3dshapes/LED_0805_2012Metric.step', 'LED 0805, Pad 1 = Kathode', 'bar')
for q in ('gruen', 'gelb', 'rot'): F('LED-3MM-' + q, [pad(1, -1.27, 0, 1.6, 1.6, 'tht', .8, 'rect'), pad(2, 1.27, 0, 1.6, 1.6, 'tht', .8, 'circle')], (3.8, 3.8), '${KIPRJMOD}/forge_board.3dshapes/LED-3mm-%s.wrl' % q, 'LED 3 mm, Pad 1 = Kathode', attr='tht', extra=circ('F.SilkS', 0, 0, 2.25))
for d, p, w, a in ((14, 5.08, 2.6, ''), (10, 5.08, 2.6, ''), (10, 5.08, 2.6, '-P'), (8, 3.5, 1.7, ''), (6.3, 2.54, 1.55, '-P')):   # -P: Polymer, blanker Becher
    F('ELKO-%g%s' % (d, a), [pad(1, -p / 2, 0, w, w, 'tht', 1.0 if w > 2 else .8, 'roundrect', .3), pad(2, p / 2, 0, w, w, 'tht', 1.0 if w > 2 else .8, 'rect')], (d - 1 if d > 13 else d, d - 1 if d > 13 else d), '${KIPRJMOD}/forge_board.3dshapes/Elko-%g%s.wrl' % (d, a), 'Elko stehend%s, D %g mm, Raster %g mm, Pad 1 = Plus' % (' (Polymer)' if a else '', d, p), 'plus', attr='tht', extra=circ('F.SilkS', 0, 0, d / 2))
F('SOT-23', [pad(1, -1.1, -.96, 1.35, 1.0), pad(2, -1.1, .96, 1.35, 1.0), pad(3, 1.1, 0, 1.35, 1.0)], (1.3, 2.9), 'Package_TO_SOT_SMD.3dshapes/SOT-23.step', 'SOT-23', silk='sides')
F('SOT-363', dual(6, .65, .85, .95, .4), (1.25, 2.0), 'Package_TO_SOT_SMD.3dshapes/SOT-363_SC-70-6.step', 'SOT-363', 'dot')
F('SOT-89', [pad(1, -1.5, 2.0, .75, 1.4), pad(2, 0, 2.0, .75, 1.4), pad(3, 1.5, 2.0, .75, 1.4), pad(2, 0, -1.35, 2.1, 2.9, shape='rect')], (4.5, 2.5), 'Package_TO_SOT_SMD.3dshapes/SOT-89-3.step', 'SOT-89-3, Fahne an Pad 2', silk='sides', rot=(0, 0, 270))
F('SOIC-8W', dual(8, 1.27, 3.3, 2.3, .75), (5.3, 5.3), 'Package_SO.3dshapes/SOIC-8_5.3x5.3mm_P1.27mm.step', 'SOIC-8 5,3 mm breit (208 mil)', 'dot', silk='sides')
F('SOIC-16', dual(16, 1.27, 3.22, 1.15, .6), (4.4, 10.3), 'Package_SO.3dshapes/SOIC-16_4.55x10.3mm_P1.27mm.step', 'SOIC-16 4,4 mm breit', 'dot')
F('HTSSOP-14-EP', dual(14, .65, 2.96, 1.55, .4) + [pad(15, 0, 0, 3.0, 4.0, shape='rect')], (4.4, 5.0), 'Package_SO.3dshapes/Texas_HTSSOP-14-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask3.155x3.255mm.step', 'HTSSOP-14 mit Kühlfläche (TI PWP)', 'dot')
F('TSSOP-38-EP', dual(38, .5, 2.88, 1.2, .3) + [pad(39, 0, 0, 3.05, 5.08, shape='rect')], (4.4, 9.7), 'Package_SO.3dshapes/TSSOP-38_4.4x9.7mm_P0.5mm.step', 'TSSOP-38 4,4x9,7 mm mit Kühlfläche (TI DCP)', 'dot', silk='sides')
KREUZ = lambda a, b, c: [(-a, -b), (-c, -b), (-c, -c), (-b, -c), (-b, -a), (b, -a), (b, -c), (c, -c), (c, -b), (a, -b), (a, b), (c, b), (c, c), (b, c), (b, a), (-b, a), (-b, c), (-c, c), (-c, b), (-a, b)]
F('TQFP-64', quad(64, .8, 7.7, 1.5, .5), (14, 14), 'Package_QFP.3dshapes/TQFP-64_14x14mm_P0.8mm.step', 'TQFP-64 14x14 mm, Raster 0,8 mm', silk='corners', extra=circ('F.SilkS', -5.9, -5.9, .4), crtyd=KREUZ(8.5, 6.3, 7.05))
F('LQFP-48', quad(48, .5, 4.15, 1.4, .28), (7, 7), 'Package_QFP.3dshapes/LQFP-48_7x7mm_P0.5mm.step', 'LQFP-48 7x7 mm, Raster 0,5 mm', silk='corners', extra=circ('F.SilkS', -2.6, -2.6, .3), crtyd=KREUZ(4.9, 2.95, 3.55))
F('HVQFN-16', quad(16, .5, 1.5, .85, .28) + [pad(17, 0, 0, 1.45, 1.45, shape='rect')], (3, 3), 'Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm.step', 'HVQFN-16 3x3 mm (SOT758-1)', 'dot')
F('RN-4x1206', dual(8, 1.27, 1.06, 1.1, .75), (3.2, 5.1), 'Resistor_SMD.3dshapes/R_Array_Convex_4x1206.step', 'Widerstandsnetzwerk 4x, Raster 1,27 mm (CTS 743C083)', 'dot')
F('RN-4x0603', dual(8, .8, .78, .78, .5), (1.6, 3.2), 'Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step', 'Widerstandsnetzwerk 4x0603', 'dot')
F('RN-2x0603', dual(4, .8, .78, .8, .55), (1.6, 1.6), 'Resistor_SMD.3dshapes/R_Array_Convex_2x0603.step', 'Widerstandsnetzwerk 2x0603', 'dot')
F('U.FL-Q', [pad(1, 1.35, 0, 1.0, 1.05, shape='rect'), pad(2, 0, -1.23, 2.35, 1.15, shape='rect'), pad(2, 0, 1.23, 2.35, 1.15, shape='rect')], (2.6, 2.6), 'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step', 'U.FL Hirose U.FL-R-SMT-1, Pads wie Original')
F('OSZI-5032', [pad(1, -1.29, 1.18, 1.75, 1.6), pad(2, 1.29, 1.18, 1.75, 1.6), pad(3, 1.29, -1.18, 1.75, 1.6), pad(4, -1.29, -1.18, 1.75, 1.6)], (5.0, 3.2), 'Oscillator.3dshapes/Oscillator_SMD_EuroQuartz_XO53-4Pin_5.0x3.2mm.step', 'Quarzoszillator 5,0x3,2 mm (Abracon ASF1)', silk='sides', extra=circ('F.SilkS', -2.75, 1.7, .1, .1, 'yes'))
F('TRIM-SMD', [pad(1, -2.54, -2.15, 1.2, 3.0, shape='rect'), pad(2, 0, 2.35, 1.2, 3.0, shape='rect'), pad(3, 2.54, -2.15, 1.2, 3.0, shape='rect')], (6.9, 4.9), '${KIPRJMOD}/forge_board.3dshapes/Trimmer.wrl', 'Trimmer SMD stehend, Schraube oben (Bourns 3269W)', silk='box')
F('SJ2', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, offen', attr='jp', crtyd=())
F('SJ2-zu', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, ab Werk geschlossen (Steg auftrennbar)', attr='jp', tie='1, 2', extra=line('F.Cu', (-.22, 0), (.22, 0), .2), crtyd=())
for n, a, b in (('2x03', 2, 3), ('1x04', 1, 4)):
    F('STL-' + n, hdr(a, b, 2.54, 1.0, 1.6, 'row'), (2.54 * a, 2.54 * b), 'Connector_PinHeader_2.54mm.3dshapes/PinHeader_%s_P2.54mm_Vertical.step' % n, 'Stiftleiste %s, Raster 2,54 mm' % n, attr='tht', silk='box', off=(-(a - 1) * 1.27, (b - 1) * 1.27, 0))
for n, b in (('2x02', 2), ('2x04', 4), ('2x06', 6)):
    F('BUL-' + n, hdr(2, b, 2.54, 1.0, 1.6, 'row'), (5.08, 2.54 * b), 'Connector_PinSocket_2.54mm.3dshapes/PinSocket_%s_P2.54mm_Vertical.step' % n, 'Buchsenleiste %s, Raster 2,54 mm' % n, attr='tht', silk='box', off=(1.27, (b - 1) * 1.27, 0))
def legende():                                          # O/B/I neben JP1, Punkte wie im Bestückungsdruck (5-fach vergrößerter Ausschnitt ab 740, 310)
    z = lambda x, y: (round(-(y / 5 + 310 - 384) / 11.811, 3), round((x / 5 + 740 - 899) / 11.811, 3)); l = lambda w, *p: ''.join(line('F.SilkS', z(*a), z(*b), w) for a, b in zip(p, p[1:]))
    o = l(.15, (258, 422), (277, 422), (288, 433), (288, 451), (277, 462), (258, 462), (247, 451), (247, 433), (258, 422)) + l(.15, (247, 522), (247, 563), (268, 563), (275, 556), (275, 548), (268, 542), (247, 542)) + l(.15, (247, 522), (266, 522), (273, 528), (273, 536), (266, 542)) + l(.15, (252, 617), (252, 658))
    for a, b in (((310, 420), (310, 464)), ((355, 464), (400, 464)), ((445, 420), (445, 464)), ((310, 517), (310, 564)), ((355, 564), (400, 564)), ((398, 517), (445, 564)), ((310, 615), (355, 615)), ((310, 659), (355, 659)), ((398, 659), (445, 659))): o += l(.28, a, b)
    return o + ''.join(circ('F.SilkS', *z(*p), .1, .14, 'yes') for p in ((352, 420), (398, 420), (352, 517), (445, 517), (398, 615), (445, 615)))
F('LOETFELD-2x04', hdr(2, 4, 2.54, 1.0, 1.6, 'row'), (5.08, 10.16), '${KIPRJMOD}/forge_board.3dshapes/Drahtbruecken-I.wrl', 'Lötfeld 2x4 für Drahtbrücken, keine Stiftleiste. Ab Werk 2-4, 1-3, 5-7', attr='thtjp', silk='box', extra=legende())
for n, b in (('2x05', 5), ('2x03', 3)):
    F('WTL-' + n, hdr(2, b, 2.54, 1.0, 1.6, 'row'), (5.08, 2.54 * b), '${KIPRJMOD}/forge_board.3dshapes/Wanne-2x05.wrl' if b == 5 else '${KIPRJMOD}/forge_board.3dshapes/Stiftleiste-unten.wrl', 'Wannenstecker 2x05 abgewinkelt, Raster 2,54 mm, Gehäuse 15 mm breit' if b == 5 else 'Stiftleiste %s abgewinkelt, von unten bestückt, Raster 2,54 mm' % n, attr='tht', off=(0, 0, 0))
F('SJ3-23', [pad(1, -1.1, 0, .5, 1.1), pad(2, 0, 0, 1.35, 1.1), pad(3, 1.1, 0, .5, 1.1)], (2.8, 1.2), None, 'Lötbrücke 3-fach, 2-3 ab Werk geschlossen (Steg auftrennbar)', attr='jp', tie='2, 3', extra=line('F.Cu', (.4, 0), (1.0, 0), .2), crtyd=())
F('STL2-2x03', hdr(2, 3, 2.0, .8, 1.35, 'row'), (4.0, 6.0), '${KIPRJMOD}/forge_board.3dshapes/Buchsenleiste-2x03-2mm.wrl', 'Buchsenleiste 2x03, Raster 2,0 mm, Höhe 4,5 mm', attr='tht', silk='box')
F('KL-1x04-381', [pad(i + 1, (i - 1.5) * 3.81, 0, 1.6, 3.1, 'tht', 1.1, 'rect' if i == 0 else 'oval') for i in range(4)], (16.2, 9.2), '${KIPRJMOD}/forge_board.3dshapes/Stiftwanne-4.wrl', 'Stiftwanne 1x04 abgewinkelt, Raster 3,81 mm', attr='tht', center=(0, -3.6), silk='', crtyd=())
TO = lambda n, w: [pad(i + 1, (i - 1) * 2.54, 0, w, 2.6, 'tht', 1.05, 'rect' if i == 0 else 'oval') for i in range(3)]
F('TO-220-3', TO(3, 1.6), (10.2, 4.5), 'Package_TO_SOT_THT.3dshapes/TO-220-3_Vertical.step', 'TO-220-3 stehend, zum Kühlkörper', attr='tht', off=(-2.54, 0, 0), center=(0, -.95))
F('TO-220-3L', TO(3, 1.6), (10.2, 20.5), 'Package_TO_SOT_THT.3dshapes/TO-220-3_Vertical.step', 'TO-220-3, liegt flach auf der Unterseite', attr='tht', off=(-2.54, 0, 2.5), rot=(-90, 0, 0), center=(0, 11), silk='')
F('TO-220-5', [pad(i + 1, (i - 2) * 1.75, 0 if i % 2 else 1.78, 1.3, 2.4, 'tht', .85, 'rect' if i == 0 else 'oval') for i in range(5)], (10.4, 18.5), 'Package_TO_SOT_THT.3dshapes/TO-220-5_P3.4x3.7mm_StaggerOdd_Lead3.8mm_Vertical.step', 'TO-220-5, liegt flach auf der Unterseite', attr='tht', off=(-3.5, -1.78, -2.9), rot=(-90, 0, 0), center=(0, 12.3), silk='')
F('SIP-8', [pad(n, 0, (n - 4.5) * 2.54, 2.6, 1.4, 'tht', 1.0, 'rect' if n == 1 else 'oval') for n in (1, 2, 3, 5, 6, 7, 8)], (9.65, 22.8), '${KIPRJMOD}/forge_board.3dshapes/SIP-8.wrl', 'DC/DC-Wandler SIP-8 (WRA_S-3W)', attr='tht', center=(-2.23, 0))
F('DIL-24-DCDC', [pad(n, -7.62, (n - 6.5) * 2.54, 2.3, 1.2, 'tht', .8, 'rect' if n == 1 else 'oval') for n in (1, 2, 3, 4, 9, 10, 11, 12)] + [pad(n, 7.62, (18.5 - n) * 2.54, 2.3, 1.2, 'tht', .8, 'oval') for n in (13, 14, 15, 16, 21, 22, 23, 24)], (20.3, 31.8), '${KIPRJMOD}/forge_board.3dshapes/DCW08.wrl', 'DC/DC-Wandler DIL-24 (Mean Well DCW08)', attr='tht')
F('TOSLINK', [pad(1, -2.54, 0, 1.3, 1.3, 'tht', .8, 'rect'), pad(2, 0, 0, 1.3, 1.3, 'tht', .8, 'circle'), pad(3, 2.54, 0, 1.3, 1.3, 'tht', .8, 'circle'), pad(4, -2.54, -2.71, 1.6, 1.6, 'tht', 1.0, 'circle'), pad(5, 2.54, -2.71, 1.6, 1.6, 'tht', 1.0, 'circle')] + [pad('', x, -5.25, 1.8, 1.8, 'npth', 1.8, 'circle') for x in (-2.79, 2.79)], (9.7, 13.6), '${KIPRJMOD}/forge_board.3dshapes/Toslink.wrl', 'Toslink-Buchse mit Klappe, liegend', attr='tht', center=(0, -5.5), silk='')
F('CINCH-DUAL', [pad(1, -6.98, 0, 2.6, 5.1, 'tht', (2.1, 2.1), 'oval'), pad(2, -11.09, 5.04, 1.7, 1.7, 'tht', 1.1, 'circle'), pad(3, 6.98, 0, 2.6, 5.1, 'tht', (2.1, 2.1), 'oval'), pad(4, 2.88, 5.04, 1.7, 1.7, 'tht', 1.1, 'circle')] + [pad('', x, 0, 2.2, 3.65, 'npth', (2.2, 3.65), 'oval') for x in (-11.65, 11.65)], (25.4, 14), '${KIPRJMOD}/forge_board.3dshapes/Cinch-Doppel.wrl', 'Doppel-Cinch-Buchse, liegend', attr='tht', center=(0, -1.6), silk='', crtyd=())
F('TL2201', [pad(3 * j + i + 1, (i - 1) * 2.5, (j - .5) * 5.34, 1.3, 2.3, 'tht', .8, 'rect' if i + j == 0 else 'oval') for j in (0, 1) for i in range(3)], (8.5, 8.5), '${KIPRJMOD}/forge_board.3dshapes/TL2201.wrl', 'Druckschalter E-Switch TL2201 (2x UM)', attr='tht', silk='box')
RJ = {}
for j, x0 in ((0, 224), (1, 410)):
    for k in range(4): RJ['%d-%d' % (j + 1, 8 - 2 * k)] = (x0 + 24 * k, 1429); RJ['%d-%d' % (j + 1, 7 - 2 * k)] = (x0 + 12 + 24 * k, 1450)
for n, x in zip(('1-L1A', '1-L1K', '1-L2A', '1-L2K', '2-L1A', '2-L1K', '2-L2A', '2-L2K'), (185, 212, 320, 347, 371, 398, 506, 533)): RJ[n] = (x, 1372)
F('RJ45-DUAL', [pad(n, Q(x - 359), Q(y - 1440), 1.45 if 'L' not in n else 1.5, 1.45 if 'L' not in n else 1.5, 'tht', .9, 'circle') for n, (x, y) in RJ.items()] + [pad('SH', s * 16.0, 0, 2.1, 2.1, 'tht', 1.6, 'circle') for s in (-1, 1)] + [pad('', s * 14.22, 3.43, 3.25, 3.25, 'npth', 3.25, 'circle') for s in (-1, 1)], (32, 21), '${KIPRJMOD}/forge_board.3dshapes/RJ45-Doppel.wrl', 'Doppel-RJ45-Buchse mit LEDs', attr='tht', center=(0, 3.2), silk='', crtyd=())
q = []
for k in range(16): q.append(pad(k + 1, 1.5 if k % 2 == 0 else -1.44, (7.5 - k) * .5, 1.1 if k % 2 == 0 else 1.4, .3))
F('FFC-16', q + [pad('MP', x, y * 4.79, 1.9, .9) for x in (-1.35, 1.35) for y in (-1, 1)], (4.6, 11.5), '${KIPRJMOD}/forge_board.3dshapes/FFC-16-stehend.wrl', 'FFC-Buchse 16-polig, Raster 0,5 mm, stehend (Hirose FH12-16S-0.5SV)', silk='')
q = []                                                  # gemeinsame Pads mit der Wandlerkarte: halbe Bohrungen an der Kante, dazu Pads nach links
for k in range(20): q += [dict(pad(k + 1, .17, (9.5 - k) * 2.0, 1.4, 1.4, 'tht', .6, 'circle'), cast=1), dict(pad(k + 1, -.68, (9.5 - k) * 2.0 + .68, .95, .75, 'smdF', shape='oval'), a=45)]
F('KANTE-1x20', q, None, desc='Kantenanschluss 1x20, Raster 2,0 mm, halbe Bohrungen zur Wandlerkarte, darin die Buchsenleiste für die DSP-Karte', attr='jp')
def slot(name, L, R, desc):
    """Schlitz für eine Steckkarte: Pads auf der Unterseite; Ursprung = Schlitzmitte oben (px-Maße)"""
    F(name, [pad(n, Q(x), Q(y), Q(w), Q(h), 'smdB', shape='rect') for n, x, y, w, h in L + R], None, desc=desc, attr='jp')
slot('SCHLITZ-EIN', [(1, -21, 8, 14, 12.5), (2, -21, 32, 14, 12.5), (3, -21, 62, 14, 14.5), (4, -21, 92, 14, 14.5), (5, -21, 122, 14, 14.5)], [(6, 21, 62, 14, 14.5), (7, 21, 92, 14, 14.5), (8, 21, 122, 14, 14.5)], 'Schlitz für eine Eingangskarte')
slot('SCHLITZ-AUS', [(n, -20.5, y, 14, h) for n, y, h in ((1, 1147.5 - 1177.5, 14.5), (2, 0, 14.5), (3, 30, 14.5), (4, 60, 12.5), (5, 84, 12.5), (6, 108, 12.5), (7, 132, 12.5))], [(8, 21.5, -30, 14, 14.5), (9, 21.5, 0, 14, 14.5), (10, 21.5, 30, 14, 14.5)], 'Schlitz für eine Ausgangskarte')
slot('SCHLITZ-MCLK', [(3, -20, -44.5, 13, 14.5), (9, -20, 46, 13, 14.5)], [(n, 21, y - 942, w, h) for n, y, w, h in ((1, 870.5, 14, 14.5), (2, 897.5, 14, 14.5), (4, 915.5, 10, 6.5), (5, 928.5, 10, 6.5), (6, 942.5, 10, 6.5), (7, 955.5, 10, 6.5), (8, 969.5, 10, 6.5), (10, 987.5, 14, 14.5), (11, 1014.5, 14, 14.5))], 'Schlitz für die Taktplatine')
F('AUFLAGE', [dict(pad(1, 0, 0, 2.4, 2.4, 'tht', 1.95, 'rect'), cast=1)], None, desc='Eckpad zur Wandlerkarte', attr='jp')
F('RAND-2', [dict(pad(1, 0, y, 1.4, 1.4, 'tht', .7, 'circle'), cast=1) for y in (-.762, .762)], None, desc='zwei halbe Bohrungen zur Wandlerkarte', attr='jp')
F('RAND-1', [dict(pad(1, 0, 0, 1.4, 1.4, 'tht', .7, 'circle'), cast=1)], None, desc='halbe Bohrung zur Wandlerkarte', attr='jp')
F('M3-GND', [pad(1, 0, 0, 4.7, 4.7, 'tht', 3.2, 'circle')], None, desc='Befestigung M3, mit Masse verbunden', attr='jp')
F('LOETPUNKT', [pad(1, 0, 0, 1.7, 1.7, 'tht', 1.1, 'circle')], None, desc='Lötpunkt für einen Draht', attr='jp')
F('LOCH-3.2', [pad('', 0, 0, 3.2, 3.2, 'npth', 3.2, 'circle')], (6, 6), None, 'Befestigungsloch M3', attr='jp', crtyd=())
F('MASSEDRAHT', [pad(1, 0, 0, 2.3, 2.3, 'tht', 1.6, 'rect')], None, '${KIPRJMOD}/forge_board.3dshapes/Massedraht.wrl', 'Bohrung für den 1,4 mm dicken Massedraht zur Aufsatzplatine', attr='jp')
F('GEHAEUSEMASSE', [pad(1, 0, 0, 7.4, 7.7, shape='rect')], None, desc='Lötfläche für den Draht zum Gehäuse', attr='jp')
NOREF = ('AUFLAGE', 'RAND-1', 'RAND-2', 'LOCH-3.2')
# ---- Bauteile
PARTS = []; NEAR = {}
F_ = {'ELKO-14': 'CP', 'ELKO-10': 'CP', 'ELKO-8': 'CP', 'ELKO-10-P': 'CP', 'ELKO-6.3-P': 'CP', 'LED0805': 'LED', 'LED-3MM-gruen': 'LED', 'LED-3MM-gelb': 'LED', 'LED-3MM-rot': 'LED', 'D-SMA': 'DS', 'D-SMB': 'DS', 'L-SRR1260': 'L', 'SJ2': 'SJ2', 'SJ2-zu': 'SJ2'}
def P(ref, value, fp, nets, mpn='', at=None, side='F', near=None, **k):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, nets={str(i + 1): n for i, n in enumerate(nets)} if not isinstance(nets, dict) else nets, mpn=mpn, at=at, sym=F_.get(fp) or ('L' if ref == 'L101' else 'SI' if ref[:2] == 'F-' else 'FB' if 'Ferrit' in value or '600R' in value else 'C' if ref[0] == 'C' and ref != 'CR-OZ-2' else 'R'), **k))
    if near: NEAR[ref] = near
MP = {'100nF': 'GRM21BR71H104KA01L', '10uF': 'GRM21BR61E106KA73L', '1uF': 'GRM21BR71H105KA12L', '4,7uF': 'GRM21BR61C475KA88L', '10nF': 'GRM216R71H103KA01D', '1nF': 'GRM2165C1H102JA01D', '82nF': 'GRM21BR71H823KA01L'}
def Rs(ref, v, a, b, near=None, z='0805', **k): P(ref, v, 'R' + z, (a, b), 'RC%sFR-07%sL' % (z, v) if v != '0R0' else 'RC%sJR-070RL' % z, near=near, **k)
def Cs(ref, v, a, b='GND', near=None, z='0805', **k): P(ref, v, 'C' + z, (a, b), {'0603100nF': 'GRM188R71C104KA01D', '06031uF': 'GRM188R61C105KA93D'}.get(z + v, MP.get(v, '')), near=near, **k)
def Fb(ref, a, b, near=None, z='0805', **k): P(ref, '600R@100MHz' if z in ('0805', '0603') else 'Ferrit', 'L' + z, (a, b), {'0805': 'BLM21AG601SN1D', '0603': 'BLM18AG601SN1D'}.get(z, ''), near=near, **k)
# == 1 Prozessor ==
OPT = ['OPTION.%d' % i for i in range(1, 6)]
cpu = {1: 'GVOL2', 2: 'GVOL1', 3: 'GSW3', 4: 'GSW2', 5: 'GSW1', 6: 'EXT.CT7302.INT', 7: OPT[0], 8: OPT[1], 9: OPT[2], 10: OPT[3], 11: 'EXT.USB.DTR_DSR', 12: 'FIRMWARE.UPDATE', 13: 'CPU.PWR.CTRL.OUT', 14: 'GND', 15: '3V3', 16: 'I2C.1.SDA', 17: 'I2C.1.SCL', 18: 'EXT.USB.RX', 19: 'EXT.USB.TX', 20: 'EXT.BT.PAIRING', 21: 'EXT.BT.ON_OFF', 22: 'RTX.2.RX', 23: 'RTX.2.TX', 24: 'GND', 25: '3V3',
       26: 'EXT.USB.MICROSD', 27: 'EXT.DISPLAY.SPI.CS', 28: 'RTX.BT.RX', 29: 'RTX.BT.TX', 30: OPT[4], 31: 'EXT.DISPLAY.INT', 32: 'RTX.1.RX', 33: 'RTX.1.TX', 34: 'GND', 35: '3V3', 36: 'I2C.2.SDA', 37: 'I2C.2.SCL', 38: 'OVF-AD', 39: 'OVF-DA.LOCK', 40: 'EXT.USB.MICROSD.SPI.CS', 41: 'SPI.1.MOSI', 42: 'SPI.1.MISO', 43: 'SPI.1.SCK', 44: 'GND', 45: '3V3', 46: 'DSP.SELECT', 47: 'IMPG3', 48: 'IMPG2', 49: 'IMPG1', 50: '~{RST.2.DEVICES}', 51: '~{RST.1.DEVICES}', 52: 'GND', 53: '3V3', 54: 'CPU.PWR.CTRL.OFF', 55: 'CPU.PWR.CTRL.IN', 56: 'PDI-DATA', 57: 'PDI-CLK', 58: None, 59: None, 60: 'GND', 61: 'AVCC', 62: 'LED3', 63: 'LED2', 64: 'LED1'}
P('IC101', 'ATXMEGA-A3', 'TQFP-64', [cpu[i] for i in range(1, 65)], 'ATXMEGA256A3U-AU', at(712, 720.5, 315))
P('L101', '10uH', 'L0805', ('AVCC', '3V3'), 'LQM21FN100M70L'); Cs('C142', '100nF', 'AVCC')
for r in ('C106', 'C107', 'C108', 'C109', 'C141'): Cs(r, '100nF', '3V3', near='IC101')
Rs('R101', '10K', '3V3', 'PDI-CLK'); Rs('R114', '4K7', 'FIRMWARE.UPDATE', 'GND')
P('X-PDI', '2x03', 'STL-2x03', ['PDI-DATA', '3V3', None, None, 'PDI-CLK', 'GND'], '', at(731, 486, 270))
for i, (r, c, x) in enumerate((('LED103', 'grün', 605), ('LED102', 'gelb', 662), ('LED101', 'rot', 719))): P(r, c, 'LED-3MM-' + c.replace('ü', 'ue'), ('LED.K%d' % (3 - i), 'LED%d' % (3 - i)), '', at(x, 567, 270))
P('RN105', '4x120R', 'RN-4x0603', ['GND', 'GND', 'GND', None, None, 'LED.K1', 'LED.K2', 'LED.K3'], 'CAY16-121J4LF', at(551, 574, 0))
P('X-COM', '2x06', 'BUL-2x06', ['GND', 'GND', 'FIRMWARE.UPDATE', 'EXT.USB.MICROSD.SPI.CS', 'EXT.USB.TX', 'SPI.1.MOSI', 'EXT.USB.RX', 'SPI.1.SCK', 'EXT.USB.DTR_DSR', 'SPI.1.MISO', '3V3', 'EXT.USB.MICROSD'], '', at(610, 426, 0))
P('IC-DS-3', '24LC512', 'SOIC-8W', ['DS3.A0', 'GND', '3V3', 'GND', 'I2C.1.SDA', 'I2C.1.SCL', 'GND', '3V3'], '24LC512-I/SM', at(635.5, 1021, 90)); P('SJ-DS3', 'offen', 'SJ2', ('DS3.A0', '3V3'), at=at(617, 1087, 0), nobom=True); Cs('C105', '100nF', '3V3', near='IC-DS-3')
P('RN2', '2x2K2', 'RN-2x0603', ['~{RST.1.DEVICES}', '~{RST.2.DEVICES}', 'GND', 'GND'], 'CAY10-222J4LF', at(857, 702, 270))
P('X-EXT_AUDIO', '2x04', 'BUL-2x04', ['GND', '3V3', '~{RST.2.DEVICES}', 'EXT.BT.PAIRING', 'EXT.BT.ON_OFF', 'RTX.BT.RX', 'GND', 'RTX.BT.TX'], '', at(328, 819))
P('X105', 'FH12-16S-0.5SV', 'FFC-16', {**{str(i): 'GND' for i in range(1, 16, 2)}, '2': 'SPI.1.SCK', '4': 'SPI.1.MISO', '6': 'SPI.1.MOSI', '8': 'EXT.DISPLAY.SPI.CS', '10': 'I2C.2.SDA', '12': 'I2C.2.SCL', '14': 'EXT.DISPLAY.INT', '16': '3V3', 'MP': 'GND'}, 'FH12-16S-0.5SV(55)', at(712, 941.5, 0))
P('IC105', 'TLP291-4', 'SOIC-16', ['3V3', 'GSW.K1', '3V3', 'GSW.K2', '3V3', 'GSW.K3', '3V3', 'NT.PWR.CTRL.K', 'GND', 'CPU.PWR.CTRL.IN', 'GND', 'IMPG3', 'GND', 'IMPG2', 'GND', 'IMPG1'], 'TLP291-4(GB-TP,E)', at(776.5, 326.5, 0))
Cs('C104', '100nF', '3V3', at=at(760, 246), near='IC105')
for i, (r, c, x) in enumerate((('R116', 'C111', 'X8.9'), ('R117', 'C112', 'X8.8'), ('R115', 'C110', 'X8.7'))): X = (700, 649, 700)[i]; Y = (321, 321, 378)[i]; Rs(r, '270R', 'GSW.K%d' % (i + 1), x, at=at(X, Y, 180)); Cs(c, '100nF', 'GSW.K%d' % (i + 1), x, at=at(X, Y - 29, 180))
P('U$8', '2x05', 'WTL-2x05', ['X8.1', 'X8.2', 'X8.3', 'VOL1.X', 'VOL2.X', 'GND', 'X8.7', 'X8.8', 'X8.9', 'GND'], '', at(640, 205, 90))
P('D100', 'BAS16VY', 'SOT-363', ['GSW2', 'GSW1', 'GSW3', 'X8.3', 'X8.2', 'X8.1'], 'BAS16VY,115', at(595, 250, 90))
for g, r, d, c, s, f in (('1', 'R105', 'D103', 'C124', 'R112', 'P-VOL-1'), ('2', 'R104', 'D101', 'C125', 'R113', 'P-VOL-2')):
    Rs(r, '6K8', '3V3', 'GVOL' + g); P(d, 'BAS16VY', 'SOT-363', ['GVOL' + g, 'D%s.1' % g, 'D%s.2' % g, 'GND', 'D%s.2' % g, 'D%s.1' % g], 'BAS16VY,115', at(470, 334 if g == '1' else 372, 270))
    Cs(c, '1uF', 'GVOL' + g); Rs(s, '120R', 'GVOL' + g, 'VOL%s.F' % g); Fb(f, 'VOL%s.F' % g, 'VOL%s.X' % g)
for i in range(5): P('SJ-OPT%d' % (i + 1), 'offen', 'SJ2', ('GND', OPT[i]), at=at(*((600, 605 + 18 * i, 0) if i < 4 else (688, 832, 180))), side='B', nobom=True)
# == 2 DSP ==
D1 = ['DSP.1.IN.%d' % i for i in (1, 2, 3, 4)]
P('IC102', 'TAS3108', 'TSSOP-38-EP', ['DSP.AVSS', 'DSP.VRPLL', 'DSP.AVSS', None, 'DSP.MCLK.IN', 'GND', 'GND', None, '3V3', 'GND', *D1, 'I2C.1.SDA', 'I2C.1.SCL', 'DSP.SDA2', 'DSP.SCL2', 'DSP.1.LRCLK', None, 'DSP.1.MCLK', 'DSP.1.BCLK.IN', 'DSP.1.BCLK.OUT', 'DSP.1.OUT.4', 'DSP.1.OUT.3', 'DSP.1.OUT.2', 'DSP.1.OUT.1', 'DSP.VRDIG', 'GND', '3V3', '3V3', '~{RST.1.DEVICES}', 'GND', 'DSP.PLL0', 'GND', 'GND', 'GND', 'DSP.AVDD', 'GND'], 'TAS3108DCPR', at(1087, 955, 0))
P('IC103', '24LC512', 'SOIC-8W', ['GND', 'GND', 'GND', 'GND', 'DSP.SDA2', 'DSP.SCL2', 'GND', '3V3'], '24LC512-I/SM', at(1161, 1050, 180))
Cs('C118', '10nF', 'DSP.VRPLL', 'DSP.AVSS'); Fb('P-DSP-1', 'DSP.AVSS', 'GND'); Cs('C113', '100nF', 'DSP.AVDD', 'DSP.AVSS'); Cs('C114', '10uF', 'DSP.AVDD', 'DSP.AVSS'); Rs('R118', '3R3', 'DSP.AVDD', '3V3'); Cs('C117', '4,7uF', 'DSP.VRDIG')
for r, v in (('C115', '100nF'), ('C116', '10uF'), ('C121', '10uF'), ('C122', '100nF')): Cs(r, v, '3V3', near='IC102')
Cs('C123', '100nF', '3V3', near='IC103'); Rs('R121', '10K', '3V3', 'DSP.SCL2'); Rs('R122', '10K', '3V3', 'DSP.SDA2'); Rs('R119', '3R3', 'I2C.1.SCL', 'DSP.SCL2'); Rs('R120', '3R3', 'I2C.1.SDA', 'DSP.SDA2')
P('Q-OZ-1', '24,576 MHz', 'OSZI-5032', ['OZ1.VCC', 'GND', 'OZ1.FO', 'OZ1.VCC'], 'ASF1-24.576MHZ-N-K-S', at(990, 874)); Cs('C-OZ-1', '10nF', 'OZ1.VCC'); Fb('P-DSP-2', 'OZ1.VCC', '3V3'); Rs('CR-OZ-2', '0R0', 'OZ1.FO', 'DSP.MCLK.IN')
P('X-MCLK', 'Taktplatine', 'SCHLITZ-MCLK', ['3V3', 'GND', 'GND', None, 'CLK.2', 'GND', 'I2C.1.SDA', 'I2C.1.SCL', 'GND', 'GND', '7V5'], '', at(918.5, 942, 0), nobom=True, orig={'11': '7V5.MCLK'})
P('RN3', '4x47R', 'RN-4x1206', ['DSP.1.IN.1', 'DSP.1.IN.2', 'DSP.1.IN.3', 'DSP.1.IN.4', 'CT7302.1.SDATA', 'AD.3', 'AD.2', 'AD.1'], '743C083470JP', at(1222, 796.5, 90))
for i, y in ((1, 720), (2, 738), (3, 756)): P('SJ-AD%d' % i, 'AD', 'SJ3-23', ('CT7302.2.SDATA', 'AD.%d' % i, 'AD.OUT.%d' % i), at=at(1226, y, 0), nobom=True)
P('SJ-PLL', '24,576 MHz', 'SJ3-23', ('GND', 'DSP.PLL0', '3V3'), at=at(1132, 911.5, 0), side='B', nobom=True); P('SJ-CLK', 'offen', 'SJ2', ('CLK.2', 'OZ1.FO'), at=at(979.5, 925, 0), nobom=True)
P('RN1', '4x47R', 'RN-4x1206', ['DSP.1.MCLK', 'DSP.1.BCLK.IN', 'DSP.1.BCLK.OUT', 'DSP.1.LRCLK', 'DSP.LRCLK', 'DSP.BCLK.OUT', 'DSP.BCLK.IN', 'DSP.MCLK'], '743C083470JP', at(1259, 879, 0))
P('RN101', '4x47R', 'RN-4x1206', ['DSP.1.OUT.1', 'DSP.1.OUT.2', 'DSP.1.OUT.3', 'DSP.1.OUT.4', 'DA.IN.4', 'DA.IN.3', 'DA.IN.2', 'DA.IN.1'], '743C083470JP', at(1259, 972, 0))
P('X108', '2x03', 'STL2-2x03', ['DSP.SELECT', None, 'GND', 'GND', '3V3', '3V3'], '', at(983.5, 773.5, 270))
bus = ['DA.IN.4', 'DA.IN.3', 'DA.IN.2', 'DA.IN.1', 'DSP.LRCLK', 'DSP.BCLK.OUT', 'DSP.BCLK.IN', 'DSP.MCLK', '~{RST.2.DEVICES}', 'OVF-DA.LOCK', None, 'AD.OUT.3', 'AD.OUT.2', 'AD.OUT.1', 'I2C.2.SDA', 'I2C.2.SCL', 'I2C.1.SCL', 'I2C.1.SDA', '~{RST.1.DEVICES}', 'OVF-AD']
P('X109', '1x20', 'KANTE-1x20', bus, '', at(1298.5, 773.5, 0), nobom=True)
# == 3 S/PDIF ==
for s, x, y in (('1', 953, 588), ('2', 1147, 588)):
    n = lambda t: 'CT7302.%s.%s' % (s, t)
    P('CT7302.' + s, 'CT7302', 'LQFP-48', ['IN.I2S.SDATA.0', 'IN.I2S.LRCLK.0', None, None, None, 'GND', '1V2', 'GND', 'GND', '3V3', 'CT7302.MCLK', None, None, 'DSP.BCLK.IN', 'DA.IN.4', 'DSP.LRCLK', 'I2C.1.SCL', 'I2C.1.SDA', n('INT'), '3V3', 'GND', n('POR5') if s == '2' else None, n('POR4'), None,
        n('DSD-MODE'), 'GND', 'GND', 'GND', n('AVDD'), 'GND', 'DSP.LRCLK', n('SDATA'), 'DSP.BCLK.IN', '3V3', 'GND', None, n('STATUS-OUT'), None, 'OUT.SPDIF.1' if s == '2' else None, '3V3', 'GND', 'IN.SPDIF.0', 'IN.SPDIF.1', 'IN.SPDIF.2', 'IN.SPDIF.3', 'IN.SPDIF.4P', 'IN.SPDIF.4N', 'IN.I2S.BCLK.0'], 'CT7302CL', at(x, y, 0))
P('RN4', '2x10K', 'RN-2x0603', ['CT7302.2.POR5', 'CT7302.2.POR4', '3V3', '3V3'], 'CAY10-103J4LF', at(1208, 648, 0))
Rs('R17', '10K', '3V3', 'CT7302.2.SDATA', z='0603'); Rs('R16', '10K', '3V3', 'CT7302.1.SDATA', z='0603'); Rs('R15', '10K', '3V3', 'CT7302.1.POR4', z='0603')
for s, fb, c in (('2', 'P-SP-10', (24, 23, 25, 26, 20, 22, 28, 27, 30, 29, 32, 31)), ('1', 'P-SP-5', (35, 36, 33, 34, 37, 38, 43, 44, 40, 39, 41, 42))):
    Fb(fb, '1V2', 'CT7302.%s.AVDD' % s)
    for i, k in enumerate(c): Cs('C-SP-%d' % k, ('1uF', '100nF')[i % 2], ('1V2', '3V3', '3V3', '3V3', '3V3', 'CT7302.%s.AVDD' % s)[i // 2], near='CT7302.' + s, z='0603', at={39: at(1027, 552, 90), 40: at(1049, 552, 90), 29: at(1220, 552, 90), 30: at(1243, 552, 90)}.get(k))
P('U1', 'PCA9554A', 'HVQFN-16', ['GND', None, 'CT7302.2.STATUS-OUT', 'CT7302.2.DSD-MODE', 'CT7302.2.INT', 'GND', 'CT7302.1.DSD-MODE', 'CT7302.1.STATUS-OUT', 'CT7302.1.INT', None, 'EXT.CT7302.INT', 'I2C.1.SCL', 'I2C.1.SDA', '3V3', 'GND', 'GND', 'GND'], 'PCA9554ABS,118', at(1022.7, 706, 180)); Cs('C-SP-45', '100nF', '3V3', near='U1', z='0603', at=at(967, 724))
P('Q-OZ-2', '24,576 MHz', 'OSZI-5032', ['OZ2.VCC', 'GND', 'OZ2.FO', 'OZ2.VCC'], 'ASF1-24.576MHZ-N-K-S', at(836.5, 477), dnp=True); Cs('C-OZ-2', '10nF', 'OZ2.VCC'); Fb('P-DSP-3', 'OZ2.VCC', '3V3'); Rs('R18', '50R', 'OZ2.FO', 'CT7302.MCLK')
P('MCLK-SPDIF', 'MCLK', 'U.FL-Q', ('CT7302.MCLK', 'GND'), 'U.FL-R-SMT-1(10)', at(830, 567, 90)); P('EXT-SPDIF', 'S/PDIF', 'U.FL-Q', ('IN.SPDIF.0', 'GND'), 'U.FL-R-SMT-1(10)', at(1030, 468))
P('OPT-IN', 'Toslink-Empfänger', 'TOSLINK', ['OPT.OUT', 'GND', 'SPV', 'GND', 'GND'], '', at(787, 195, 0)); P('OPT-OUT', 'Toslink-Sender', 'TOSLINK', ['TX.GND', 'TX.VCC', 'TX.IN', 'GND', 'GND'], '', at(907, 195, 0))
Cs('C-SP-12', '100nF', 'SPV', z='0603'); Cs('C-SP-2', '10uF', 'SPV', z='0603'); Cs('C-SP-21', '100nF', 'TX.IN', z='0603'); Cs('C-SP-3', '10uF', 'TX.IN', z='0603'); Cs('C-SP-1', '100nF', 'TX.VCC', z='0603'); Cs('C-SP-4', '10uF', 'TX.VCC', z='0603')
P('JP1', 'Lötfeld', 'LOETFELD-2x04', ['GND', 'TX.GND', 'TX.VCC', 'EXT.SP', 'SPV', 'OPT.OUT', 'TX.IN', 'OUT.SPDIF.1'], '', at(899, 384, 90), nobom=True)
Rs('R22', '22R', 'OPT.OUT', 'SP2.C', z='0603'); Rs('R21', '150R', 'SP2.C', 'SPV', z='0603'); Cs('C-SP-5', '100nF', 'SP2.C', 'IN.SPDIF.2', z='0603'); Rs('R23', '22R', 'EXT.SP', 'SP3.C', z='0603'); Rs('R24', '150R', 'SP3.C', 'SPV', z='0603'); Cs('C-SP-6', '100nF', 'SP3.C', 'IN.SPDIF.3', z='0603'); Fb('P-SP-2', 'SPV', '3V3')
P('JP2', '2x02', 'BUL-2x02', ['IN.SPDIF.1', 'IN.I2S.BCLK.0', 'IN.I2S.LRCLK.0', 'IN.I2S.SDATA.0'], '', at(959, 468, 90))
# == 4 Eingänge ==
for k, (j, x) in enumerate((('X-IN-1/2', 1807), ('X-IN-3/4', 1472), ('X-IN-5/6', 1138))):
    P(j, 'Doppel-Cinch', 'CINCH-DUAL', ['%s.%d' % (j.replace('/', '-'), i) for i in (1, 2, 3, 4)], '', at(x, 159.5, 0))
for k, x in enumerate(IN_X): P('SL-IN-%d' % (k + 1), 'Eingangskarte', 'SCHLITZ-EIN', ['IN%d.+' % (k + 1), 'IN%d.-' % (k + 1), '-12V', 'AGND', '+12V', None, 'AGND', None], '', at(x, 326.5, 0), nobom=True)
for k, x in enumerate((1787, 1453, 1118)): P('JP-IN-%d' % (k + 1), '2x03', 'WTL-2x03', ['AGND', 'AGND', 'IN%d.-' % (5 - 2 * k), 'IN%d.-' % (6 - 2 * k), 'JI%d.5' % (k + 1), 'JI%d.6' % (k + 1)], '', at(x, 216, 90))
P('SW-SP-1', 'TL2201', 'TL2201', ['SWS.1', 'X-IN-5-6.1', 'SWS.3', 'SWS.4', 'X-IN-5-6.2', 'SWS.6'], 'TL2201EEZA', at(1038.5, 299, 0))
def R4(ref, v, a, b, x=None, y=None, r=None, **k): P(ref, v, 'R1210', (a, b), '', at(x, y, r) if x else None, **k)
for j, n, i in (('X-IN-1/2', 0, 5), ('X-IN-3/4', 6, 3), ('X-IN-5/6', 12, 1)):
    q = lambda k: '%s.%d' % (j.replace('/', '-'), k)
    if n < 12:
        for r, a, b in ((4, q(1), 'IN%d.-' % i), (5, q(2), 'IN%d.+' % i), (1, q(3), 'IN%d.-' % (i + 1))): R4('R-IN-%d' % (n + r), '4R7', a, b)
    else: R4('R-IN-16', '4R7', 'SWS.3', 'IN1.-'); R4('R-IN-17', '4R7', 'SWS.6', 'IN1.+', 1130, 331, 0); R4('R-IN-13', '4R7', q(3), 'IN2.-')
    R4('R-IN-%d' % (n + 2), '4R7', q(4), 'IN%d.+' % (i + 1), {5: 1888, 3: 1553, 1: 1219}[i], 259, 0)
for r, a, b, x, y, d in ((3, 'JI1.6', 'IN6.+', 1906, 255.5, 0), (6, 'JI1.5', 'IN5.+', 1687.5, 255.5, 180), (9, 'JI2.6', 'IN4.+', 1571.5, 255.5, 0), (12, 'JI2.5', 'IN3.+', 1352.5, 255.5, 180), (15, 'JI3.6', 'IN2.+', 1237.5, 255.5, 0), (18, 'JI3.5', 'IN1.+', 1138.5, 295.5, 270)): P('R-IN-%d' % r, '22R/2W', 'R2512', (a, b), '', at(x, y, d), side='B')
P('D102', 'BAS16VY', 'SOT-363', ['X-IN-1-2.3', 'X-IN-1-2.4', None, None, 'CINCH.IN.R.1', 'CINCH.IN.R.1'], 'BAS16VY,115', at(1948, 259))
Rs('R-SP-2', '75R', 'SWS.1', 'SWS.4', z='0603'); Cs('C-SP-10', '100nF', 'SWS.1', 'IN.SPDIF.4N', z='0603'); Cs('C-SP-11', '100nF', 'SWS.4', 'IN.SPDIF.4P', z='0603')
# == 5 Ausgänge ==
for k, x in enumerate((803, 1138, 1472, 1807)): P(('X-OU-1/2', 'X-OU-3/4', 'X-OU-5/6', 'X-OU-7/8')[k], 'Doppel-Cinch', 'CINCH-DUAL', ['OU%d.%d' % (k, i) for i in (1, 2, 3, 4)], '', at(x, 1451, 180))
for k, x in enumerate(OUT_X): P('SL-OU-%d' % (k + 1), 'Ausgangskarte', 'SCHLITZ-AUS', [None, 'AGND', None, *['OU%d.%d' % (k, i) for i in (3, 4, 1, 2)], '+12V', 'AGND', '-12V'], '', at(x, 1177.5, 0), nobom=True)
# == 6 Kommunikation ==
P('X-CM-1', '2x RJ45', 'RJ45-DUAL', {'1-8': 'GND', '1-7': 'PWR.ON', '1-6': 'C2.Z', '1-5': None, '1-4': None, '1-3': 'C2.Y', '1-2': 'C2.B', '1-1': 'C2.A', '2-8': 'GND', '2-7': None, '2-6': 'C1.B', '2-5': None, '2-4': None, '2-3': 'C1.A', '2-2': 'C1.Z', '2-1': 'C1.Y', '1-L1A': None, '1-L1K': 'RJ1.LED', '1-L2A': 'RJ1.LED', '1-L2K': 'GND', '2-L1A': None, '2-L1K': 'RJ2.LED', '2-L2A': 'RJ2.LED', '2-L2K': 'GND', 'SH': 'GND'}, '', at(359, 1440, 0))
P('IC-CM-2', 'RS-485', 'SOIC-8', ['3V3', 'RTX.2.RO', 'RTX.2.TX', 'GND', 'C2.Y', 'C2.Z', 'C2.B', 'C2.A'], '', at(486.5, 1021)); P('IC-CM-1', 'RS-485', 'SOIC-8', ['3V3', 'RTX.1.RX', 'RTX.1.TX', 'GND', 'C1.Y', 'C1.Z', 'C1.B', 'C1.A'], '', at(558.5, 1021))
P('SJ-CM', 'zu', 'SJ2-zu', ('RTX.2.RO', 'RTX.2.RX'), at=at(504.5, 962), side='B', nobom=True)
for i in '12': Rs('R-CM-' + i, '120R', 'C%s.A' % i, 'C%s.B' % i); Cs('C-CM-' + i, '100nF', '3V3', near='IC-CM-' + i)
P('X-CM-2', '1x04', 'STL-1x04', ['IR.V', 'RTX.2.RX', 'GND', 'RTX.1.TX'], '', at(520, 927, 90), dnp=True); Rs('R107', '75R', '3V3', 'IR.V'); Cs('C-CM-3', '1uF', 'IR.V')
# == 7 Versorgung ==
P('X-NT-1', 'MC 1,5/4-G-3,81', 'KL-1x04-381', ['+14V', 'GND', 'PWR.OUT', 'PWR.IN'], '', at(252, 156.5, 0))
P('T-NT-4', 'IRF9530', 'TO-220-3', ['NT4.G', 'VSW', 'VIN4'], '', at(385.5, 339, 270))
P('T-NT-3', 'BSH202', 'SOT-23', ['NT3.G', 'VSW', 'NT3.D'], 'BSH202,215', at(274, 237, 90)); P('T-NT-2', 'BC847', 'SOT-23', ['NT2.B', 'GND', 'NT2.C'], 'BC847C', at(217, 288))
P('T-NT-1', 'BC847', 'SOT-23', ['NT1.B', 'GND', 'NT1.C'], 'BC847C', at(377, 267)); P('T-NT-5', 'BC847', 'SOT-23', ['NT5.B', 'GND', 'NT5.C'], 'BC847C', at(727, 417))
P('D-NT-3', 'BAS16VY', 'SOT-363', ['CINCH.IN.R.1', 'PWR.IN', 'CPU.PWR.CTRL.OFF', 'NT.EIN', 'NT.EIN', 'NT.EIN'], 'BAS16VY,115', at(326, 195)); P('D-NT-4', 'BAS16VY', 'SOT-363', ['CINCH.IN.R.1', 'PWR.IN', None, None, 'NT.EXT', 'NT.EXT'], 'BAS16VY,115', at(326, 261))
P('U$11', 'TPS54283', 'HTSSOP-14-EP', ['VSW', 'U11.B1', 'SW1', 'GND', 'GND', 'GND', 'U11.F1', 'U11.F2', 'U11.BP', None, 'U11.BP', 'SW2', 'U11.B2', 'VSW', 'GND'], 'TPS54283PWP', at(246, 596, 90))
P('IC-NT-2', 'LD1117V50', 'TO-220-3L', ['GND', '5V0', '5VIN'], 'LD1117V50', at(385.5, 858, 270), side='B')
P('IC-SP-3', 'MCP1700-1202', 'SOT-89', ['GND', 'ICSP3.IN', '1V2'], 'MCP1700T-1202E/MB', at(1174, 445, 180))
P('DC-NT-1A', 'DCW08A-12', 'DIL-24-DCDC', {'1': 'DC.CTRL', '2': 'GND', '3': 'GND', '22': 'DC.VIN', '23': 'DC.VIN', '9': 'NT.0V', '16': 'NT.0V', '14': 'NT.V+', '11': 'NT.V-'}, 'DCW08A-12', at(283.5, 1132))
P('DC-NT-1B', 'DC/DC SIP-8', 'SIP-8', {'1': 'GND', '2': 'DC.VIN', '3': 'DC.CTRL', '6': 'NT.V+', '7': 'NT.0V', '8': 'NT.V-'}, '', at(415.5, 1162), dnp=True); P('DC-NT-2', 'DC/DC SIP-8', 'SIP-8', {'1': 'GND', '2': 'DC.VIN', '3': 'DC.CTRL', '6': 'NT.0V', '7': 'NT.V-'}, '', at(247.5, 1192), dnp=True)
for r, ns in (('DC-NT-1A', (4, 10, 12, 13, 15, 21, 24)), ('DC-NT-1B', (5,)), ('DC-NT-2', (5, 8))): next(p for p in PARTS if p['ref'] == r)['nets'].update({str(n): None for n in ns})
P('IC-NT-3', 'LT1963A', 'TO-220-5', ['V+.IN', 'V+.IN', 'AGND', '+12V', 'V+.ADJ'], 'LT1963AET', at(928.5, 1157, 180), side='B'); P('IC-NT-4', 'LT3015', 'TO-220-5', ['V-.IN', 'AGND', 'V-.IN', 'V-.ADJ', '-12V'], 'LT3015ET', at(1159.5, 1157, 180), side='B')
P('R2', '10K', 'TRIM-SMD', ['+12V', 'V+.ADJ', 'AGND'], '3269W-1-103GLF', at(929, 1273, 0)); P('R1', '10K', 'TRIM-SMD', ['-12V', 'V-.ADJ', 'AGND'], '3269W-1-103GLF', at(1160, 1273, 0))
P('SW102', 'TL2201', 'TL2201', ['AGND', 'GND', None, 'AGND', 'GND', None], 'TL2201EEZA', at(1038.5, 1311.5, 0), dnp=True)
P('F-NT-1', '3A', 'F1206', ('+14V', 'VIN2'), ''); P('D-NT-1', 'RS1A', 'D-SMA', ('VIN2', 'GND'), 'RS1A'); P('D-NT-6', 'MBRA340', 'D-SMA', ('VIN3', 'VIN2'), 'MBRA340T3G', at(172, 300, 90))
P('L-NT-1', '47uH', 'L-SRR1260', ('VIN3', 'VIN4'), 'SRR1260-470M', at(277, 277, 0), side='B'); P('C-NT-1', '1500uF/25V', 'ELKO-14', ('VSW', 'GND'), '', at(285.5, 379))
Rs('R-NT-1', '4K7', 'NT4.G', 'VIN4', at=at(425, 365, 270)); Rs('R-NT-2', '220R', 'NT4.G', 'NT1.C')
Rs('R-NT-3', '10K', 'NT.EIN', 'NT1.B'); Cs('C-NT-2', '1uF', 'NT1.B', near='D-NT-3'); Rs('R-NT-23', '4K7', 'NT1.B', 'GND', near='T-NT-1'); Rs('R-NT-13', '10K', 'CPU.PWR.CTRL.OFF', 'GND', at=at(326, 228))
Rs('R-NT-24', '10K', 'NT.EXT', 'NT5.B'); Rs('R-NT-25', '4K7', 'NT5.B', 'GND'); Rs('R-NT-26', '560R', 'NT5.C', 'NT.PWR.CTRL.K')
Rs('R-NT-7', '4K7', 'NT3.G', 'VSW', at=at(274, 276.5)); Rs('R-NT-8', '220R', 'NT3.G', 'NT2.C'); P('F-NT-2', '100mA PTC', 'F1206', ('NT3.D', 'PWR.OUT'), ''); Rs('R-NT-9', '4K7', 'CPU.PWR.CTRL.OUT', 'NT2.B', at=at(569, 624)); Rs('R-NT-10', '100K', 'NT2.B', 'GND')
P('L-NT-2', '330uH', 'L-SRR1260', ('VSW', 'NT.VF'), 'SRR1260-331M', at(283, 990), side='B'); R4('P-NT-5A', '0R0', 'NT.VF', 'DC.VIN')
for r, a, b, y in (('P-NT-1', 'NT.V+', 'V+.RAW', 1177), ('P-NT-2', 'NT.0V', 'AGND', 1235), ('P-NT-3', 'NT.V-', 'V-.RAW', 1294)): R4(r, '0R0', a, b, 569, y)
P('C-NT-13', '330uF/25V', 'ELKO-10', ('V+.RAW', 'AGND'), '', at(671, 1179, 270)); P('C-NT-15', '330uF/25V', 'ELKO-10', ('AGND', 'V-.RAW'), '', at(671, 1311, 270))
Cs('C-NT-12', '100nF', 'V+.RAW', 'AGND', at=at(761, 1190)); Cs('C-NT-14', '100nF', 'AGND', 'V-.RAW', at=at(761, 1286)); R4('R-NT-11', '4R7', 'V+.RAW', 'V+.IN'); R4('R-NT-12', '4R7', 'V-.RAW', 'V-.IN', 767, 1322); R4('P-NT-4', '0R0', 'AGND', 'AGND', 767, 1237, 0)
P('C-NT-17', '56uF/25V Polymer', 'ELKO-6.3-P', ('V+.IN', 'AGND'), '25SEPF56M', at(838, 1195)); P('C-NT-19', '56uF/25V Polymer', 'ELKO-6.3-P', ('AGND', 'V-.IN'), '25SEPF56M', at(838, 1279)); Cs('C-NT-16', '100nF', 'V+.IN', 'AGND'); Cs('C-NT-18', '100nF', 'V-.IN', 'AGND')
Rs('R-NT-19', '2K0', '+12V', 'V+.ADJ'); Rs('R-NT-20', '2K0', 'V+.ADJ', 'AGND'); Rs('R-NT-21', '2K0', '-12V', 'V-.ADJ'); Rs('R-NT-22', '2K0', 'V-.ADJ', 'AGND')
Cs('C-NT-20', '100nF', '+12V', 'AGND', near='IC-NT-3'); Cs('C-NT-22', '100nF', '-12V', 'AGND', near='IC-NT-4'); P('C-NT-21', '470uF/16V Polymer', 'ELKO-10-P', ('+12V', 'AGND'), '', at(1045, 1179)); P('C-NT-23', '470uF/16V Polymer', 'ELKO-10-P', ('AGND', '-12V'), '', at(1276, 1215))
P('LED-NT-4', 'grün', 'LED0805', ('LNT4.K', '+12V'), ''); Rs('R-NT-15', '2K0', 'LNT4.K', 'AGND'); P('LED-NT-5', 'grün', 'LED0805', ('LNT5.K', 'AGND'), ''); Rs('R-NT-16', '2K0', 'LNT5.K', '-12V')
P('C-NT-24', '10uF', 'R1210', ('AGND', 'GND'), '', at(1247.5, 1107.5))
Cs('C3', '82nF', 'U11.B1', 'U11.BC1'); Rs('R5', '10R', 'U11.BC1', 'SW1'); Cs('C1', '82nF', 'U11.B2', 'U11.BC2'); Rs('R3', '10R', 'U11.BC2', 'SW2'); Cs('C5', '4,7uF', 'U11.BP', at=at(292, 573))
for r in ('C12', 'C13'): P(r, '10uF/50V', 'C1206', ('VSW', 'GND'), '')
P('D2', 'MBRA340', 'D-SMA', ('SW1', 'GND'), 'MBRA340T3G', neu=(14.25, 48.95, 0)); P('D1', 'MBRA340', 'D-SMA', ('SW2', 'GND'), 'MBRA340T3G', neu=(14.25, 34.95, 0))        # im Gerät neben den SMC-Pads des Originals
Cs('C4', 'frei', 'SW1', 'U11.S1', dnp=True); Rs('R6', 'frei', 'U11.S1', 'GND', dnp=True); Cs('C2', 'frei', 'SW2', 'U11.S2', dnp=True); Rs('R4', 'frei', 'U11.S2', 'GND', dnp=True)
Cs('C4A', '1nF', 'SW1', 'U11.S1A', neu=(12.85, 51.25, 0)); Rs('R6A', '3R3', 'U11.S1A', 'GND', neu=(16.2, 51.25, 0)); Cs('C2A', '1nF', 'SW2', 'U11.S2A', neu=(12.85, 32.65, 0)); Rs('R4A', '3R3', 'U11.S2A', 'GND', neu=(16.2, 32.65, 0))        # Snubber dicht an der Diode, wie im Gerät
P('L-NT-5', '33uH', 'L-SRR1260', ('SW1', '7V5'), 'SRR1260-330M', at(277, 680, 0), side='B'); P('L-NT-4', '22uH', 'L-SRR1260', ('SW2', '3V3.RAW'), 'SRR1260-220M', at(277, 510, 0), side='B')
Rs('R12', '20K', '7V5', 'U11.F1', at=at(482, 697)); Rs('R11', '2K37', 'U11.F1', 'GND'); Cs('C7', 'frei', 'U11.F1', 'U11.K1', dnp=True); Rs('R7', 'frei', 'U11.K1', 'GND', dnp=True)
Rs('R10', '20K', '3V3.RAW', 'U11.F2', orig={'1': '3V3'}); Rs('R9', '6K34', 'U11.F2', 'GND'); Cs('C6', 'frei', 'U11.F2', 'U11.K2', dnp=True); Rs('R8', 'frei', 'U11.K2', 'GND', dnp=True)
P('LED-NT-1', 'grün', 'LED0805', ('LNT1.K', '7V5'), ''); Rs('R-NT-28', '1K0', 'LNT1.K', 'GND'); P('LED-NT-3', 'grün', 'LED0805', ('LNT3.K', '3V3'), ''); Rs('R-NT-17', '270R', 'LNT3.K', 'GND')
P('D-NT-5', 'MBRS140', 'D-SMB', ('NT.PO', '7V5'), 'MBRS140T3G', at(173, 831)); P('F-CM-1', '500mA PTC', 'F1206', ('NT.PO', 'PWR.ON'), ''); R4('P-NT-5', '0R0', '3V3.RAW', '3V3', 400, 430); R4('P-NT-7', '0R0', '7V5', '5VIN')
P('C8', 'frei', 'C1206', ('3V3', 'GND'), '', dnp=True); P('C9', 'frei', 'C1206', ('3V3', 'GND'), '', dnp=True); R4('R-NT-5', '100R', '3V3', 'GND', 551, 519); P('C10', '100uF', 'C1206', ('7V5', 'GND'), ''); P('C11', 'frei', 'C1206', ('7V5', 'GND'), '', dnp=True)
P('C-NT-10', '270uF/16V Polymer', 'ELKO-10-P', ('7V5', 'GND'), '', at(391.5, 655)); P('C-NT-26', '270uF/16V Polymer', 'ELKO-10-P', ('3V3.RAW', 'GND'), '', at(391.5, 520)); P('C-NT-11', '100uF/50V', 'ELKO-8', ('NT.VF', 'GND'), '', at(244, 843)); P('C-NT-4', '470uF/16V Polymer', 'ELKO-10-P', ('5V0', 'GND'), '', at(499, 778))
P('C-NT-27', '10uF/50V', 'C1206', ('5VIN', 'GND'), ''); P('C-NT-6', '10uF/50V', 'C1206', ('5VIN', 'GND'), ''); Cs('C-NT-7', '100nF', '5VIN'); Cs('C-NT-9', '100nF', '5V0'); P('LED-NT-2', 'grün', 'LED0805', ('LNT2.K', '5V0'), ''); Rs('R-NT-18', '560R', 'LNT2.K', 'GND')
Rs('P-NT-8', '0R0', '3V3', 'ICSP3.IN'); Cs('C-NT-5', '100nF', 'ICSP3.IN'); Cs('C-NT-25', '10uF', 'ICSP3.IN'); Cs('C-NT-3', '10uF', '1V2', near='IC-SP-3'); Cs('C-NT-8', '10uF', '1V2', near='IC-SP-3')
Rs('R13', '0R0', 'DC.CTRL', 'GND', at=at(455.5, 1160.5, 270), side='B'); Rs('R14', 'frei', '7V5', 'DC.CTRL', at=at(455.5, 1109.5, 270), side='B', dnp=True)
NEAR.update({'C105': 'IC-DS-3', 'C115': 'IC102', 'C116': 'IC102', 'C121': 'IC102', 'C122': 'IC102', 'C123': 'IC102'})
# == Mechanik ==
for i, y in enumerate((150, 255)): P('H%d' % (i + 1), 'M3', 'M3-GND', ['GND'], '', at(479, y, 0), nobom=True)
P('H3', 'M3', 'LOCH-3.2', {}, '', at(857.5, 312, 0), nobom=True)
for i, (x, y, n) in enumerate(((1300, 466, 'GND'), (1925, 466, 'AGND'), (1300, 1129, 'AGND'), (1925, 1129, 'AGND'))): P('AL%d' % (i + 1), 'Eckpad', 'AUFLAGE', [n], '', at(x, y, 0), nobom=True)
for i, (x, y, r, n) in enumerate(((1340, 466, 90, 'GND'), (1300, 507, 0, '3V3'), (1300, 1041, 0, '5V0'), (1300, 1083, 0, 'GND'), (1340, 1129, 90, 'AGND'), (1894, 1129, 0, 'AGND'), (1925, 1089, 0, 'AGND'), (1925, 507, 0, 'AGND'))): P('KR%d' % (i + 1), 'Randkontakt', 'RAND-1' if x == 1894 else 'RAND-2', [n], '', at(x, y, r), nobom=True)
P('W1', '7V5 MCLK', 'LOETPUNKT', ['7V5'], '', at(941, 1042, 0), nobom=True, orig={'1': '7V5.MCLK'}); P('W2', '7V5', 'LOETPUNKT', ['7V5'], '', at(283, 774, 0), nobom=True); P('W3', 'Gehäusemasse', 'GEHAEUSEMASSE', ['GND'], '', at(331, 1134, 0), side='B', nobom=True)
P('W4', 'Masse zur Aufsatzplatine', 'MASSEDRAHT', ['GND'], '', neu=(19.177, 67.352, 0), nobom=True)        # im Original ein Via mit 1,4 mm Bohrung, darin steckt der Draht
# ---- Abgleich mit dem Original
EXTRA = [((883, 466.5), (883, 490), 'F'), ((980, 828), (1002.5, 828), 'F')]      # Padpaare, deren Kreuz unter anderem Druck liegt
for d in (0, 193.3): EXTRA += [((880 + d, y - 10), (880 + d, y + 10), 'F') for y in (541, 580, 619, 658)] + [((x - 10 + d, 514), (x + 10 + d, 514), 'F') for x in (977, 1016)] + [((1026.5 + d, 582), (1046 + d, 582), 'F')]
EXTRA += [((1049, 601.5), (1049, 622.5), 'F')]
SOLVE = dict(near=NEAR, extra=EXTRA)
REK = dict(arm=3, heal={'In1.Cu': 6, 'In2.Cu': 6}, cut=[('F.Cu', (1235, y - 8), (1235, y + 8)) for y in (720, 738, 756)] + [('B.Cu', (497, 962), (512, 962)), ('B.Cu', (1145, 904), (1145, 919))]  # Stege der Lötbrücken
           + [('In1.Cu', (844, 542), (844, 591)), ('In1.Cu', (844, 591), (846, 592)), ('In2.Cu', (760, 825), (760, 829)), ('In2.Cu', (1002, 952), (1002, 971)), ('B.Cu', (1038, 577), (1043, 576)), ('B.Cu', (1038, 576), (1042, 576)), ('B.Cu', (1113, 581), (1116, 587)), ('B.Cu', (1116, 587), (1118, 592))])  # im Bild abgerissene Trennlinien
SILKW = 1.05; ITER = {'F.Cu': 2}; PLANES = ('GND', 'AGND', '3V3'); EDGE = .23
SOLIDFP = ('TQFP-64',)                                  # Pads, die nur über einen schmalen Steg an der Fläche hängen: voll anbinden
SOLID = ('W4.1', 'X-EXT_AUDIO.1', 'X-EXT_AUDIO.2', 'X-CM-2.3', 'U$8.6', 'IC-CM-1.1', 'IC-CM-2.1', 'C107.1', 'R101.1', 'X-PDI.6', 'SW102.2', 'DC-NT-1A.16', 'DC-NT-1B.6', 'DC-NT-1B.7', 'P-NT-5A.1', 'L-NT-2.2', 'C108.1', 'C109.1', 'C-CM-1.1', 'C-CM-2.1', 'AL1.1', 'X-MCLK.11', 'W1.1', 'C12.1', 'C13.1', 'U$11.1', 'U$11.14', 'D-NT-6.1', 'D-NT-6.2', 'F-NT-1.1', 'F-NT-1.2', 'D-NT-1.1', 'W3.1')
TEXTS = [('F', 'FORGE BASE V4.0', 80, 60, 1.6, 40), ('F', 'MARK DUPRAU\nCC BY-NC-SA 4.0\nKiCad-Nachbau', 80, 66, 1.0, 40)]
def fix(r):
    """Vias: eines ohne jeden Anschluss entfällt, eines rückt von der Lötbrücke SJ-OPT2 ab"""
    r.vias = [v for v in r.vias if math.hypot(v['x'] - 83.44, v['y'] - 52.87) > .1]
    for v in r.vias:
        if math.hypot(v['x'] - 40.005, v['y'] - 43.561) < .1: v['x'] -= .12; v['y'] -= .06

def aenderung(J):
    """Drähte, mit denen das Original ab Werk nachgebessert ist, als Leiterbahn. Dazu die Dioden des Schaltreglers mit Snubber. Sonst keine Abweichung vom Originalkupfer"""
    for k in ('vias', 'tracks', 'zones'):
        for q in J[k]: q['net'] = {'7V5.MCLK': '7V5'}.get(q['net'], q['net'])
    drin = lambda p, x0, y0, x1, y1: mm(x0, y0)[0] <= p[0] <= mm(x1, y1)[0] and mm(x0, y0)[1] <= p[1] <= mm(x1, y1)[1]
    n = len(J['tracks']); J['tracks'] = [q for q in J['tracks'] if not (q['layer'] == 'F.Cu' and q['net'] == '3V3' and all(drin(p, 445, 455, 480, 497) for p in (q['a'], q['b'])) and max(q['a'][1], q['b'][1]) > mm(0, 470)[1])]; assert len(J['tracks']) < n
    def zug(net, layer, w, *p):
        for a, b in zip(p, p[1:]): J['tracks'].append(dict(layer=layer, net=net, w=w, a=mm(*a), b=mm(*b)))
    zug('3V3.RAW', 'F.Cu', .254, (471, 492), (432, 492), (405, 465))                                             # Kupferdraht: Rückführung direkt vom Ausgangselko C-NT-26
    for n, y in (('U11.S1A', 51.25), ('U11.S2A', 32.65)): J['tracks'].append(dict(layer='F.Cu', net=n, w=1.0, a=[13.8, y], b=[15.2, y]))
    J['vias'] = [q for q in J['vias'] if q['net'] not in ('SW1', 'SW2') and q['drill'] < 1.2] + [dict(x=10.7, y=round(y + .85 * i, 3), dia=.7, drill=.4, net=n) for n, y in (('SW1', 48.15), ('SW2', 32.3)) for i in range(5)]    # neben statt unter den Pads; das Via mit 1,4 mm Bohrung ist jetzt W4
    zug('7V5', 'B.Cu', .8, (283, 774), (283, 769), (302, 750), (406, 750), (558, 902), (574, 902), (730, 1058), (925, 1058), (941, 1042))    # roter Draht W2-W1
    zug('VSW', 'F.Cu', 1.2, (180, 548), (200, 566), (201, 574))                                                   # Drahtbrücke am Eingang des Schaltreglers

def schematic(d):
    w, end, lab, I, O, PW, BI, NC, PA = d.wire, d.end, d.lab, d.I, d.O, d.PW, d.BI, d.NC, d.PA; by = d.ST['by']; V2 = d.V2
    for n, k in (('GND', 'gnd'), ('AGND', 'agnd'), ('3V3', None), ('+12V', None), ('-12V', 'neg'), ('7V5', None), ('5V0', None), ('1V2', None)): d.supply(n, k)
    d.S('DS', d.ln((-1.2, 1.1), (1.2, 1.1), (0, -1.2), (-1.2, 1.1), f='outline') + d.ln((-1.2, -1.2), (1.2, -1.2), w=.3), V2(l=2.6), 'D', True)
    d.S('L', d.rc(-1, -2.4, 1, 2.4, 'outline'), V2(l=1.4), 'L', True); d.S('SI', d.rc(-.9, -2.1, .9, 2.1) + d.ln((0, -2.1), (0, 2.1)), V2(l=1.7), 'F', True)
    d.S('JW', d.rc(-1, -3, 1, -1.4, 'outline', .1) + d.rc(-1, -.8, 1, .8, 'outline', .1) + d.rc(-1, 1.4, 1, 3, 'outline', .1) + d.rc(-.3, .7, .3, 1.5, 'outline', .1), {'1': ('1', 0, -5.08, 'd', PA, 2.1), '2': ('2', -5.08, 0, 'r', PA, 4.1), '3': ('3', 0, 5.08, 'u', PA, 2.1)}, 'JP', True)
    def tr(name, b, c, e, pmos=False):
        body = d.ln((-2.54, 0), (-1, 0)) + d.ln((-1, -1.8), (-1, 1.8), w=.5) + d.ln((-1, -.8), (1.27, -2.54)) + d.ln((-1, .8), (1.27, 2.54)) + (d.ln((-.2, -2.2), (-.8, -.95), (.6, -1.2), (-.2, -2.2), f='outline') if pmos else d.ln((1.2, 2.5), (.1, 2.35), (.8, 1.4), (1.2, 2.5), f='outline'))
        d.S(name, body, {b: ('G' if pmos else 'B', -5.08, 0, 'r', PA, 2.54), c: ('S' if pmos else 'C', 1.27, -5.08, 'd', PA, 2.54), e: ('D' if pmos else 'E', 1.27, 5.08, 'u', PA, 2.54)}, 'T', True)
    tr('NPN', '1', '3', '2'); tr('PMOS23', '1', '2', '3', True); tr('PMOS220', '1', '3', '2', True)
    def T(ref, sym, x, y):
        q = d.part(ref, x, y, sym, 3.4); n = by[ref]['nets']; b, c, e = list(d.SYM[sym]['pins']); lab(n[b], *q[b], 'l'); end(n[c], *q[c], 'u'); end(n[e], *q[e], 'd')
    def V(refs, x, y, dx=15.24):                        # zweipolige Teile stehend, Netz oben und unten
        for i, r in enumerate(refs.split()):
            n = by[r]['nets']; q = d.part(r, x + i * dx, y, None, 3.4 if by[r]['sym'] == 'LED' else None)
            for k in '12': end(n[k], *q[k], 'u' if q[k][1] < d.R2(y) else 'd')
    def J3(ref, x, y): q = d.part(ref, x, y, 'JW'); n = by[ref]['nets']; end(n['1'], *q['1'], 'u'); lab(n['2'], *q['2'], 'l'); end(n['3'], *q['3'], 'd')
    def K(ref, x, y, sym=None, names=None, wd=17.78, left=0):   # Stecker: Stiftname = Netz
        n = by[ref]['nets']; sym = sym or 'X_' + ref.replace('/', '_').replace('$', '')
        if sym not in d.SYM: q = [(k, (names or {}).get(k) or v or 'frei') for k, v in n.items()] if not isinstance(names, list) else list(zip(n, names)); L = lambda q: max([len(v.replace('~{', '')) for _, v in q] or [0]); wd = max(wd, 5.08 * math.ceil((L(q[:left]) + L(q[left:]) + 4) * 1.05 / 5.08)); d.ic(sym, q[:left], q[left:], wd, 'X')
        return d.box(ref, x, y, sym)
    def caps(refs, x, y, dx=12.7): d.bank(refs.split(), x, y, dx)
    def flags(ns, x, y):
        for i, n in enumerate(ns): a = x + 15.24 * i; g = n in d.ST['gnd']; w((a, y), (a + 5.08, y)); d.flag(a + 5.08, y); end(n, a, y, 'd' if g else 'u')
    pin = lambda s: [None if not q else tuple(q.split(':')[:2]) + (dict(i=I, o=O, p=PW, b=BI, n=NC, x=PA, P=d.PO)[q.split(':')[2]],) for q in s.split()]
    IC = lambda name, l, r, wd=22.86, ref='IC': d.ic(name, pin(l), pin(r), wd, ref)
    # ---- Übersicht
    d.text('Forge Grundplatine V4.0 (96-Serie): Nachbau nach den Originaldaten von Mark Duprau', 25, 20, 3, True)
    d.text('Alle Netze sind blattübergreifende Netznamen. Die Bezeichner sind die des Originals; A/B-Plätze (gleiche Brücke in zwei Bauformen übereinander) sind zu einem Platz zusammengefasst.', 25, 28, 1.6)
    d.frame('Mechanik', 25, 200, 290, 280)
    d.S('BOHR', '(circle (center 0 0) (radius 1.5) (stroke (width 0.2) (type default)) (fill (type none)))', {}, 'H', True); d.S('PAD1', d.rc(-1, -3.2, 1, -1.2), {'1': ('~', 0, 1.27, 'u', PA, 2.54)}, 'H', True)
    for i, r in enumerate(('H1', 'H2', 'AL1', 'AL2', 'AL3', 'AL4', 'W1', 'W2', 'W3', 'W4')): q = d.part(r, 36 + 23.0 * i, 230, 'PAD1'); end(by[r]['nets']['1'], *q['1'], 'd')
    d.part('H3', 256, 230, 'BOHR'); d.text('W1 und W2: Die 7,5 V für die Taktplatine kommen im Original über einen Draht, hier über eine Leiterbahn auf der Unterseite.\nW3: Lötfläche für den Draht zum Gehäuse (Gehäusemasse).\nAL1 bis AL4: durchkontaktierte Ecken des Ausschnitts zum Anlöten der Wandlerkarte (KR1 bis KR8 auf dem Blatt der DSPs: halbe Bohrungen für ihre Versorgung).', 30, 262, 1.4)
    # ---- 1
    d.sheet('prozessor', 'Prozessor')
    IC('XMEGA', '26:PD0:b 27:PD1:o 28:PD2:i 29:PD3:o 30:PD4:i 31:PD5:i 32:PD6:i 33:PD7:o - 36:PE0:b 37:PE1:o 38:PE2:i 39:PE3:i 40:PE4:o 41:PE5:o 42:PE6:i 43:PE7:o - 46:PF0:o 47:PF1:i 48:PF2:i 49:PF3:i 50:PF4:o 51:PF5:o 54:PF6:o 55:PF7:i - 56:PDI:b 57:RESET:i 58:PR0:n 59:PR1:n'.replace(' - ', ' ') , '62:PA0:o 63:PA1:o 64:PA2:o 1:PA3:i 2:PA4:i 3:PA5:x 4:PA6:x 5:PA7:x 6:PB0:i 7:PB1:i 8:PB2:i 9:PB3:i 10:PB4:i 11:PB5:b 12:PB6:i 13:PB7:o 16:PC0:b 17:PC1:o 18:PC2:i 19:PC3:o 20:PC4:o 21:PC5:o 22:PC6:i 23:PC7:o 61:AVCC:p 15:VCC:p 25:VCC:p 35:VCC:p 45:VCC:p 53:VCC:p 14:GND:p 24:GND:p 34:GND:p 44:GND:p 52:GND:p 60:GND:p', 30.48)
    IC('EE', '1:A0:i 2:A1:i 3:A2:i 7:WP:i 6:SCL:i 5:SDA:b', '8:VCC:p 4:GND:p', 17.78)
    d.frame('Prozessor', 14, 14, 170, 200); d.box('IC101', 92, 66, 'XMEGA'); d.text('PA3 bis PA7 messen die Lautstärke- und Schalteingänge.\nDie Portnamen folgen dem ATxmega256A3U.', 18, 192, 1.3)
    d.frame('Versorgung', 174, 14, 402, 60); caps('C106 C107 C108 C109 C141', 196, 38); caps('C142', 276, 38); V('L101', 300, 38); flags(('3V3', 'GND', 'AVCC'), 330, 40)
    d.frame('Stecker', 174, 64, 402, 200); K('X-COM', 222, 96, left=6); K('X-EXT_AUDIO', 222, 134, left=4); K('X-PDI', 222, 162, left=3); K('X105', 330, 120, left=8, wd=25.4)
    d.frame('Leuchtdioden und Optionen', 14, 204, 230, 284); IC('RN4', '1:1:x 2:2:x 3:3:x 4:4:x', '8:8:x 7:7:x 6:6:x 5:5:x', 12.7, 'RN'); d.box('RN105', 50, 238, 'RN4'); V('LED101 LED102 LED103', 96, 238); V('SJ-OPT1 SJ-OPT2 SJ-OPT3 SJ-OPT4 SJ-OPT5', 146, 238)
    d.frame('EEPROM und Rücksetzleitungen', 234, 204, 402, 284); d.box('IC-DS-3', 264, 236, 'EE'); V('SJ-DS3', 308, 236); caps('C105', 324, 236); IC('RN2', '1:1:x 2:2:x', '4:4:x 3:3:x', 12.7, 'RN'); d.box('RN2', 366, 226, 'RN2'); V('R101 R114', 100, 168, 25.4)
    # ---- 2
    d.sheet('bedienung', 'Bedienung')
    d.S('D3', d.rc(-10.16, -5.08, 10.16, 5.08, 'background') + ''.join(d.ln((-1, y - .9), (-1, y + .9), (1, y), (-1, y - .9), f='outline') + d.ln((1, y - .9), (1, y + .9), w=.3) + d.ln((-3, y), (3, y)) for y in (-2.54, 0, 2.54)), {a: ('A%d' % i if k else 'K%d' % i, (-12.7 if k else 12.7), (i - 2) * 2.54, 'r' if k else 'l', PA, 2.54) for i, p in ((1, '16'), (2, '25'), (3, '34')) for k, a in ((1, p[0]), (0, p[1]))}, 'D'); d.SYM['D3']['box'] = (-5.08, 5.08)
    IC('TLP281-4', '1:A1:x 2:K1:x 3:A2:x 4:K2:x 5:A3:x 6:K3:x 7:A4:x 8:K4:x', '16:C1:x 15:E1:x 14:C2:x 13:E2:x 12:C3:x 11:E3:x 10:C4:x 9:E4:x', 20.32)
    d.frame('Bedienstecker', 14, 14, 120, 120); K('U$8', 60, 50); d.box('D100', 60, 96, 'D3')
    d.frame('Optokoppler', 124, 14, 402, 120); d.box('IC105', 190, 50, 'TLP281-4'); caps('C104', 250, 50); V('R116 C111 R117 C112 R115 C110', 280, 56); d.text('Schalteingänge gegen Masse am Bedienstecker schalten die Impulsleitungen IMPG1 bis IMPG3.\nDer vierte Kanal meldet dem Prozessor die Einschaltleitung.', 130, 104, 1.3)
    d.frame('Lautstärkeregler', 14, 124, 402, 230)
    for k, q in enumerate(('R105 C124 R112 P-VOL-1', 'R104 C125 R113 P-VOL-2')): V(q, 40 + 180 * k, 160, 20.32); d.box('D103' if k == 0 else 'D101', 60 + 180 * k, 204, 'D3')
    d.text('Je drei Dioden in Reihe begrenzen den Eingang auf etwa 2 V.', 18, 222, 1.3)
    # ---- 3
    d.sheet('dsp', 'DSP 1 und Takt')
    IC('TAS3108', '11:SDIN1:i 12:SDIN2:i 13:SDIN3:i 14:SDIN4:i 19:LRCLK:b 20:SCLKIN:n 5:MCLKI:i 3:XTLI:i 4:XTLO:n 15:SDA1:b 16:SCL1:b 17:SDA2:b 18:SCL2:b 7:CS0:i 32:~{RESET}:i 31:~{PDN}:i 6:MICROCLK_DIV:i 34:PLL0:i 35:PLL1:i 36:PLL2:i 33:RES0:i 37:RES1:i', '27:SDOUT1:o 26:SDOUT2:o 25:SDOUT3:o 24:SDOUT4:o 22:SCLKOUT1:o 23:SCLKOUT2:o 21:MCLKO:o 8:GPIO:n 9:DVDD1:p 30:DVDD2:p 38:AVDD:p 2:VR_PLL:x 28:VR_DIG:x 1:AVSS:p 10:DVSS1:p 29:DVSS2:p 39:EP:p', 30.48)
    IC('OSC', '1:EN:x 4:VCC:p 2:GND:p', '3:OUT:o', 12.7)
    d.frame('DSP 1', 14, 14, 270, 190); d.box('IC102', 74, 50, 'TAS3108'); caps('C115 C116 C121 C122', 138, 38); V('R118 C113 C114 C118', 208, 40); V('P-DSP-1 C117', 142, 84); d.box('IC103', 208, 84, 'EE'); caps('C123', 252, 84); V('R119 R120 R121 R122', 142, 132, 17.78); J3('SJ-PLL', 226, 132); flags(('DSP.AVDD', 'DSP.AVSS'), 40, 150)
    d.text('PLL0 liegt ab Werk über die Lötbrücke SJ-PLL auf 3V3.', 18, 182, 1.3)
    d.frame('Takt', 274, 14, 402, 190); d.box('Q-OZ-1', 306, 40, 'OSC'); caps('C-OZ-1', 344, 42); V('P-DSP-2', 372, 42); flags(('OZ1.VCC',), 286, 76); V('CR-OZ-2 SJ-CLK', 330, 84, 20.32); K('X-MCLK', 330, 134)
    d.text('Entweder läuft der eigene Oszillator oder die Taktplatine speist\nüber SJ-CLK ein. Beides zugleich geht nicht.', 278, 176, 1.3)
    d.frame('Verbindung zur Wandlerkarte', 14, 194, 402, 284); K('X109', 66, 236, left=10, wd=25.4)
    for i, r in enumerate(('RN1', 'RN101', 'RN3')): d.box(r, 140 + 50.8 * (i % 2), 214 + 30 * (i // 2), 'RN4')
    for i in (1, 2, 3): J3('SJ-AD%d' % i, 230 + 35 * (i - 1), 236)
    for i in range(8): r = 'KR%d' % (i + 1); q = d.part(r, 84 + 15.24 * i, 264, 'PAD1'); end(by[r]['nets']['1'], *q['1'], 'd')
    K('X108', 350, 224, left=3); d.text('SJ-AD: ab Werk 2-3 (Analogeingänge der Wandlerkarte).\n1-2 nimmt statt dessen CT7302 Nr. 2.', 220, 272, 1.3)
    # ---- 4
    d.sheet('spdif', 'S/PDIF-Wandler')
    IC('CT7302', '42:SPDIF0:x 43:SPDIF1:x 44:SPDIF2:x 45:SPDIF3:x 46:SPDIF4P:x 47:SPDIF4N:x 48:IBCLK:x 1:ISDATA:x 2:ILRCLK:x 3:3:x 4:4:x 5:5:x 11:MCLK:x 17:SCL:x 18:SDA:b 19:~{INT}:x 22:POR5:x 23:POR4:x 24:24:x 25:DSD_MODE:x 37:STATUS:x', '32:SDATA:x 33:BCLK:x 31:LRCLK:x 14:BCLK2:x 15:SDATA2:x 16:LRCLK2:x 39:SPDIFO:x 12:12:x 13:13:x 36:36:x 38:38:x 7:VDD12:p 29:AVDD:p 10:VDD:p 20:VDD:p 34:VDD:p 40:VDD:p 6:GND:p 8:GND:p 9:GND:p 21:GND:p 26:GND:p 27:GND:p 28:GND:p 30:GND:p 35:GND:p 41:GND:p', 27.94)
    IC('PCA9554', '12:SCL:i 13:SDA:b 11:~{INT}:o 15:A0:i 16:A1:i 1:A2:i', '2:IO0:x 3:IO1:x 4:IO2:x 5:IO3:x 7:IO4:x 8:IO5:x 9:IO6:x 10:IO7:x 14:VCC:p 6:GND:p 17:EP:p', 20.32)
    for k, (c, p, cs) in enumerate((('CT7302.1', 'P-SP-5', ('35 36', '33 34 37 38 43 44 40 39', '41 42')), ('CT7302.2', 'P-SP-10', ('24 23', '25 26 20 22 28 27 30 29', '32 31')))):
        x = 14 + 196 * k; f = lambda q: ' '.join('C-SP-' + i for i in q.split())
        d.frame(('SRC 1: Eingänge zum DSP', 'SRC 2: für die Eingangswahl')[k], x, 14, x + 192, 194); d.box(c, x + 96, 58, 'CT7302'); caps(f(cs[1]), x + 26, 146); caps(f(cs[0]), x + 138, 146); V(p, x + 172, 146); caps(f(cs[2]), x + 26, 178)
        V('R16 R15' if k == 0 else 'R17', x + 100, 176, 20.32); flags((c + '.AVDD',), x + 64, 186)
    d.box('RN4', 370, 180, 'RN2'); d.frame('Statusleitungen', 14, 198, 206, 284); d.box('U1', 80, 230, 'PCA9554'); caps('C-SP-45', 150, 232)
    d.frame('Takt der Wandler', 210, 198, 402, 284); d.box('Q-OZ-2', 246, 228, 'OSC'); caps('C-OZ-2', 288, 230); V('P-DSP-3 R18', 320, 230, 20.32); d.con('U.FL', ['Mitte', 'Schirm'], 12.7); d.box('MCLK-SPDIF', 364, 224, 'U.FL'); flags(('OZ2.VCC',), 230, 262)
    # ---- 5
    d.sheet('spdif_buchsen', 'S/PDIF-Buchsen')
    d.con('TOSLINK', ['1', '2', '3', 'Gehäuse', 'Gehäuse'], 15.24); d.frame('Optischer Eingang', 14, 14, 206, 140); d.box('OPT-IN', 40, 46, 'TOSLINK'); V('R22 R21 C-SP-5', 90, 50, 17.78); caps('C-SP-12 C-SP-2', 158, 50); V('P-SP-2', 192, 50); flags(('SPV',), 40, 100)
    d.frame('Optischer Ausgang', 210, 14, 402, 140); d.box('OPT-OUT', 236, 46, 'TOSLINK'); caps('C-SP-1 C-SP-4', 296, 50); caps('C-SP-21 C-SP-3', 344, 50)
    d.frame('Steckplätze', 14, 144, 206, 284); K('JP1', 60, 176, left=4); K('JP2', 60, 216, left=2); d.box('EXT-SPDIF', 140, 176, 'U.FL'); d.text('JP1: Lötfeld für Drahtbrücken, Port 2 optisch.\nI (ab Werk, Eingang): 2-4, 1-3, 5-7\nO (Ausgang): 1-2, 3-5, 7-8\nB (Port 1 durchschleifen): 1-2, 3-5, 6-7\nNie 1-3 und 3-5 zugleich: 3,3 V gegen GND.\nJP2: I²S und S/PDIF von der USB-Platine.', 18, 256, 1.3)
    d.frame('Zweiter optischer oder externer Eingang', 210, 144, 402, 284); V('R23 R24 C-SP-6', 240, 190, 20.32)
    # ---- 6
    d.sheet('eingaenge', 'Eingänge')
    d.con('CINCH2', ['Links/Rechts 1', 'Schirm 1', 'Links/Rechts 2', 'Schirm 2'], 20.32) if 0 else d.con('CINCH2', ['Mitte 1', 'Schirm 1', 'Mitte 2', 'Schirm 2'], 17.78)
    IC('SLOT_E', '1:IN+:x 2:IN-:x 3:-12V:x 4:AGND:x 5:+12V:x', '6:6:x 7:AGND:x 8:8:x', 15.24, 'X'); IC('TL2201', '1:1:x 2:2:x 3:3:x', '4:4:x 5:5:x 6:6:x', 12.7, 'SW')
    for k, (j, jp, rs, rj, sl) in enumerate((('X-IN-1/2', 'JP-IN-1', 'R-IN-4 R-IN-5 R-IN-1 R-IN-2', 'R-IN-3 R-IN-6', (5, 6)), ('X-IN-3/4', 'JP-IN-2', 'R-IN-10 R-IN-11 R-IN-7 R-IN-8', 'R-IN-9 R-IN-12', (3, 4)), ('X-IN-5/6', 'JP-IN-3', 'R-IN-16 R-IN-17 R-IN-13 R-IN-14', 'R-IN-15 R-IN-18', (1, 2)))):
        y = 14 + 66 * k; d.frame('Eingänge ' + j[5:], 14, y, 402, y + 62); d.box(j, 38, y + 28, 'CINCH2'); V(rs, 90, y + 30, 20.32); V(rj, 182, y + 30, 20.32); K(jp, 246, y + 28, 'JP6', ['1', '2', '3', '4', '5', '6'], 12.7, left=3)
        for i, n in enumerate(sl): d.box('SL-IN-%d' % n, 308 + 58 * i, y + 28, 'SLOT_E')
    d.frame('Umschalter Eingang 5 auf koaxiales S/PDIF', 14, 212, 270, 284); d.box('SW-SP-1', 60, 240, 'TL2201'); V('R-SP-2 C-SP-10 C-SP-11', 120, 244, 25.4)
    d.frame('Einschaltsignal', 274, 212, 402, 284); d.box('D102', 336, 240, 'D3'); d.text('Gleichspannung am Eingang 1/2 (Remote) schaltet das Gerät ein.', 278, 222, 1.2)
    # ---- 7
    d.sheet('ausgaenge', 'Ausgänge und Fernbus')
    IC('SLOT_A', '4:OUT1:x 5:OUT2:x 6:OUT3:x 7:OUT4:x 1:1:x 2:AGND:x 3:3:x', '8:+12V:x 9:AGND:x 10:-12V:x', 15.24, 'X')
    for k, j in enumerate(('X-OU-1/2', 'X-OU-3/4', 'X-OU-5/6', 'X-OU-7/8')): x = 14 + 97.5 * k; d.frame('Ausgänge ' + j[5:], x, 14, x + 94, 100); d.box(j, x + 26, 40, 'CINCH2'); d.box('SL-OU-%d' % (k + 1), x + 46, 74, 'SLOT_A')
    IC('RS422', '2:RO:x 3:DI:x', '5:Y:x 6:Z:x 7:B:x 8:A:x 1:VCC:p 4:GND:p', 17.78)
    d.frame('Fernbus (RS-422)', 14, 104, 402, 284); K('X-CM-1', 80, 150, left=13, wd=25.4)
    for k in (1, 2): y = 124 + 60 * (k - 1); d.box('IC-CM-%d' % k, 190, y, 'RS422'); V('R-CM-%d' % k, 236, y + 4); caps('C-CM-%d' % k, 262, y + 4)
    V('SJ-CM R107', 300, 130, 25.4); caps('C-CM-3', 352, 130); K('X-CM-2', 330, 190); d.text('X-CM-2 nimmt einen Infrarotempfänger auf (über R107 aus 3V3 versorgt).', 290, 214, 1.3)
    # ---- 8
    d.sheet('netzteil', 'Netzteil')
    d.frame('Eingang und Einschaltung', 14, 14, 402, 140); K('X-NT-1', 36, 40); V('F-NT-1 D-NT-1 D-NT-6 L-NT-1', 76, 42); T('T-NT-4', 'PMOS220', 146, 42); V('R-NT-1 R-NT-2 C-NT-1', 164, 42, 17.78); flags(('+14V', 'VIN2'), 30, 78); flags(('VSW',), 60, 78)
    T('T-NT-1', 'NPN', 232, 42); V('R-NT-3 C-NT-2 R-NT-23 R-NT-13', 252, 42); d.box('D-NT-3', 340, 42, 'D3')
    d.box('D-NT-4', 340, 100, 'D3'); V('R-NT-24 R-NT-25', 118, 108); T('T-NT-5', 'NPN', 158, 108); V('R-NT-26', 174, 108); T('T-NT-2', 'NPN', 212, 108); V('R-NT-9 R-NT-10 R-NT-8 R-NT-7', 226, 108); T('T-NT-3', 'PMOS23', 296, 108); V('F-NT-2', 96, 108)
    IC('TPS54283', '1:PVDD1:p 14:PVDD2:p 5:~{EN1}:i 6:~{EN2}:i 9:ILIM2:x 10:SEQ:n 11:BP:x', '2:BOOT1:x 3:SW1:x 7:FB1:i 13:BOOT2:x 12:SW2:x 8:FB2:i 4:GND:p 15:EP:p', 22.86)
    IC('LDO3', '3:IN:p 1:GND:p', '2:OUT:P', 12.7); IC('LDO3b', '2:IN:p 1:GND:p', '3:OUT:P', 12.7)
    d.frame('Schaltregler 7,5 V und 3,3 V', 14, 144, 402, 284); d.box('U$11', 48, 172, 'TPS54283'); caps('C12 C13', 98, 172); V('C5 R5 C3 D2 C4A R6A L-NT-5 C4 R6', 124, 172, 11.43); V('R12 R11 C7 R7', 224, 172, 13.97); caps('C-NT-10 C10 C11', 290, 172, 13.97); V('LED-NT-1 R-NT-28 D-NT-5 F-CM-1', 336, 172, 15.24); flags(('7V5',), 30, 208)
    V('R3 C1 D1 C2A R4A L-NT-4 C2 R4', 124, 236, 11.43); V('P-NT-5 R10 R9 C6 R8', 224, 236, 13.97); caps('C-NT-26', 300, 236); caps('C8 C9', 324, 236, 13.97); V('R-NT-5 LED-NT-3 R-NT-17', 352, 236, 15.24)
    # ---- 9
    d.sheet('netzteil_analog', 'Netzteil analog')
    d.frame('5 V für die Bedieneinheit', 14, 14, 206, 74); V('P-NT-7', 30, 44); caps('C-NT-27 C-NT-6 C-NT-7', 52, 44); d.box('IC-NT-2', 106, 40, 'LDO3'); caps('C-NT-9 C-NT-4', 144, 44); V('LED-NT-2 R-NT-18', 176, 44)
    d.frame('1,2 V für die Abtastratenwandler', 210, 14, 402, 74); V('P-NT-8', 226, 44); caps('C-NT-5 C-NT-25', 250, 44); d.box('IC-SP-3', 296, 40, 'LDO3b'); caps('C-NT-3 C-NT-8', 340, 44)
    IC('DCDC24', '1:CTRL:x 2:-VIN:x 3:-VIN:x 22:+VIN:x 23:+VIN:x 4:4:x 21:21:x 24:24:x', '14:+VOUT:x 9:0V:x 16:0V:x 11:-VOUT:x 10:10:x 12:12:x 13:13:x 15:15:x', 20.32); IC('DCDC8', '2:+VIN:x 1:-VIN:x 3:CTRL:x', '6:+VOUT:x 7:0V:x 8:-VOUT:x 5:5:x', 20.32)
    d.frame('DC/DC-Wandler', 14, 78, 206, 284); V('L-NT-2', 30, 108); caps('C-NT-11', 52, 108); V('P-NT-5A', 76, 108); V('R13 R14', 96, 108); d.box('DC-NT-1A', 80, 150, 'DCDC24'); d.box('DC-NT-1B', 80, 194, 'DCDC8'); d.box('DC-NT-2', 80, 224, 'DCDC8'); V('P-NT-1 P-NT-2 P-NT-3', 140, 150, 20.32); flags(('5VIN', 'ICSP3.IN'), 150, 200); flags(('V+.IN', 'V-.IN', 'AGND'), 134, 236)
    d.text('Bestückt ist DC-NT-1A (Mean Well DCW08A-12). DC-NT-1B und DC-NT-2 sind ein Ersatzplatz und bleiben frei. R13 hält CTRL auf Masse, R14 bleibt frei.', 18, 272, 1.3)
    IC('LT1963A', '2:IN:p 1:~{SHDN}:i 3:GND:p', '4:OUT:P 5:ADJ:i', 15.24); IC('LT3015', '3:IN:p 1:~{SHDN}:i 2:GND:p', '5:OUT:P 4:ADJ:i', 15.24); IC('TRIM', '1:1:x 2:2:x', '3:3:x', 10.16, 'R')
    for k, q in enumerate((('C-NT-13 C-NT-12', 'R-NT-11', 'C-NT-17 C-NT-16', 'IC-NT-3', 'LT1963A', 'R-NT-19 R-NT-20', 'R2', 'C-NT-20 C-NT-21', 'LED-NT-4 R-NT-15'), ('C-NT-15 C-NT-14', 'R-NT-12', 'C-NT-19 C-NT-18', 'IC-NT-4', 'LT3015', 'R-NT-21 R-NT-22', 'R1', 'C-NT-22 C-NT-23', 'LED-NT-5 R-NT-16'))):
        y = 78 + 84 * k; d.frame(('+12 V analog', '-12 V analog')[k], 210, y, 402, y + 80); V(q[0], 226, y + 26); V(q[1], 260, y + 26); V(q[2], 278, y + 26); d.box(q[3], 330, y + 22, q[4]); V(q[5], 366, y + 26); d.box(q[6], 240, y + 62, 'TRIM'); V(q[7], 284, y + 62); V(q[8], 326, y + 62)
    d.frame('Masseverbindung', 210, 246, 402, 284); d.box('SW102', 236, 266, 'TL2201'); V('C-NT-24 P-NT-4', 266, 266, 18)
