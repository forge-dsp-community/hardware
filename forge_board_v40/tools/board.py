"""Grundplatine V4.0 (FORGE_BASE_II, Serie 96): Bauteile und Netze nach dem Original-Schaltplan (einzige Quelle für Schaltplan und Platine)."""
import math
from fp import F, two, dual, quad, hdr, pad, line, circ, box
NAME, LIB = 'forge_board_v40', 'forge_board'
TITLE, REV, PAPER = 'Forge Grundplatine V4.0 (96-Serie) - Nachbau', '4.0', 'A2'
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
F('L-SRR1260', two(10.0, 3.3, 5.7), (12.5, 12.5), 'Inductor_SMD.3dshapes/L_Bourns-SRR1260.step', 'Speicherdrossel Bourns SRR1260', silk='corners')
F('R1210', two(2.8, 1.65, 2.7), (3.2, 2.6), 'Resistor_SMD.3dshapes/R_1210_3225Metric.step', 'Widerstand oder Ferrit 1210')
F('R1206', two(2.8, 1.65, 1.8), (3.2, 1.6), 'Resistor_SMD.3dshapes/R_1206_3216Metric.step', 'Widerstand, Kondensator oder Sicherung 1206')
F('D-SMB', two(4.3, 2.2, 2.6), (4.6, 3.6), 'Diode_SMD.3dshapes/D_SMB.step', 'Diode SMB, Pad 1 = Kathode', 'bar')
F('R2512', two(5.6, 1.95, 3.3), (6.3, 3.2), 'Resistor_SMD.3dshapes/R_2512_6332Metric.step', 'Widerstand 2512')
F('D-SMA', two(4.1, 2.1, 2.2), (4.4, 2.7), 'Diode_SMD.3dshapes/D_SMA.step', 'Diode SMA, Pad 1 = Kathode', 'bar')
F('D-SMC', two(7.4, 3.0, 4.0), (6.9, 5.9), 'Diode_SMD.3dshapes/D_SMC.step', 'Diode, Pads für SMC und SMA, Pad 1 = Kathode', 'bar', cy=0)
F('LED0805', two(2.03, 1.15, 1.15), (2.0, 1.25), 'LED_SMD.3dshapes/LED_0805_2012Metric.step', 'LED 0805, Pad 1 = Kathode', 'bar')
F('LED-3MM', [pad(1, -1.27, 0, 1.6, 1.6, 'tht', .8, 'rect'), pad(2, 1.27, 0, 1.6, 1.6, 'tht', .8, 'circle')], (3.8, 3.8), 'LED_THT.3dshapes/LED_D3.0mm.step', 'LED 3 mm, Pad 1 = Kathode', attr='tht', off=(-1.27, 0, 0), extra=circ('F.SilkS', 0, 0, 2.0))
for d, p, w, m in ((14, 5.08, 2.6, 'D13.0mm_P5.00mm'), (10, 5.08, 2.6, 'D10.0mm_P5.00mm'), (8, 3.5, 1.7, 'D8.0mm_P3.50mm'), (6.3, 2.54, 1.55, 'D6.3mm_P2.50mm')):
    F('ELKO-%g' % d, [pad(1, -p / 2, 0, w, w, 'tht', 1.0 if w > 2 else .8, 'roundrect', .3), pad(2, p / 2, 0, w, w, 'tht', 1.0 if w > 2 else .8, 'rect')], (d - 1 if d > 13 else d, d - 1 if d > 13 else d), 'Capacitor_THT.3dshapes/CP_Radial_%s.step' % m, 'Elko stehend, D %g mm, Raster %g mm, Pad 1 = Plus' % (d, p), 'plus', attr='tht', off=(-p / 2, 0, 0), extra=circ('F.SilkS', 0, 0, d / 2))
