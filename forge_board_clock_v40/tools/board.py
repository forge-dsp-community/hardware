"""Taktplatine V4.0 (BOARD_CLOCK): Bauteile und Netze nach dem Original-Schaltplan (einzige Quelle für Schaltplan und Platine).
   Der Original-Schaltplan nennt für R und C keine Werte, sie sind hier passend zu den Datenblättern gewählt."""
from fp import F, FPS, two, pad, quad, circ
NAME, LIB = 'forge_board_clock_v40', 'forge_clock'
TITLE, REV, PAPER = 'Forge Taktplatine V4.0 - Nachbau', '4.0', 'A3'
SRC, PREFIX = 'm_clock/V40', 'BOARD_CLOCK'
LAYERS = {'F.Cu': 'TOP', 'In1.Cu': 'ROUTE2', 'In2.Cu': 'ROUTE3', 'B.Cu': 'BOTTOM'}
ORG = (2.3, 4.6); PX = 11.811
SIZE = (34.8, 24.8)
OUTLINE = [[(0, 0), (5.0, 0), (5.0, 3.05), (8.06, 3.05), (8.06, 0), (34.72, 0), (34.72, 21.5), (20.6, 21.5), (20.6, 24.63), (6.36, 24.63), (6.36, 21.5), (0, 21.5)]]
NOREF = ('ZUNGE',); SOLIDFP = ('ZUNGE',); SOLID = ('IC101.2', 'C106.2'); PLANES = ('GND',)
at = lambda x, y, r=None: ((x - ORG[0]) / PX, (y - ORG[1]) / PX, r)
F('QFN-24', quad(24, .5, 2.0, .9, .27) + [pad(25, 0, 0, 2.6, 2.6, shape='rect')], (4, 4), 'Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step', 'QFN-24 4x4 mm, Raster 0,5 mm', 'dot', silk='corners')
F('OSC-DIP14', [pad(n, x, y, 1.3, 1.3, 'tht', .8, 'rect' if n == 1 else 'circle') for n, x, y in ((1, -3.81, -7.62), (7, -3.81, 7.62), (8, 3.81, 7.62), (14, 3.81, -7.62))], (12.9, 20.4),
  'Oscillator.3dshapes/Oscillator_DIP-14.step', 'Quarzoszillator im DIP-14-Gehäuse (4 Pins), steht wie im Original über den Bauteilen des Reglers', 'dot', attr='tht', crtyd=(), off=(-3.81, 7.62, 0), rot=(0, 0, 90))
q = []
for n, x in ((1, 89.3), (3, 134.3), (4, 148), (5, 161), (6, 175.5), (7, 188.6), (9, 233)):
    b = n in (1, 9); X, Y, _ = at(x, 275.4 if b else 282.3); q.append(pad(n, X, Y, 1.35 if b else .65, 2.75 if b else 1.6, 'smdF', shape='rect'))
for n, x in ((2, 116), (8, 206)):
    X, Y, _ = at(x, 275.4)
    for s in 'FB': q.append(pad(n, X, Y, 1.35, 2.75, 'smd' + s, shape='rect'))
    for y in (267.5, 282.5): q.append(pad(n, X, at(0, y)[1], .95, .95, 'tht', .4, 'circle'))