F('SOT-23', [pad(1, -1.1, -.96, 1.35, 1.0), pad(2, -1.1, .96, 1.35, 1.0), pad(3, 1.1, 0, 1.35, 1.0)], (1.3, 2.9), 'Package_TO_SOT_SMD.3dshapes/SOT-23.step', 'SOT-23', silk='sides')
F('SOT-363', dual(6, .65, .85, .95, .4), (1.25, 2.0), 'Package_TO_SOT_SMD.3dshapes/SOT-363_SC-70-6.step', 'SOT-363', 'dot')
F('SOT-89', [pad(1, -1.5, 2.0, .75, 1.4), pad(2, 0, 2.0, .75, 1.4), pad(3, 1.5, 2.0, .75, 1.4), pad(2, 0, -1.35, 2.1, 2.9, shape='rect')], (4.5, 2.5), 'Package_TO_SOT_SMD.3dshapes/SOT-89-3.step', 'SOT-89-3, Fahne an Pad 2', silk='sides', rot=(0, 0, 90))
F('SOIC-8W', dual(8, 1.27, 3.3, 2.3, .85), (5.3, 5.3), 'Package_SO.3dshapes/SOIC-8_5.3x5.3mm_P1.27mm.step', 'SOIC-8 5,3 mm breit (208 mil)', 'dot', silk='sides')
F('SOIC-16', dual(16, 1.27, 3.22, 1.15, .6), (4.4, 10.3), 'Package_SO.3dshapes/SOIC-16_4.55x10.3mm_P1.27mm.step', 'SOIC-16 4,4 mm breit', 'dot', silk='sides')
F('HTSSOP-14-EP', dual(14, .65, 2.96, 1.55, .4) + [pad(15, 0, 0, 3.0, 4.0, shape='rect')], (4.4, 5.0), 'Package_SO.3dshapes/HTSSOP-14-1EP_4.4x5mm_P0.65mm_EP3.4x5mm.step', 'HTSSOP-14 mit Kühlfläche (TI PWP)', 'dot')
F('TSSOP-38-EP', dual(38, .5, 2.88, 1.2, .3) + [pad(39, 0, 0, 3.05, 5.08, shape='rect')], (4.4, 9.7), 'Package_SO.3dshapes/TSSOP-38_4.4x9.7mm_P0.5mm.step', 'TSSOP-38 4,4x9,7 mm mit Kühlfläche (TI DCP)', 'dot', silk='sides')
F('TQFP-64', quad(64, .8, 7.7, 1.5, .5), (14, 14), 'Package_QFP.3dshapes/TQFP-64_14x14mm_P0.8mm.step', 'TQFP-64 14x14 mm, Raster 0,8 mm', silk='corners', extra=circ('F.SilkS', -5.9, -5.9, .4))
F('LQFP-48', quad(48, .5, 4.15, 1.4, .28), (7, 7), 'Package_QFP.3dshapes/LQFP-48_7x7mm_P0.5mm.step', 'LQFP-48 7x7 mm, Raster 0,5 mm', silk='corners', extra=circ('F.SilkS', -2.6, -2.6, .3))
F('HVQFN-16', quad(16, .5, 1.5, .85, .28) + [pad(17, 0, 0, 1.45, 1.45, shape='rect')], (3, 3), 'Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.45x1.45mm.step', 'HVQFN-16 3x3 mm (SOT758-1)', 'dot')
F('RN-4x1206', dual(8, 1.27, 1.06, 1.1, .75), (3.2, 5.1), 'Resistor_SMD.3dshapes/R_Array_Convex_4x1206.step', 'Widerstandsnetzwerk 4x, Raster 1,27 mm (CTS 743C083)', 'dot')
F('RN-4x0603', dual(8, .8, .78, .78, .5), (1.6, 3.2), 'Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step', 'Widerstandsnetzwerk 4x0603', 'dot')
F('RN-2x0603', dual(4, .8, .78, .8, .55), (1.6, 1.6), 'Resistor_SMD.3dshapes/R_Array_Convex_2x0603.step', 'Widerstandsnetzwerk 2x0603', 'dot')
F('U.FL-Q', [pad(1, 1.35, 0, 1.0, 1.05, shape='rect'), pad(2, 0, -1.23, 2.35, 1.15, shape='rect'), pad(2, 0, 1.23, 2.35, 1.15, shape='rect')], (2.6, 2.6), 'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step', 'U.FL Hirose U.FL-R-SMT-1, Pads wie Original')
F('OSZI-5032', [pad(1, -1.29, 1.18, 1.75, 1.6), pad(2, 1.29, 1.18, 1.75, 1.6), pad(3, 1.29, -1.18, 1.75, 1.6), pad(4, -1.29, -1.18, 1.75, 1.6)], (5.0, 3.2), 'Oscillator.3dshapes/Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm.step', 'Quarzoszillator 5,0x3,2 mm (Abracon ASF1)', silk='sides', extra=circ('F.SilkS', -2.75, 1.7, .1, .1, 'yes'))
F('TRIM-SMD', [pad(1, -2.54, -2.15, 1.2, 3.0, shape='rect'), pad(2, 0, 2.35, 1.2, 3.0, shape='rect'), pad(3, 2.54, -2.15, 1.2, 3.0, shape='rect')], (6.9, 4.9), 'Potentiometer_SMD.3dshapes/Potentiometer_Bourns_3224W_Vertical.step', 'Trimmer SMD, Raster wie Original (Bourns 3224W)', silk='box')
F('SJ2', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, offen', attr='jp', crtyd=())
F('SJ2-zu', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, ab Werk geschlossen (Steg auftrennbar)', attr='jp', tie='1, 2', extra=line('F.Cu', (-.22, 0), (.22, 0), .2), crtyd=())
for n, a, b in (('2x02', 2, 2), ('2x03', 2, 3), ('2x04', 2, 4), ('2x06', 2, 6), ('1x04', 1, 4)):
    F('STL-' + n, hdr(a, b, 2.54, 1.0, 1.6, 'row'), (2.54 * a, 2.54 * b), 'Connector_PinHeader_2.54mm.3dshapes/PinHeader_%s_P2.54mm_Vertical.step' % n, 'Stiftleiste %s, Raster 2,54 mm' % n, attr='tht', silk='box', off=(-(a - 1) * 1.27, (b - 1) * 1.27, 0))
for n, b in (('2x05', 5), ('2x03', 3)):
    F('WTL-' + n, hdr(2, b, 2.54, 1.0, 1.6, 'row'), (5.08, 2.54 * b), 'Connector_PinHeader_2.54mm.3dshapes/PinHeader_%s_P2.54mm_Horizontal.step' % n, 'Stiftleiste %s abgewinkelt, Raster 2,54 mm' % n, attr='tht', silk='box', off=(-1.27, (b - 1) * 1.27, 0))
F('SJ3-23', [pad(1, -1.1, 0, .5, 1.1), pad(2, 0, 0, 1.35, 1.1), pad(3, 1.1, 0, .5, 1.1)], (2.8, 1.2), None, 'Lötbrücke 3-fach, 2-3 ab Werk geschlossen (Steg auftrennbar)', attr='jp', tie='2, 3', extra=line('F.Cu', (.4, 0), (1.0, 0), .2), crtyd=())
F('STL2-2x03', hdr(2, 3, 2.0, .8, 1.35, 'row'), (4.0, 6.0), 'Connector_PinSocket_2.00mm.3dshapes/PinSocket_2x03_P2.00mm_Vertical.step', 'Buchsenleiste 2x03, Raster 2,0 mm', attr='tht', silk='box', off=(1.0, 2.0, 0))
F('KL-1x04-381', [pad(i + 1, (i - 1.5) * 3.81, 0, 1.6, 3.1, 'tht', 1.1, 'rect' if i == 0 else 'oval') for i in range(4)], (16.2, 9.2), 'Connector_Phoenix_MC.3dshapes/PhoenixContact_MC_1,5_4-G-3.81_1x04_P3.81mm_Horizontal.step', 'Stiftwanne 1x04 abgewinkelt, Raster 3,81 mm', attr='tht', center=(0, -3.6), off=(-5.715, 0, 0), rot=(0, 0, 180), silk='box', crtyd=())
TO = lambda n, w: [pad(i + 1, (i - 1) * 2.54, 0, w, 2.6, 'tht', 1.05, 'rect' if i == 0 else 'oval') for i in range(3)]
F('TO-220-3', TO(3, 1.6), (10.2, 4.5), 'Package_TO_SOT_THT.3dshapes/TO-220-3_Vertical.step', 'TO-220-3 stehend, zum Kühlkörper', attr='tht', off=(-2.54, 0, 0), center=(0, -.95), silk='box')
F('TO-220-5', [pad(i + 1, (i - 2) * 1.75, 0 if i % 2 else 1.78, 1.3, 2.4, 'tht', .85, 'rect' if i == 0 else 'oval') for i in range(5)], (10.4, 18.5), 'Package_TO_SOT_THT.3dshapes/TO-220-5_P3.4x3.7mm_StaggerOdd_Lead3.8mm_Vertical.step', 'TO-220-5, liegt flach auf der Unterseite', attr='tht', center=(0, 12.3), silk='box')
F('SIP-8', [pad(n, 0, (n - 4.5) * 2.54, 2.6, 1.4, 'tht', 1.0, 'rect' if n == 1 else 'oval') for n in (1, 2, 3, 5, 6, 7, 8)], (9.5, 22.8), 'Converter_DCDC.3dshapes/Converter_DCDC_muRata_CRE1xxxxxxSC_THT.step', 'DC/DC-Wandler SIP-8 (WRA_S-3W)', attr='tht', center=(1, 0), silk='box')
F('DIL-24-DCDC', [pad(n, -7.62, (n - 6.5) * 2.54, 2.3, 1.2, 'tht', .8, 'rect' if n == 1 else 'oval') for n in (1, 2, 3, 4, 9, 10, 11, 12)] + [pad(n, 7.62, (18.5 - n) * 2.54, 2.3, 1.2, 'tht', .8, 'oval') for n in (13, 14, 15, 16, 21, 22, 23, 24)], (20.8, 32.8), None, 'DC/DC-Wandler DIL-24', attr='tht', silk='box')
F('TOSLINK', [pad(1, -2.54, 0, 1.3, 1.3, 'tht', .8, 'rect'), pad(2, 0, 0, 1.3, 1.3, 'tht', .8, 'circle'), pad(3, 2.54, 0, 1.3, 1.3, 'tht', .8, 'circle'), pad(4, -2.54, -2.71, 1.6, 1.6, 'tht', 1.0, 'circle'), pad(5, 2.54, -2.71, 1.6, 1.6, 'tht', 1.0, 'circle')] + [pad('', x, -5.25, 1.8, 1.8, 'npth', 1.8, 'circle') for x in (-2.79, 2.79)], (9.7, 13.6), None, 'Toslink-Buchse mit Klappe, liegend', attr='tht', center=(0, -5.5), silk='box')
F('CINCH-DUAL', [pad(1, -6.98, 0, 2.6, 5.1, 'tht', (2.1, 2.1), 'oval'), pad(2, -11.09, 5.04, 1.7, 1.7, 'tht', 1.1, 'circle'), pad(3, 6.98, 0, 2.6, 5.1, 'tht', (2.1, 2.1), 'oval'), pad(4, 2.88, 5.04, 1.7, 1.7, 'tht', 1.1, 'circle')] + [pad('', x, 0, 2.2, 3.65, 'npth', (2.2, 3.65), 'oval') for x in (-11.65, 11.65)], (25.4, 14), None, 'Doppel-Cinch-Buchse, liegend', attr='tht', center=(0, -1.6), silk='', crtyd=())
F('TL2201', [pad(3 * j + i + 1, (i - 1) * 2.5, (j - .5) * 5.34, 1.3, 2.3, 'tht', .8, 'rect' if i + j == 0 else 'oval') for j in (0, 1) for i in range(3)], (8.5, 8.5), 'Button_Switch_THT.3dshapes/SW_E-Switch_EG1271_SPDT.step', 'Druckschalter E-Switch TL2201 (2x UM)', attr='tht', silk='box')
RJ = {}
for j, x0 in ((0, 224), (1, 410)):
    for k in range(4): RJ['%d-%d' % (j + 1, 8 - 2 * k)] = (x0 + 24 * k, 1429); RJ['%d-%d' % (j + 1, 7 - 2 * k)] = (x0 + 12 + 24 * k, 1450)
for n, x in zip(('1-L1A', '1-L1K', '1-L2A', '1-L2K', '2-L1A', '2-L1K', '2-L2A', '2-L2K'), (185, 212, 320, 347, 371, 398, 506, 533)): RJ[n] = (x, 1372)
F('RJ45-DUAL', [pad(n, Q(x - 359), Q(y - 1440), 1.45 if 'L' not in n else 1.5, 1.45 if 'L' not in n else 1.5, 'tht', .9, 'circle') for n, (x, y) in RJ.items()] + [pad('SH', s * 16.0, 0, 2.1, 2.1, 'tht', 1.6, 'circle') for s in (-1, 1)] + [pad('', s * 14.22, 3.43, 3.25, 3.25, 'npth', 3.25, 'circle') for s in (-1, 1)], (32, 21), None, 'Doppel-RJ45-Buchse mit LEDs', attr='tht', center=(0, 3.2), silk='', crtyd=())
q = []
for k in range(16): q.append(pad(k + 1, 1.5 if k % 2 == 0 else -1.44, (7.5 - k) * .5, 1.1 if k % 2 == 0 else 1.4, .3))
F('FFC-16', q + [pad('MP', x, y * 4.79, 1.9, .9) for x in (-1.35, 1.35) for y in (-1, 1)], (4.6, 11.5), 'Connector_FFC-FPC.3dshapes/Hirose_FH12-16S-0.5SH_1x16-1MP_P0.50mm_Horizontal.step', 'FFC-Buchse 16-polig, Raster 0,5 mm, stehend (Hirose FH12-16S-0.5SV)', silk='')
q = []                                                  # gemeinsame Pads mit der Wandlerkarte: halbe Bohrungen an der Kante, dazu Pads nach links
for k in range(20): q += [dict(pad(k + 1, .17, (9.5 - k) * 2.0, 1.4, 1.4, 'tht', .6, 'circle'), cast=1), dict(pad(k + 21, -.68, (9.5 - k) * 2.0 + .68, .95, .75, 'smdF', shape='oval'), a=45)]
F('KANTE-1x20', q, None, desc='Kantenanschluss 1x20, Raster 2,0 mm, halbe Bohrungen zur Wandlerkarte', attr='jp')
def slot(name, L, R, desc):
    """Schlitz für eine Steckkarte: Pads auf der Unterseite; Ursprung = Schlitzmitte oben (px-Maße)"""
    F(name, [pad(n, Q(x), Q(y), Q(w), Q(h), 'smdB', shape='rect') for n, x, y, w, h in L + R], None, desc=desc, attr='jp')
slot('SCHLITZ-EIN', [(1, -21, 8, 14.5, 12.5), (2, -21, 32, 14.5, 12.5), (3, -21, 62, 14.5, 14.5), (4, -21, 92, 14.5, 14.5), (5, -21, 122, 14.5, 14.5)], [(6, 21, 62, 14.5, 14.5), (7, 21, 92, 14.5, 14.5), (8, 21, 122, 14.5, 14.5)], 'Schlitz für eine Eingangskarte')
slot('SCHLITZ-AUS', [(n, -20.5, y, 14.5, h) for n, y, h in ((1, 1147.5 - 1177.5, 14.5), (2, 0, 14.5), (3, 30, 14.5), (4, 60, 12.5), (5, 84, 12.5), (6, 108, 12.5), (7, 132, 12.5))], [(8, 21.5, -30, 14.5, 14.5), (9, 21.5, 0, 14.5, 14.5), (10, 21.5, 30, 14.5, 14.5)], 'Schlitz für eine Ausgangskarte')
slot('SCHLITZ-MCLK', [(3, -20, -44.5, 14, 14.5), (9, -20, 46, 14, 14.5)], [(n, 21, y - 942, w, h) for n, y, w, h in ((1, 870.5, 14, 14.5), (2, 897.5, 14, 14.5), (4, 915.5, 10, 6.5), (5, 928.5, 10, 6.5), (6, 942.5, 10, 6.5), (7, 955.5, 10, 6.5), (8, 969.5, 10, 6.5), (10, 987.5, 14, 14.5), (11, 1014.5, 14, 14.5))], 'Schlitz für die Taktplatine')
F('AUFLAGE', [dict(pad(1, 0, 0, 2.4, 2.4, 'tht', 1.95, 'rect'), cast=1)], None, desc='Eckpad zur Wandlerkarte', attr='jp')
F('M3-GND', [pad(1, 0, 0, 4.7, 4.7, 'tht', 3.2, 'circle')], None, desc='Befestigung M3, mit Masse verbunden', attr='jp')
F('LOETPUNKT', [pad(1, 0, 0, 1.7, 1.7, 'tht', 1.1, 'circle')], None, desc='Lötpunkt für einen Draht', attr='jp')
F('LOCH-3.2', [pad('', 0, 0, 3.2, 3.2, 'npth', 3.2, 'circle')], (6, 6), None, 'Befestigungsloch M3', attr='jp', crtyd=())
NOREF = ('AUFLAGE', 'LOCH-3.2')
# ---- Bauteile
PARTS = []; NEAR = {}
def P(ref, value, fp, nets, mpn='', at=None, side='F', near=None, **k):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, nets={str(i + 1): n for i, n in enumerate(nets)} if not isinstance(nets, dict) else nets, mpn=mpn, at=at, **k))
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
for i, (r, c, x) in enumerate((('LED103', 'grün', 605), ('LED102', 'gelb', 662), ('LED101', 'rot', 719))): P(r, c, 'LED-3MM', ('LED.K%d' % (3 - i), 'LED%d' % (3 - i)), '', at(x, 567, 270))
P('RN105', '4x120R', 'RN-4x0603', ['GND', 'GND', 'GND', None, None, 'LED.K1', 'LED.K2', 'LED.K3'], 'CAY16-121J4LF', at(551, 574, 0))
P('X-COM', '2x06', 'STL-2x06', ['GND', 'GND', 'FIRMWARE.UPDATE', 'EXT.USB.MICROSD.SPI.CS', 'EXT.USB.TX', 'SPI.1.MOSI', 'EXT.USB.RX', 'SPI.1.SCK', 'EXT.USB.DTR_DSR', 'SPI.1.MISO', '3V3', 'EXT.USB.MICROSD'], '', at(610, 426, 0))
P('IC-DS-3', '24LC512', 'SOIC-8W', ['DS3.A0', 'GND', '3V3', 'GND', 'I2C.1.SDA', 'I2C.1.SCL', 'GND', '3V3'], '24LC512-I/SM', at(635.5, 1021, 90)); P('SJ-DS3', 'offen', 'SJ2', ('DS3.A0', '3V3'), at=at(617, 1087, 0), nobom=True); Cs('C105', '100nF', '3V3', near='IC-DS-3')
P('RN2', '2x2K2', 'RN-2x0603', ['~{RST.1.DEVICES}', '~{RST.2.DEVICES}', 'GND', 'GND'], 'CAY10-222J4LF', at(857, 702, 270))
P('X-EXT_AUDIO', '2x04', 'STL-2x04', ['GND', '3V3', '~{RST.2.DEVICES}', 'EXT.BT.PAIRING', 'EXT.BT.ON_OFF', 'RTX.BT.RX', 'GND', 'RTX.BT.TX'], '', at(328, 819))
P('X105', 'FH12-16S-0.5SV', 'FFC-16', {**{str(i): 'GND' for i in range(1, 16, 2)}, '2': 'SPI.1.SCK', '4': 'SPI.1.MISO', '6': 'SPI.1.MOSI', '8': 'EXT.DISPLAY.SPI.CS', '10': 'I2C.2.SDA', '12': 'I2C.2.SCL', '14': 'EXT.DISPLAY.INT', '16': '3V3', 'MP': 'GND'}, 'FH12-16S-0.5SV(55)', at(712, 941.5, 0))
P('IC105', 'TLP281-4', 'SOIC-16', ['3V3', 'GSW.K1', '3V3', 'GSW.K2', '3V3', 'GSW.K3', '3V3', 'NT.PWR.CTRL.K', 'GND', 'CPU.PWR.CTRL.IN', 'GND', 'IMPG3', 'GND', 'IMPG2', 'GND', 'IMPG1'], 'TLP281-4(GB-TP,J,F)', at(776.5, 326.5, 0))
Cs('C104', '100nF', '3V3', at=at(760, 246), near='IC105')
for i, (r, c, x) in enumerate((('R116', 'C111', 'X8.9'), ('R117', 'C112', 'X8.8'), ('R115', 'C110', 'X8.7'))): Rs(r, '270R', 'GSW.K%d' % (i + 1), x); Cs(c, '100nF', 'GSW.K%d' % (i + 1), x)
P('U$8', '2x05', 'WTL-2x05', ['X8.1', 'X8.2', 'X8.3', 'VOL1.X', 'VOL2.X', 'GND', 'X8.7', 'X8.8', 'X8.9', 'GND'], '', at(640, 205, 90))
P('D100', 'BAS16VY', 'SOT-363', ['GSW2', 'GSW1', 'GSW3', 'X8.3', 'X8.2', 'X8.1'], 'BAS16VY,115', at(595, 250, 90))
for g, r, d, c, s, f in (('1', 'R105', 'D103', 'C124', 'R112', 'P-VOL-1'), ('2', 'R104', 'D101', 'C125', 'R113', 'P-VOL-2')):
    Rs(r, '6K8', '3V3', 'GVOL' + g); P(d, 'BAS16VY', 'SOT-363', ['GVOL' + g, 'D%s.1' % g, 'D%s.2' % g, 'GND', 'D%s.2' % g, 'D%s.1' % g], 'BAS16VY,115', at(470, 334 if g == '1' else 372, 270))
    Cs(c, '1uF', 'GVOL' + g); Rs(s, '120R', 'GVOL' + g, 'VOL%s.F' % g); Fb(f, 'VOL%s.F' % g, 'VOL%s.X' % g)