F('ZUNGE', q, None, desc='Steckzunge zum Schlitz MCLK des Mainboards', attr='jp')
PARTS = []
C100, C10U, C10N, FB = 'GRM188R71C104KA01D', 'GRM21BR61E106KA73L', 'GRM188R71H103KA01D', 'BLM21AG601SN1D'
def P(ref, value, fp, nets, mpn='', at=None, side='B', **k):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, nets={str(i + 1): n for i, n in enumerate(nets)} if not isinstance(nets, dict) else nets, mpn=mpn, at=at, **k))
P('IC103', 'Si5338A', 'QFN-24', [None, 'GND', 'XO.IN', 'GND', None, 'GND', 'VDD', None, None, 'CLK3A', 'VDD', 'SCL', None, 'CLK2A', 'VDD', 'VDD', None, 'CLK1A', 'SDA', 'VDD', 'CLK0B', 'CLK0A', 'GND', 'VDD', 'GND'], 'SI5338A-B-GM', at(254.2, 143.2))
P('IC101', 'LT1761-3.3', 'SOT-23-5', ['5V0_F', 'GND', '5V0_F', 'BYP', 'VCC_XO'], 'LT1761ES5-3.3#TRMPBF', at(78.9, 109.8))
P('IC102', 'TCXO 24,576 MHz 3,3 V', 'OSC-DIP14', {'1': None, '7': 'GND', '8': 'XO.CLK', '14': 'VCC_XO'}, '', at(79.2, 123.3))
for r, v, n, m in (('C1', '100nF', ('VDD', 'GND'), C100), ('C2', '100nF', ('VDD', 'GND'), C100), ('C3', '100nF', ('VDD', 'GND'), C100), ('C4', '100nF', ('VDD', 'GND'), C100), ('C5', '100nF', ('VDD', 'GND'), C100), ('C6', '100nF', ('VDD', 'GND'), C100),
                   ('C106', '100nF', ('5V0_F', 'GND'), C100), ('C107', '10nF', ('VCC_XO', 'BYP'), C10N)): P(r, v, 'C0603', n, m)
for r, n in (('C7', ('VDD', 'GND')), ('C102', ('5V0_F', 'GND')), ('C108', ('VCC_XO', 'GND'))): P(r, '10uF', 'C0805', n, C10U)
P('P1', '600R@100MHz', 'L0805', ('3V3', 'VDD'), FB); P('P101', '600R@100MHz', 'L0805', ('5V0', '5V0_F'), FB)
for r, n in (('R1', ('CLK3A', 'DA.CLK')), ('R2', ('CLK2A', 'SPDIF.CLK')), ('R3', ('CLK1A', 'USB.CLK.2')), ('R4', ('CLK0A', 'DSP.CLK')), ('R6', ('CLK0B', 'USB.CLK.1'))): P(r, '0R', 'R0603', n, 'RC0603JR-070RL')
P('R101', '33R', 'R0603', ('XO.CLK', 'XO.IN'), 'RC0603FR-0733RL'); P('R5', 'n.b.', 'R0603', ('XO.IN', 'GND'), dnp=True)
for r, n, x, y, w in (('X-CLK-4', 'DA.CLK', 207.9, 39, None), ('X-CLK-3', 'SPDIF.CLK', 304, 39, None), ('X-CLK-2', 'USB.CLK.2', 376.6, 115.2, None), ('X-CLK-1', 'USB.CLK.1', 376.6, 211, None)): P(r, n, 'U.FL', [n, 'GND'], 'U.FL-R-SMT-1(10)', at(x, y))
P('X1', 'Steckzunge', 'ZUNGE', ['5V0', 'GND', 'SCL', 'SDA', 'GND', 'DSP.CLK', None, 'GND', '3V3'], at=(0, 0, 0), side='F', nobom=True)
NCNAME = {('IC103', str(n)): t for n, t in ((1, 'IN1'), (5, 'IN5'), (8, '~{INTR}'), (9, 'CLK3B'), (13, 'CLK2B'), (17, 'CLK1B'))}
NCNAME.update({('IC102', '1'): 'NC', ('X1', '7'): 'CLK.1'})
H = [((68.5, 69.3), (89.5, 69.3)), ((67.5, 150.3), (89.5, 150.3)), ((67.5, 177.4), (90.5, 177.4)), ((172.4, 135.3), (172.4, 158.5)), ((172.4, 186.3), (172.4, 209.4)), ((304.4, 208.3), (327.5, 208.3)), ((304.4, 237.4), (327.5, 237.4))]
H += [((x, 78.4), (x, 98.4)) for x in (232.4, 254.4, 277.5)] + [((300.5, y), (320.4, y)) for y in (109.4, 132.4, 154.4, 177.4)] + [((x, 189.5), (x, 209.4)) for x in (209.4, 232.4, 254.4, 277.5)] + [((x, 81.3), (x, 101.3)) for x in (172.4, 194.4)]
SOLVE = dict(crosses=(), extra=[(a, b, 'B') for a, b in H])
# Massegeführte Taktleitungen: der Spalt zur Fläche ist im 300-dpi-Bild stellenweise zugelaufen
REK = dict(seeds={'B.Cu': [[(124, 33), (140, 33), (152, 39), (163, 49), (169, 60), (172, 72), (172, 81)], [(172, 101), (194, 101), (203, 110), (207, 130), (213, 142), (230, 147)], [(225, 38), (242, 38), (249, 41), (254, 49), (254, 78)],
    [(318, 38), (327, 40), (328, 60), (327, 95), (320, 109)], [(358, 115), (352, 117), (352, 150), (350, 165), (340, 175), (320, 177)], [(232, 209), (231, 225), (222, 235), (190, 237), (178, 243), (175, 255), (175, 283)], [(393, 211), (395, 211)],
    [(112, 21), (112, 45), (137, 22), (137, 44), (152, 25), (152, 49), (163, 30), (172, 39), (179, 51), (161, 63), (182, 66), (154, 75), (154, 88), (154, 115), (194, 129), (197, 142), (205, 153), (217, 157), (167, 115), (181, 115), (194, 115), (215, 107), (215, 121), (217, 135),
     (244, 51), (244, 64), (230, 54), (265, 64), (265, 51), (259, 37), (246, 30), (230, 24), (317, 72), (317, 91), (295, 88), (337, 68), (338, 55), (338, 42), (338, 82), (337, 96), (338, 28), (334, 109), (343, 117), (343, 130), (343, 143), (343, 157), (334, 166), (364, 165), (358, 178), (364, 150), (334, 187),
     (221, 223), (196, 228), (209, 228), (179, 229), (169, 237), (238, 235), (230, 246), (217, 249), (203, 249), (190, 249), (164, 250), (150, 275), (190, 275), (242, 223), (376, 230), (376, 190), (365, 211), (365, 100), (208, 58), (208, 20), (200, 38), (304, 20), (304, 58), (296, 38), (380, 115)]]})