for i in range(5): P('SJ-OPT%d' % (i + 1), 'offen', 'SJ2', ('GND', OPT[i]), at=at(*((600, 605 + 18 * i, 0) if i < 4 else (688, 832, 180))), side='B', nobom=True)
# == 2 DSP ==
D1 = ['DSP.1.IN.%d' % i for i in (1, 2, 3, 4)]
P('IC102', 'TAS3108', 'TSSOP-38-EP', ['DSP.AVSS', 'DSP.VRPLL', 'DSP.AVSS', None, 'DSP.MCLK.IN', 'GND', 'GND', None, '3V3', 'GND', *D1, 'I2C.1.SDA', 'I2C.1.SCL', 'DSP.SDA2', 'DSP.SCL2', 'DSP.1.LRCLK', 'DSP.1.SCLK.IN', 'DSP.1.MCLK', 'DSP.1.BCLK.IN', 'DSP.1.BCLK.OUT', 'DSP.1.OUT.4', 'DSP.1.OUT.3', 'DSP.1.OUT.2', 'DSP.1.OUT.1', 'DSP.VRDIG', 'GND', '3V3', '3V3', '~{RST.1.DEVICES}', 'GND', 'DSP.PLL0', 'GND', 'GND', 'GND', 'DSP.AVDD', 'GND'], 'TAS3108DCPR', at(1087, 955, 0))
P('IC103', '24LC512', 'SOIC-8W', ['GND', 'GND', 'GND', 'GND', 'DSP.SDA2', 'DSP.SCL2', 'GND', '3V3'], '24LC512-I/SM', at(1161, 1050, 180))
Cs('C118', '10nF', 'DSP.VRPLL', 'DSP.AVSS'); Fb('P-DSP-1', 'DSP.AVSS', 'GND'); Cs('C113', '100nF', 'DSP.AVDD', 'DSP.AVSS'); Cs('C114', '10uF', 'DSP.AVDD', 'DSP.AVSS'); Rs('R118', '3R3', 'DSP.AVDD', '3V3'); Cs('C117', '4,7uF', 'DSP.VRDIG')
for r, v in (('C115', '100nF'), ('C116', '10uF'), ('C121', '10uF'), ('C122', '100nF')): Cs(r, v, '3V3', near='IC102')
Cs('C123', '100nF', '3V3', near='IC103'); Rs('R121', '10K', '3V3', 'DSP.SCL2'); Rs('R122', '10K', '3V3', 'DSP.SDA2'); Rs('R119', '3R3', 'I2C.1.SCL', 'DSP.SCL2'); Rs('R120', '3R3', 'I2C.1.SDA', 'DSP.SDA2')
P('Q-OZ-1', '24,576 MHz', 'OSZI-5032', ['OZ1.VCC', 'GND', 'OZ1.FO', 'OZ1.VCC'], 'ASF1-24.576MHZ-N-K-S', at(990, 874)); Cs('C-OZ-1', '10nF', 'OZ1.VCC'); Fb('P-DSP-2', 'OZ1.VCC', '3V3'); Rs('CR-OZ-2', '0R0', 'OZ1.FO', 'DSP.MCLK.IN')
P('X-MCLK', 'Taktplatine', 'SCHLITZ-MCLK', ['3V3', 'GND', 'GND', None, 'CLK.2', 'GND', 'I2C.1.SDA', 'I2C.1.SCL', 'GND', 'GND', '7V5.MCLK'], '', at(918.5, 942, 0), nobom=True)
P('RN3', '4x47R', 'RN-4x1206', ['DSP.1.IN.1', 'DSP.1.IN.2', 'DSP.1.IN.3', 'DSP.1.IN.4', 'CT7302.1.SDATA', 'AD.3', 'AD.2', 'AD.1'], '743C083470JP', at(1222, 796.5, 90))
for i, y in ((1, 720), (2, 738), (3, 756)): P('SJ-AD%d' % i, 'AD', 'SJ3-23', ('CT7302.2.SDATA', 'AD.%d' % i, 'AD.OUT.%d' % i), at=at(1226, y, 0), nobom=True)
P('SJ-PLL', '24,576 MHz', 'SJ3-23', ('GND', 'DSP.PLL0', '3V3'), at=at(1132, 911.5, 0), side='B', nobom=True); P('SJ-CLK', 'offen', 'SJ2', ('CLK.2', 'OZ1.FO'), at=at(979.5, 925, 0), nobom=True)
P('RN1', '4x47R', 'RN-4x1206', ['DSP.1.MCLK', 'DSP.1.BCLK.IN', 'DSP.1.BCLK.OUT', 'DSP.1.LRCLK', 'DSP.LRCLK', 'DSP.BCLK.OUT', 'DSP.BCLK.IN', 'DSP.MCLK'], '743C083470JP', at(1259, 879, 0))
P('RN101', '4x47R', 'RN-4x1206', ['DSP.1.OUT.1', 'DSP.1.OUT.2', 'DSP.1.OUT.3', 'DSP.1.OUT.4', 'DA.IN.4', 'DA.IN.3', 'DA.IN.2', 'DA.IN.1'], '743C083470JP', at(1259, 972, 0))
P('X108', '2x03', 'STL2-2x03', ['DSP.SELECT', None, 'GND', 'GND', '3V3', '3V3'], '', at(983.5, 773.5, 270))
bus = ['DA.IN.4', 'DA.IN.3', 'DA.IN.2', 'DA.IN.1', 'DSP.LRCLK', 'DSP.BCLK.OUT', 'DSP.BCLK.IN', 'DSP.MCLK', '~{RST.2.DEVICES}', 'OVF-DA.LOCK', None, 'AD.OUT.3', 'AD.OUT.2', 'AD.OUT.1', 'I2C.2.SDA', 'I2C.2.SCL', 'I2C.1.SCL', 'I2C.1.SDA', '~{RST.1.DEVICES}', 'OVF-AD']
P('X109', '1x20', 'KANTE-1x20', bus + bus, '', at(1298.5, 773.5, 0), nobom=True)
# == 3 S/PDIF ==
for s, x, y in (('1', 953, 588), ('2', 1147, 588)):
    n = lambda t: 'CT7302.%s.%s' % (s, t)
    P('CT7302.' + s, 'CT7302', 'LQFP-48', ['IN.I2S.SDATA.0', 'IN.I2S.LRCLK.0', None, None, None, 'GND', '1V2', 'GND', 'GND', '3V3', 'CT7302.MCLK', None, None, 'DSP.BCLK.IN', 'DA.IN.4', 'DSP.LRCLK', 'I2C.1.SCL', 'I2C.1.SDA', n('INT'), '3V3', 'GND', n('POR5') if s == '2' else None, n('POR4'), None,
        n('DSD-MODE'), 'GND', 'GND', 'GND', n('AVDD'), 'GND', 'DSP.LRCLK', n('SDATA'), 'DSP.BCLK.IN', '3V3', 'GND', None, n('STATUS-OUT'), None, 'OUT.SPDIF.1' if s == '2' else None, '3V3', 'GND', 'IN.SPDIF.0', 'IN.SPDIF.1', 'IN.SPDIF.2', 'IN.SPDIF.3', 'IN.SPDIF.4P', 'IN.SPDIF.4N', 'IN.I2S.BCLK.0'], 'CT7302CL', at(x, y, 0))