TEXTS = [('F', 'V4.0 MAIN CLOCK', 3.2, 11, 1.2), ('F', 'MARK DUPRAU\nCC BY-NC-SA 4.0\nKiCad-Nachbau', 12, 11, 1.0), ('B', 'DA', 14.4, 6.6, .7), ('B', 'SPDIF', 29, 5, .7), ('B', 'USB 2', 31.7, 13.3, .7), ('B', 'USB 1', 28.7, 17.5, .7)]
def schematic(d):
    d.supply('GND', 'gnd'); d.supply('3V3'); d.supply('5V0'); w, end, I, O, PW, BI, NC = d.wire, d.end, d.I, d.O, d.PW, d.BI, d.NC
    d.ic('Si5338', [('3', 'IN3', I), ('1', 'IN1', NC), ('2', 'IN2', I), ('5', 'IN5', NC), ('6', 'IN6', I), None, ('12', 'SCL', I), ('19', 'SDA', BI), ('4', 'I2C_LSB', I), ('8', '~{INTR}', NC), None, ('23', 'VSS', PW), ('25', 'EP', PW)],
         [('22', 'CLK0A', O), ('21', 'CLK0B', O), ('18', 'CLK1A', O), ('17', 'CLK1B', NC), ('14', 'CLK2A', O), ('13', 'CLK2B', NC), ('10', 'CLK3A', O), ('9', 'CLK3B', NC), None, ('7', 'VDD', PW), ('24', 'VDD', PW), ('20', 'VDDO0', PW), ('16', 'VDDO1', PW), ('15', 'VDDO2', PW), ('11', 'VDDO3', PW)], 25.4, 'IC')
    d.ic('LT1761', [('1', 'IN', PW), ('3', '~{SHDN}', I), ('2', 'GND', PW)], [('5', 'OUT', d.PO), ('4', 'BYP', 'passive')], 12.7, 'IC')
    d.ic('OSC', [('14', 'VCC', PW), ('7', 'GND', PW)], [('8', 'OUT', O), ('1', 'NC', NC)], 12.7, 'IC')
    d.con('ZUNGE', ['5V0', 'GND', 'SCL', 'SDA', 'GND', 'CLK.2', 'CLK.1', 'GND', '3V3']); d.con('U.FL', ['Mitte', 'Schirm'], 10.16)
    d.text('Taktplatine V4.0: ein Si5338 erzeugt aus einem Quarzoszillator alle Takte (24,576 MHz beim 96ELN und CORE D8, 49,152 MHz beim 96ELN-3).', 16, 14, 2, True)
    d.frame('Steckzunge', 14, 24, 74, 84); d.box('X1', 34, 50, 'ZUNGE')
    for i, n in enumerate(('3V3', '5V0', 'GND')): x = 26 + 12.7 * i; w((x, 73), (x + 3, 73)) if n != 'GND' else 0; d.flag(x + (3 if n != 'GND' else 0), 73); end(n, x, 73, 'd' if n == 'GND' else 'u')
    d.frame('Quarzoszillator mit eigenem Regler', 78, 24, 402, 84)
    q = d.part('P101', 92, 48); end('5V0', *q['1'], 'u'); d.lab('5V0_F', *q['2'], 'd'); d.bank(['C102', 'C106'], 122, 50, flagit=True); d.box('IC101', 172, 50, 'LT1761'); d.bank(['C108'], 214, 50)
    q = d.part('C107', 236, 50); d.lab('VCC_XO', *q['1'], 'u'); d.lab('BYP', *q['2'], 'd'); d.box('IC102', 278, 50, 'OSC')
    q = d.hpart('R101', 320, 50); d.lab('XO.CLK', *q['1'], 'l'); x, y = q['2']; r = d.part('R5', 342.9, 58); w(q['2'], (342.9, y), r['1']); w((342.9, y), (353, y)); d.dot(342.9, y); d.lab('XO.IN', 353, y, 'r'); end('GND', *r['2'], 'd')
    d.text('IN3 verträgt höchstens 3,73 V.\nBestückt ist ein 3,3-V-Oszillator.', 356, 58, 1.2)
    d.frame('Taktgenerator', 14, 88, 402, 230)
    q = d.part('P1', 34, 112); end('3V3', *q['1'], 'u'); d.lab('VDD', *q['2'], 'd'); d.bank(['C7'], 64, 114, flagit=True); d.bank(['C%d' % i for i in range(1, 7)], 94, 114)
    d.box('IC103', 150, 170, 'Si5338')
    for i, (r, a, b, c) in enumerate((('R4', 'CLK0A', 'DSP.CLK', None), ('R6', 'CLK0B', 'USB.CLK.1', 'X-CLK-1'), ('R3', 'CLK1A', 'USB.CLK.2', 'X-CLK-2'), ('R2', 'CLK2A', 'SPDIF.CLK', 'X-CLK-3'), ('R1', 'CLK3A', 'DA.CLK', 'X-CLK-4'))):
        y = 112 + 22.86 * i; q = d.hpart(r, 250, y); d.lab(a, *q['1'], 'l'); d.lab(b, *q['2'], 'r')
        if c: d.box(c, 310, y, 'U.FL')
    d.text('zum Mainboard (Steckzunge)', 278, 111, 1.3); d.text('I2C-Adresse 0x70 (I2C_LSB = GND)', 118, 208, 1.3)
    for i, t in enumerate(('USB-Audio-Platine', 'zweiter USB-Takt', 'S/PDIF-Empfänger CT7302', 'DAC ES9018 (Koaxkabel zu X103)')): d.text(t, 345, 134 + 22.86 * i, 1.3)