P('RN4', '2x10K', 'RN-2x0603', ['CT7302.2.POR5', 'CT7302.2.POR4', '3V3', '3V3'], 'CAY10-103J4LF', at(1208, 648, 0))
Rs('R17', '10K', '3V3', 'CT7302.2.SDATA', z='0603'); Rs('R16', '10K', '3V3', 'CT7302.1.SDATA', z='0603'); Rs('R15', '10K', '3V3', 'CT7302.1.POR4', z='0603')
for s, fb, c in (('2', 'P-SP-10', (24, 23, 25, 26, 21, 22, 28, 27, 30, 29, 32, 31)), ('1', 'P-SP-5', (35, 36, 33, 34, 37, 38, 43, 44, 40, 39, 41, 42))):
    Fb(fb, '1V2', 'CT7302.%s.AVDD' % s)
    for i, k in enumerate(c): Cs('C-SP-%d' % k, ('1uF', '100nF')[i % 2], ('1V2', '3V3', '3V3', '3V3', '3V3', 'CT7302.%s.AVDD' % s)[i // 2], near='CT7302.' + s, z='0603', at={39: at(1027, 552, 90), 40: at(1049, 552, 90), 29: at(1220, 552, 90), 30: at(1243, 552, 90)}.get(k))
P('U1', 'PCA9554A', 'HVQFN-16', ['GND', None, 'CT7302.2.STATUS-OUT', 'CT7302.2.DSD-MODE', 'CT7302.2.INT', 'GND', 'CT7302.1.DSD-MODE', 'CT7302.1.STATUS-OUT', 'CT7302.1.INT', None, 'EXT.CT7302.INT', 'I2C.1.SCL', 'I2C.1.SDA', '3V3', 'GND', 'GND', 'GND'], 'PCA9554ABS,118', at(1022.7, 706, 180)); Cs('C-SP-45', '100nF', '3V3', near='U1', z='0603', at=at(967, 724))
P('Q-OZ-2', '24,576 MHz', 'OSZI-5032', ['OZ2.VCC', 'GND', 'OZ2.FO', 'OZ2.VCC'], 'ASF1-24.576MHZ-N-K-S', at(836.5, 477)); Cs('C-OZ-2', '10nF', 'OZ2.VCC'); Fb('P-DSP-3', 'OZ2.VCC', '3V3'); Rs('R18', '50R', 'OZ2.FO', 'CT7302.MCLK')
P('MCLK-SPDIF', 'MCLK', 'U.FL-Q', ('CT7302.MCLK', 'GND'), 'U.FL-R-SMT-1(10)', at(830, 567, 90)); P('EXT-SPDIF', 'S/PDIF', 'U.FL-Q', ('IN.SPDIF.0', 'GND'), 'U.FL-R-SMT-1(10)', at(1030, 468))
P('OPT-IN', 'Toslink-Empfänger', 'TOSLINK', ['OPT.OUT', 'GND', 'SPV', 'GND', 'GND'], '', at(787, 195, 0)); P('OPT-OUT', 'Toslink-Sender', 'TOSLINK', ['TX.GND', 'TX.VCC', 'TX.IN', 'GND', 'GND'], '', at(907, 195, 0))
Cs('C-SP-12', '100nF', 'SPV', z='0603'); Cs('C-SP-2', '10uF', 'SPV', z='0603'); Cs('C-SP-21X', '100nF', 'TX.IN', z='0603'); Cs('C-SP-3', '10uF', 'TX.IN', z='0603'); Cs('C-SP-1', '100nF', 'TX.VCC', z='0603'); Cs('C-SP-4', '10uF', 'TX.VCC', z='0603')
P('JP1', '2x04', 'STL-2x04', ['GND', 'TX.GND', 'TX.VCC', 'EXT.SP', 'SPV', 'OPT.OUT', 'TX.IN', 'OUT.SPDIF.1'], '', at(899, 384, 90))
Rs('R22', '22R', 'OPT.OUT', 'SP2.C', z='0603'); Rs('R21', '150R', 'SP2.C', 'SPV', z='0603'); Cs('C-SP-5', '100nF', 'SP2.C', 'IN.SPDIF.2', z='0603'); Rs('R23', '22R', 'EXT.SP', 'SP3.C', z='0603'); Rs('R24', '150R', 'SP3.C', 'SPV', z='0603'); Cs('C-SP-6', '100nF', 'SP3.C', 'IN.SPDIF.3', z='0603'); Fb('P-SP-2', 'SPV', '3V3')
P('JP2', '2x02', 'STL-2x02', ['IN.SPDIF.1', 'IN.I2S.BCLK.0', 'IN.I2S.LRCLK.0', 'IN.I2S.SDATA.0'], '', at(959, 468, 90))
# == 4 Eingänge ==
for k, (j, x) in enumerate((('X-IN-1/2', 1807), ('X-IN-3/4', 1472), ('X-IN-5/6', 1138))):
    P(j, 'Doppel-Cinch', 'CINCH-DUAL', ['%s.%d' % (j, i) for i in (1, 2, 3, 4)], '', at(x, 159.5, 0))
for k, x in enumerate(IN_X): P('SL-IN-%d' % (k + 1), 'Eingangskarte', 'SCHLITZ-EIN', ['IN%d.+' % (k + 1), 'IN%d.-' % (k + 1), '-12V', 'AGND', '+12V', None, 'AGND', None], '', at(x, 326.5, 0), nobom=True)
for k, x in enumerate((1787, 1453, 1118)): P('JP-IN-%d' % (k + 1), '2x03', 'WTL-2x03', ['AGND', 'AGND', 'IN%d.-' % (5 - 2 * k), 'IN%d.-' % (6 - 2 * k), 'JI%d.5' % (k + 1), 'JI%d.6' % (k + 1)], '', at(x, 216, 90))
P('SW-SP-1', 'TL2201', 'TL2201', ['SWS.1', 'X-IN-5/6.1', 'SWS.3', 'SWS.4', 'X-IN-5/6.2', 'SWS.6'], 'TL2201EEZA', at(1038.5, 299, 0))
def R4(ref, v, a, b, x=None, y=None, r=None, **k): P(ref, v, 'R1210', (a, b), '', at(x, y, r) if x else None, **k)
for j, n, i in (('X-IN-1/2', 0, 5), ('X-IN-3/4', 6, 3), ('X-IN-5/6', 12, 1)):
    q = lambda k: '%s.%d' % (j, k)
    if n < 12:
        for r, a, b in ((4, q(1), 'IN%d.-' % i), (5, q(2), 'IN%d.+' % i), (1, q(3), 'IN%d.-' % (i + 1))): R4('R-IN-%d' % (n + r), '4R7', a, b)
    else: R4('R-IN-16', '4R7', 'SWS.3', 'IN1.-'); R4('R-IN-17', '4R7', 'SWS.6', 'IN1.+', 1130, 331, 0); R4('R-IN-13', '4R7', q(3), 'IN2.-')
    R4('R-IN-%d' % (n + 2), '4R7', q(4), 'IN%d.+' % (i + 1), {5: 1888, 3: 1553, 1: 1219}[i], 259, 0)
for r, a, b, x, y, d in ((3, 'JI1.6', 'IN6.+', 1906, 255.5, 0), (6, 'JI1.5', 'IN5.+', 1687.5, 255.5, 180), (9, 'JI2.6', 'IN4.+', 1571.5, 255.5, 0), (12, 'JI2.5', 'IN3.+', 1352.5, 255.5, 180), (15, 'JI3.6', 'IN2.+', 1237.5, 255.5, 0), (18, 'JI3.5', 'IN1.+', 1138.5, 295.5, 270)): P('R-IN-%d' % r, '22R/2W', 'R2512', (a, b), '', at(x, y, d), side='B')
P('D102', 'BAS16VY', 'SOT-363', ['X-IN-1/2.3', 'X-IN-1/2.4', None, None, 'CINCH.IN.R.1', 'CINCH.IN.R.1'], 'BAS16VY,115', at(1948, 259))
Rs('R-SP-2', '75R', 'SWS.1', 'SWS.4', z='0603'); Cs('C-SP-10', '100nF', 'SWS.1', 'IN.SPDIF.4N', z='0603'); Cs('C-SP-11', '100nF', 'SWS.4', 'IN.SPDIF.4P', z='0603')
# == 5 Ausgänge ==
for k, x in enumerate((803, 1138, 1472, 1807)): P(('X-OU-1/2', 'X-OU-3/4', 'X-OU-5/6', 'X-OU-7/8')[k], 'Doppel-Cinch', 'CINCH-DUAL', ['OU%d.%d' % (k, i) for i in (1, 2, 3, 4)], '', at(x, 1451, 180))
for k, x in enumerate(OUT_X): P('SL-OU-%d' % (k + 1), 'Ausgangskarte', 'SCHLITZ-AUS', [None, 'AGND', None, *['OU%d.%d' % (k, i) for i in (3, 4, 1, 2)], '+12V', 'AGND', '-12V'], '', at(x, 1177.5, 0), nobom=True)
# == 6 Kommunikation ==
P('X-CM-1', '2x RJ45', 'RJ45-DUAL', {'1-8': 'GND', '1-7': 'PWR.ON', '1-6': 'C2.Z', '1-5': None, '1-4': None, '1-3': 'C2.Y', '1-2': 'C2.B', '1-1': 'C2.A', '2-8': 'GND', '2-7': None, '2-6': 'C1.B', '2-5': None, '2-4': None, '2-3': 'C1.A', '2-2': 'C1.Z', '2-1': 'C1.Y', '1-L1A': None, '1-L1K': 'RJ1.LED', '1-L2A': 'RJ1.LED', '1-L2K': 'GND', '2-L1A': None, '2-L1K': 'RJ2.LED', '2-L2A': 'RJ2.LED', '2-L2K': 'GND', 'SH': 'GND'}, '', at(359, 1440, 0))
P('IC-CM-2', 'RS-485', 'SOIC-8', ['3V3', 'RTX.2.RO', 'RTX.2.TX', 'GND', 'C2.Y', 'C2.Z', 'C2.B', 'C2.A'], '', at(486.5, 1021)); P('IC-CM-1', 'RS-485', 'SOIC-8', ['3V3', 'RTX.1.RX', 'RTX.1.TX', 'GND', 'C1.Y', 'C1.Z', 'C1.B', 'C1.A'], '', at(558.5, 1021))
P('SJ-CM', 'zu', 'SJ2-zu', ('RTX.2.RO', 'RTX.2.RX'), at=at(504.5, 962), side='B', nobom=True)
for i in '12': Rs('R-CM-' + i, '120R', 'C%s.A' % i, 'C%s.B' % i); Cs('C-CM-' + i, '100nF', '3V3', near='IC-CM-' + i)
P('X-CM-2', '1x04', 'STL-1x04', ['IR.V', 'RTX.2.RX', 'GND', 'RTX.1.TX'], '', at(520, 927, 90)); Rs('R107', '75R', '3V3', 'IR.V'); Cs('C-CM-3', '1uF', 'IR.V')
# == 7 Versorgung ==
P('X-NT-1', 'MC 1,5/4-G-3,81', 'KL-1x04-381', ['+14V', 'GND', 'PWR.OUT', 'PWR.IN'], '', at(252, 156.5, 0))
P('T-NT-4', 'IRF9530', 'TO-220-3', ['NT4.G', 'VSW', 'VIN4'], '', at(385.5, 339, 270))
P('T-NT-3', 'BSH202', 'SOT-23', ['NT3.G', 'VSW', 'NT3.D'], 'BSH202,215', at(274, 237, 90)); P('T-NT-2', 'BC847', 'SOT-23', ['NT2.B', 'GND', 'NT2.C'], 'BC847C', at(217, 288))
P('T-NT-1', 'BC847', 'SOT-23', ['NT1.B', 'GND', 'NT1.C'], 'BC847C', at(377, 267)); P('T-NT-5', 'BC847', 'SOT-23', ['NT5.B', 'GND', 'NT5.C'], 'BC847C', at(727, 417))
P('D-NT-3', 'BAS16VY', 'SOT-363', ['CINCH.IN.R.1', 'PWR.IN', 'CPU.PWR.CTRL.OFF', 'NT.EIN', 'NT.EIN', 'NT.EIN'], 'BAS16VY,115', at(326, 195)); P('D-NT-4', 'BAS16VY', 'SOT-363', ['CINCH.IN.R.1', 'PWR.IN', None, None, 'NT.EXT', 'NT.EXT'], 'BAS16VY,115', at(326, 261))
P('U$11', 'TPS54283', 'HTSSOP-14-EP', ['VSW', 'U11.B1', 'SW1', 'GND', 'GND', 'GND', 'U11.F1', 'U11.F2', 'U11.BP', None, 'U11.BP', 'SW2', 'U11.B2', 'VSW', 'GND'], 'TPS54283PWP', at(246, 596, 90))
P('IC-NT-2', 'LD1117V50', 'TO-220-3', ['GND', '5V0', '5VIN'], 'LD1117V50', at(385.5, 858, 270))
P('IC-SP-3', 'MCP1700-1202', 'SOT-89', ['GND', 'ICSP3.IN', '1V2'], 'MCP1700T-1202E/MB', at(1174, 445, 180))
P('DC-NT-1A', 'DC/DC DIL-24', 'DIL-24-DCDC', {'1': 'DC.CTRL', '2': 'GND', '3': 'GND', '22': 'DC.VIN', '23': 'DC.VIN', '9': 'NT.0V', '16': 'NT.0V', '14': 'NT.V+', '11': 'NT.V-'}, '', at(283.5, 1132))
P('DC-NT-1B', 'DC/DC SIP-8', 'SIP-8', {'1': 'GND', '2': 'DC.VIN', '3': 'DC.CTRL', '6': 'NT.V+', '7': 'NT.0V', '8': 'NT.V-'}, '', at(415.5, 1162)); P('DC-NT-2', 'DC/DC SIP-8', 'SIP-8', {'1': 'GND', '2': 'DC.VIN', '3': 'DC.CTRL', '6': 'NT.0V', '7': 'NT.V-'}, '', at(247.5, 1192))
P('IC-NT-3', 'LT1963A', 'TO-220-5', ['V+.IN', 'V+.IN', 'AGND', '+12V', 'V+.ADJ'], 'LT1963AET', at(928.5, 1157, 180), side='B'); P('IC-NT-4', 'LT3015', 'TO-220-5', ['V-.IN', 'AGND', 'V-.IN', 'V-.ADJ', '-12V'], 'LT3015ET', at(1159.5, 1157, 180), side='B')
P('R2', '10K', 'TRIM-SMD', ['+12V', 'V+.ADJ', 'AGND'], '', at(929, 1273, 0)); P('R1', '10K', 'TRIM-SMD', ['-12V', 'V-.ADJ', 'AGND'], '', at(1160, 1273, 0))
P('SW102', 'TL2201', 'TL2201', ['AGND', 'GND', None, 'AGND', 'GND', None], 'TL2201EEZA', at(1038.5, 1311.5, 0))
P('F-NT-1', '3A', 'R1206', ('+14V', 'VIN2'), ''); P('D-NT-1', 'RS1A', 'D-SMA', ('VIN2', 'GND'), 'RS1A'); R4('P-NT-6', '0R0', 'VIN2', 'VIN3', 172, 300, 270)
P('L-NT-1', '68uH', 'L-SRR1260', ('VIN3', 'VIN4'), 'SRR1260-680M', at(277, 277, 0), side='B'); P('C-NT-1', '1500uF/25V', 'ELKO-14', ('VSW', 'GND'), '', at(285.5, 379))
Rs('R-NT-1', '4K7', 'NT4.G', 'VIN4', at=at(425, 365, 270)); Rs('R-NT-2', '220R', 'NT4.G', 'NT1.C')
Rs('R-NT-3', '10K', 'NT.EIN', 'NT1.B'); Cs('C-NT-2', '1uF', 'NT1.B', near='D-NT-3'); Rs('R-NT-23', '4K7', 'NT1.B', 'GND', near='T-NT-1'); Rs('R-NT-13', '10K', 'CPU.PWR.CTRL.OFF', 'GND', at=at(326, 228))
Rs('R-NT-24', '10K', 'NT.EXT', 'NT5.B'); Rs('R-NT-25', '4K7', 'NT5.B', 'GND'); Rs('R-NT-26', '560R', 'NT5.C', 'NT.PWR.CTRL.K')
Rs('R-NT-7', '4K7', 'NT3.G', 'VSW', at=at(274, 276.5)); Rs('R-NT-8', '220R', 'NT3.G', 'NT2.C'); P('F-NT-2', '100mA', 'R1206', ('NT3.D', 'PWR.OUT'), ''); Rs('R-NT-9', '4K7', 'CPU.PWR.CTRL.OUT', 'NT2.B', at=at(569, 624)); Rs('R-NT-10', '100K', 'NT2.B', 'GND')
P('L-NT-2', '330uH', 'L-SRR1260', ('VSW', 'NT.VF'), 'SRR1260-331M', at(283, 990), side='B'); R4('P-NT-5A', '0R0', 'NT.VF', 'DC.VIN')
for r, a, b, y in (('P-NT-1', 'NT.V+', 'V+.RAW', 1177), ('P-NT-2', 'NT.0V', 'AGND', 1235), ('P-NT-3', 'NT.V-', 'V-.RAW', 1294)): R4(r, '0R0', a, b, 569, y)
P('C-NT-13', '330uF/25V', 'ELKO-10', ('V+.RAW', 'AGND'), '', at(671, 1179, 270)); P('C-NT-15', '330uF/25V', 'ELKO-10', ('AGND', 'V-.RAW'), '', at(671, 1311, 270))
Cs('C-NT-12', '100nF', 'V+.RAW', 'AGND', at=at(761, 1190)); Cs('C-NT-14', '100nF', 'AGND', 'V-.RAW', at=at(761, 1286)); R4('R-NT-11', '4R7', 'V+.RAW', 'V+.IN'); R4('R-NT-12', '4R7', 'V-.RAW', 'V-.IN', 767, 1322); R4('P-NT-4', '0R0', 'AGND', 'AGND', 767, 1237, 0)
P('C-NT-17', '10uF/25V', 'ELKO-6.3', ('V+.IN', 'AGND'), '', at(838, 1195)); P('C-NT-19', '10uF/25V', 'ELKO-6.3', ('AGND', 'V-.IN'), '', at(838, 1279)); Cs('C-NT-16', '100nF', 'V+.IN', 'AGND'); Cs('C-NT-18', '100nF', 'V-.IN', 'AGND')
Rs('R-NT-19', '2K0', '+12V', 'V+.ADJ'); Rs('R-NT-20', '2K0', 'V+.ADJ', 'AGND'); Rs('R-NT-21', '2K0', '-12V', 'V-.ADJ'); Rs('R-NT-22', '2K0', 'V-.ADJ', 'AGND')
Cs('C-NT-20', '100nF', '+12V', 'AGND', near='IC-NT-3'); Cs('C-NT-22', '100nF', '-12V', 'AGND', near='IC-NT-4'); P('C-NT-21', '560uF/35V', 'ELKO-10', ('+12V', 'AGND'), '', at(1045, 1179)); P('C-NT-23', '560uF/35V', 'ELKO-10', ('AGND', '-12V'), '', at(1276, 1215))
P('LED-NT-4', 'grün', 'LED0805', ('LNT4.K', '+12V'), ''); Rs('R-NT-15', '2K0', 'LNT4.K', 'AGND'); P('LED-NT-5', 'grün', 'LED0805', ('LNT5.K', 'AGND'), ''); Rs('R-NT-16', '2K0', 'LNT5.K', '-12V')
P('C-NT-24', '10uF', 'R1210', ('AGND', 'GND'), '', at(1247.5, 1107.5))
Rs('R5', '10R', 'U11.B1', 'U11.BC1'); Cs('C3', '82nF', 'U11.BC1', 'SW1'); Rs('R3', '10R', 'U11.B2', 'U11.BC2'); Cs('C1', '82nF', 'U11.BC2', 'SW2'); Cs('C5', '4,7uF', 'U11.BP', at=at(292, 573))
for r in ('C12', 'C13'): P(r, '10uF/50V', 'R1206', ('VSW', 'GND'), '')
P('D2', 'MBRA340', 'D-SMC', ('SW1', 'GND'), 'MBRA340T3G', at(265, 690, 0)); P('D1', 'MBRA340', 'D-SMC', ('SW2', 'GND'), 'MBRA340T3G', at(265, 504, 0))
Cs('C4', '1nF', 'SW1', 'U11.S1'); Rs('R6', '3R3', 'U11.S1', 'GND'); Cs('C2', '1nF', 'SW2', 'U11.S2'); Rs('R4', '3R3', 'U11.S2', 'GND')
P('L-NT-5', '33uH', 'L-SRR1260', ('SW1', '7V5'), 'SRR1260-330M', at(277, 680, 0), side='B'); P('L-NT-4', '22uH', 'L-SRR1260', ('SW2', '3V3.RAW'), 'SRR1260-220M', at(277, 510, 0), side='B')
Rs('R12', '20K', '7V5', 'U11.F1', at=at(482, 697)); Rs('R11', '2K37', 'U11.F1', 'GND'); Cs('C7', 'frei', 'U11.F1', 'U11.K1', dnp=True); Rs('R7', 'frei', 'U11.K1', 'GND', dnp=True)
Rs('R10', '20K', '3V3', 'U11.F2'); Rs('R9', '6K34', 'U11.F2', 'GND'); Cs('C6', 'frei', 'U11.F2', 'U11.K2', dnp=True); Rs('R8', 'frei', 'U11.K2', 'GND', dnp=True)
P('LED-NT-1', 'grün', 'LED0805', ('LNT1.K', '7V5'), ''); Rs('R-NT-28', '1K0', 'LNT1.K', 'GND'); P('LED-NT-3', 'grün', 'LED0805', ('LNT3.K', '3V3'), ''); Rs('R-NT-17', '270R', 'LNT3.K', 'GND')
P('D-NT-5', 'RS1A', 'D-SMB', ('NT.PO', '7V5'), '', at(173, 831)); P('F-CM-1', '500mA', 'R1206', ('NT.PO', 'PWR.ON'), ''); R4('P-NT-5', '0R0', '3V3.RAW', '3V3', 400, 430); R4('P-NT-7', '0R0', '7V5', '5VIN')
P('C8', 'frei', 'R1206', ('3V3', 'GND'), '', dnp=True); P('C9', 'frei', 'R1206', ('3V3', 'GND'), '', dnp=True); R4('R-NT-5', '100R', '3V3', 'GND', 551, 519); P('C10', '100uF', 'R1206', ('7V5', 'GND'), ''); P('C11', 'frei', 'R1206', ('7V5', 'GND'), '', dnp=True)
P('C-NT-10', '330uF/16V', 'ELKO-10', ('7V5', 'GND'), '', at(391.5, 655)); P('C-NT-26', '330uF/16V', 'ELKO-10', ('3V3.RAW', 'GND'), '', at(391.5, 520)); P('C-NT-11', '100uF/50V', 'ELKO-8', ('NT.VF', 'GND'), '', at(244, 843)); P('C-NT-4', '150uF/25V', 'ELKO-10', ('5V0', 'GND'), '', at(499, 778))
P('C-NT-27', '10uF/50V', 'R1206', ('5VIN', 'GND'), ''); P('C-NT-6', '10uF/50V', 'R1206', ('5VIN', 'GND'), ''); Cs('C-NT-7', '100nF', '5VIN'); Cs('C-NT-9', '100nF', '5V0'); P('LED-NT-2', 'grün', 'LED0805', ('LNT2.K', '5V0'), ''); Rs('R-NT-18', '560R', 'LNT2.K', 'GND')
Rs('P-NT-8', '0R0', '3V3', 'ICSP3.IN'); Cs('C-NT-5', '100nF', 'ICSP3.IN'); Cs('C-NT-25', '10uF', 'ICSP3.IN'); Cs('C-NT-3', '10uF', '1V2', near='IC-SP-3'); Cs('C-NT-8', '10uF', '1V2', near='IC-SP-3')
Rs('R13', '0R0', 'DC.CTRL', 'GND', at=at(455.5, 1160.5, 270), side='B'); Rs('R14', 'frei', '7V5', 'DC.CTRL', at=at(455.5, 1109.5, 270), side='B', dnp=True)
NEAR.update({'C105': 'IC-DS-3', 'C115': 'IC102', 'C116': 'IC102', 'C121': 'IC102', 'C122': 'IC102', 'C123': 'IC102'})
# == Mechanik ==
for i, y in enumerate((150, 255)): P('H%d' % (i + 1), 'M3', 'M3-GND', ['GND'], '', at(479, y, 0), nobom=True)
P('H3', 'M3', 'LOCH-3.2', {}, '', at(857.5, 312, 0), nobom=True)
for i, (x, y, n) in enumerate(((1300, 466, 'GND'), (1925, 466, 'AGND'), (1300, 1129, 'AGND'), (1925, 1129, 'AGND'))): P('AL%d' % (i + 1), 'Eckpad', 'AUFLAGE', [n], '', at(x, y, 0), nobom=True)
P('W1', '7V5 MCLK', 'LOETPUNKT', ['7V5.MCLK'], '', at(941, 1042, 0), nobom=True); P('W2', '7V5', 'LOETPUNKT', ['7V5'], '', at(283, 774, 0), nobom=True)
# ---- Abgleich mit dem Original
EXTRA = [((883, 466.5), (883, 490), 'F'), ((980, 828), (1002.5, 828), 'F')]      # Padpaare, deren Kreuz unter anderem Druck liegt
for d in (0, 193.3): EXTRA += [((880 + d, y - 10), (880 + d, y + 10), 'F') for y in (541, 580, 619, 658)] + [((x - 10 + d, 514), (x + 10 + d, 514), 'F') for x in (977, 1016)] + [((1026.5 + d, 582), (1046 + d, 582), 'F')]
EXTRA += [((1049, 601.5), (1049, 622.5), 'F')]
SOLVE = dict(near=NEAR, extra=EXTRA)
REK = dict(arm=3, heal={'In1.Cu': 6, 'In2.Cu': 6}, cut=[('F.Cu', (1235, y - 8), (1235, y + 8)) for y in (720, 738, 756)] + [('B.Cu', (497, 962), (512, 962)), ('B.Cu', (1145, 904), (1145, 919))]  # Stege der Lötbrücken
           + [('In1.Cu', (844, 542), (844, 591)), ('In1.Cu', (844, 591), (846, 592)), ('In2.Cu', (760, 825), (760, 829)), ('In2.Cu', (1002, 952), (1002, 971)), ('B.Cu', (1038, 577), (1043, 576)), ('B.Cu', (1038, 576), (1042, 576)), ('B.Cu', (1113, 581), (1116, 587)), ('B.Cu', (1116, 587), (1118, 592))])  # im Bild abgerissene Trennlinien
PLANES = ('GND', 'AGND', '3V3')
