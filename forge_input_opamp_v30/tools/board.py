"""Eingangskarte V3.0: Bauteile und Netze nach dem Original-Schaltplan (einzige Quelle für Schaltplan und Platine)."""
from fp import F, FPS, two, pad, line
NAME, LIB = 'forge_input_opamp_v30', 'forge_input'
SRC, PREFIX = 'input/V30', 'INPUT_OPAMP'
LAYERS = {'F.Cu': 'TOP', 'B.Cu': 'BOTTOM'}
ORG = (19.5, 135.5)
TITLE, REV, PAPER = 'Forge Eingangskarte V3.0 - Nachbau', '3.0', 'A3'
SIZE = (25.0, 24.8)
OUTLINE = [[(0, 0), (24.98, 0), (24.98, 21.5), (19.05, 21.5), (19.05, 24.7), (3.05, 24.7), (3.05, 21.5), (0, 21.5)]]
SOLID = ('C106.2',); PLANES = ('AGND',)
NOREF = ('ZUNGE',); SOLIDFP = ('ZUNGE',)
F('C0603', two(1.7, 1.0, 1.1), (1.6, .8), 'Capacitor_SMD.3dshapes/C_0603_1608Metric.step', 'Kondensator 0603, Raster wie Original')
F('R0603', two(1.7, 1.0, 1.1), (1.6, .8), 'Resistor_SMD.3dshapes/R_0603_1608Metric.step', 'Widerstand 0603, Raster wie Original')
F('ELKO', two(2.55, 2.1, 1.6), (3.3, 3.3), 'Capacitor_SMD.3dshapes/CP_Elec_3x5.3.step', 'SMD-Elko 3 mm (Sockel 3,3 x 3,3 mm), Pad 1 = Plus', 'plus', cy=0)
F('TRIM', [pad(1, 2.54, 0, 1.3, 1.3, 'tht', .8, 'circle'), pad(2, 0, -2.54, 1.3, 1.3, 'tht', .8, 'circle'), pad(3, -2.54, 0, 1.3, 1.3, 'tht', .8, 'circle')], (9.53, 10.03), 'Potentiometer_THT.3dshapes/Potentiometer_Bourns_3296P_Horizontal.step', 'Trimmer Bourns 3296P, Schraube zur Platinenkante', attr='tht', center=(0, -.15), off=(2.54, 0, 0), rot=(0, 0, 90), extra=line('F.SilkS', (-4.77, 4.95), (4.6, 4.95)) + line('F.SilkS', (-4.77, 4.95), (-4.77, -4.2)))
q = []
for n, x in ((1, 47.7), (2, 71.6)): q.append(pad(n, x / 11.811, 278 / 11.811, 1.1, 1.65, 'smdF', shape='rect'))
for n, x in ((3, 101.5), (4, 131.5), (5, 161.5)):
    for s in 'FB': q.append(pad(n, x / 11.811, 272.3 / 11.811, 1.45, 2.8, 'smd' + s, shape='rect'))
    for y in (265.5, 280.5): q.append(pad(n, x / 11.811, y / 11.811, 1.1, 1.1, 'tht', .5, 'circle'))
for n, x in ((6, 191.5), (7, 215.5)): q.append(pad(n, x / 11.811, 278 / 11.811, 1.1, 1.65, 'smdB', shape='rect')); q.append(pad(n, x / 11.811, 274.5 / 11.811, .7, .7, 'tht', .3, 'circle'))
F('ZUNGE', q, None, desc='Steckzunge: I+, I- oben, Versorgung beidseitig, O-, O+ unten', attr='jp')
PARTS = []
MPN = {('R', v): 'RT0603FRE07%sL' % v.upper() for v in ('20k', '10k', '1k2', '1k5', '47R')}      # Dünnschicht 1 %
MPN.update({('C', '100pF'): 'GRM1885C1H101JA01D', ('C', '22pF'): 'GRM1885C1H220JA01D', ('C', '1.2nF'): 'GRM1885C1H122JA01D', ('C', '10nF'): 'GRM1885C1H103JA01D',
            ('C', '4.7uF'): 'GRM21BR61C475KA88L', ('C', '100nF'): 'GRM21BR71H104KA01L', ('S', 'OPA4132U'): 'OPA4132UA', ('T', '10k'): '3296P-1-103LF'})
def P(ref, value, fp, nets, mpn=None, at=None, side='F', **k):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, nets={str(i + 1): n for i, n in enumerate(nets)} if not isinstance(nets, dict) else nets, mpn=MPN.get((fp[:1], value), '') if mpn is None else mpn, at=at, **k))
P('IC101', 'OPA4132U', 'SOIC-14', ['A.O', 'A.-', 'AGND', '+15V', 'AGND', 'B.-', 'B.O', 'C.O', 'C.-', 'C.+', '-15V', 'AGND', 'D.O', 'D.O'], at=(11.1, 9.3, 180))
for r, v, n in (('R101', '20k', ('I+', 'AGND')), ('R102', '20k', ('AGND', 'I-')), ('R114', '10k', ('IN+.C', 'F+')), ('R115', '10k', ('IN-.C', 'F-')), ('R112', '10k', ('F+', 'C.+')), ('R113', '10k', ('F-', 'C.-')),
                ('R108', '20k', ('AGND', 'C.+')), ('R105', '20k', ('C.-', 'C.O')), ('R110', '1k2', ('T.1', 'AGND')), ('R109', '1k5', ('T.W', 'B.-')), ('R107', '1k5', ('B.-', 'OUT+')), ('R106', '1k5', ('OUT+', 'A.-')),
                ('R104', '1k5', ('A.-', 'OUT-')), ('R121', '47R', ('B.O', 'OUT+')), ('R120', '47R', ('A.O', 'OUT-'))): P(r, v, 'R0603', n)
for r, v, n in (('C110', '100pF', ('F+', 'F-')), ('C105', '22pF', ('AGND', 'C.+')), ('C109', '22pF', ('C.-', 'C.O')), ('C108', '1.2nF', ('B.-', 'B.O')), ('C104', '22pF', ('A.-', 'A.O')), ('C103', '10nF', ('OUT+', 'OUT-'))): P(r, v, 'C0603', n)
for r, v, n in (('C106', '4.7uF', ('+15V', 'AGND')), ('C101', '100nF', ('+15V', 'AGND')), ('C107', '4.7uF', ('AGND', '-15V')), ('C102', '100nF', ('AGND', '-15V'))): P(r, v, 'C0805', n)
for r, n in (('C111', ('I+', 'IN+.C')), ('C112', ('I-', 'IN-.C')), ('C113', ('OUT+', 'O+')), ('C114', ('OUT-', 'O-'))): P(r, '10uF', 'ELKO', n, '', pol=True)
P('T101', '10k', 'TRIM', ['T.1', 'T.W', 'C.O'], at=(20.32, 4.75, 0), sym='POT')
P('X1', 'Steckzunge', 'ZUNGE', ['I+', 'I-', '-15V', 'AGND', '+15V', 'O-', 'O+'], at=(0, 0, 0), nobom=True)
TEXTS = [('B', 'V3.0 INPUT\nMARK DUPRAU\nCC BY-NC-SA 4.0', 12.5, 10, 1.0), ('B', '-15V', 8.5, 20.6, .7, 3), ('B', '+15V', 13.7, 20.6, .7, 3), ('B', 'O+ O-', 17.2, 20.6, .7, 3), ('F', 'I+ I-', 5, 20.6, .6, 3)]
def schematic(d):
    d.supply('AGND', 'gnd'); d.supply('+15V'); d.supply('-15V', 'neg')
    d.opamp('OPA4132', [(1, 2, 3), (7, 6, 5), (8, 9, 10), (14, 13, 12)], 4, 11)
    d.con('ZUNGE', ['I+', 'I-', 'P-', 'GND', 'P+', 'O-', 'O+'])
    d.S('POT', d.rc(-.9, -2.1, .9, 2.1) + d.ln((3.0, 0), (.9, 0), w=.2) + d.ln((1.6, -.5), (.9, 0), (1.6, .5), w=.2), {'3': ('3', 0, -3.81, 'd', 'passive', 1.7), '1': ('1', 0, 3.81, 'u', 'passive', 1.7), '2': ('2', 5.08, 0, 'l', 'passive', 2.1)}, 'RV', True)
    w, dot, end, U = d.wire, d.dot, d.end, 'OPA4132'
    d.text('Eingangskarte V3.0: symmetrischer Empfänger, Pegelsteller, Ausgangstreiber für den ADC. Sechs Stück je Gerät.', 20, 14, 2, True)
    d.frame('Steckzunge', 14, 24, 76, 72); d.box('X1', 32, 46, 'ZUNGE')
    d.frame('Versorgung', 14, 76, 146, 126)
    q = d.unit('IC101', U, 5, 34, 100); end('+15V', *q['4'], 'u'); end('-15V', *q['11'], 'd')
    for i, (a, b) in enumerate((('C106', 'C107'), ('C101', 'C102'))):
        x = 58 + 15.24 * i; p, r = d.part(a, x, 96.4), d.part(b, x, 104.02); X = d.R2(x); end('+15V', *p['1'], 'u'); end('-15V', *r['2'], 'd'); w(r['1'], (X + 8.89, r['1'][1])); dot(*r['1']); end('AGND', X + 8.89, r['1'][1], 'd')
    for i, n in enumerate(('+15V', 'AGND', '-15V')):
        x = 96 + 10.16 * i; y = 96
        if n == '+15V': w((x, y), (x + 3.81, y)); d.flag(x + 3.81, y); end(n, x, y, 'u')
        else: d.flag(x, y); end(n, x, y, 'd')
    q = d.unit('IC101', U, 4, 132, 100); w(q['12'], (q['12'][0], 112)); end('AGND', q['12'][0], 112, 'd'); w(q['13'], (q['13'][0], 90), (q['14'][0], 90), q['14']); d.lab('D.O', q['14'][0], 90, 'r')
    # ---- Empfänger
    d.frame('Symmetrischer Empfänger, Verstärkung 1', 150, 24, 402, 126); y1, y2 = 50.8, 91.44
    d.lab('I+', 162.56, y1, 'l'); d.lab('I-', 162.56, y2, 'l'); x = 172.72; p, r = d.part('R101', x, 63.5), d.part('R102', x, 78.74); w(p['1'], (x, y1)); w(r['2'], (x, y2)); dot(x, y1); dot(x, y2); w(p['2'], r['1']); w((x, 71.12), (x + 6.35, 71.12)); dot(x, 71.12); end('AGND', x + 6.35, 71.12, 'd')
    a, b = d.hpart('C111', 187.96, y1), d.hpart('C112', 187.96, y2); w((162.56, y1), a['1']); w((162.56, y2), b['1']); e, f = d.hpart('R114', 205.74, y1), d.hpart('R115', 205.74, y2); w(a['2'], e['1']); w(b['2'], f['1']); d.lab('IN+.C', 195.58, y1, 'd'); d.lab('IN-.C', 195.58, y2, 'd')
    c = d.part('C110', 218.44, 71.12); w(c['1'], (218.44, y1)); w(c['2'], (218.44, y2)); dot(218.44, y1); dot(218.44, y2); d.lab('F+', 218.44, 58.42, 'r'); d.lab('F-', 218.44, 83.82, 'r')
    g, h = d.hpart('R112', 233.68, y1), d.hpart('R113', 233.68, y2); w(e['2'], g['1']); w(f['2'], h['1'])
    x = 248.92; p, r = d.part('R108', x, 40.64), d.part('C105', x + 15.24, 40.64); w(p['1'], (x, y1)) if 0 else None; w(g['2'], (x, y1), (x + 15.24, y1), (279.4, y1), (279.4, 66.04)); w(p['2'], (x, y1)); w(r['2'], (x + 15.24, y1)); dot(x, y1); dot(x + 15.24, y1); w(p['1'], (x, 33.02), (x + 15.24, 33.02), r['1']); w((x + 15.24, 33.02), (x + 22.86, 33.02)); dot(x + 15.24, 33.02); end('AGND', x + 22.86, 33.02, 'd'); d.lab('C.+', x + 22.86, y1, 'u')
    q = d.unit('IC101', U, 3, 287.02, 68.58); w((279.4, 66.04), q['10']); w(q['9'], (279.4, y2), h['2']); dot(279.4, y2); d.lab('C.-', 256.54, y2, 'u')
    p, r = d.hpart('R105', 294.64, y2), d.hpart('C109', 294.64, y2 + 12.7); w((279.4, y2), p['1']); w((284.48, y2), (284.48, y2 + 12.7), r['1']); dot(284.48, y2); w(p['2'], (307.34, y2)); w(r['2'], (307.34, y2 + 12.7), (307.34, 68.58)); dot(307.34, y2); w(q['8'], (322.58, 68.58)); dot(307.34, 68.58); d.lab('C.O', 314.96, 68.58, 'u')
    t = d.part('T101', 322.58, 76.2, tx=-10); w((322.58, 68.58), t['3']); r = d.part('R110', 322.58, 91.44); w(t['1'], r['1']); d.lab('T.1', 322.58, 83.82, 'r'); end('AGND', *r['2'], 'd'); w(t['2'], (340.36, 76.2)); d.lab('T.W', 340.36, 76.2, 'r')
    d.text('T101: Pegelsteller, von außen an der\nPlatinenkante zugänglich', 340, 84, 1.3)
    # ---- Ausgangstreiber
    d.frame('Symmetrischer Ausgangstreiber', 14, 130, 402, 262); yb, ya = 172.72, 226.06
    r = d.hpart('R109', 60.96, yb - 2.54 + 5.08); d.lab('T.W', *r['1'], 'l'); X = 81.28; q = d.unit('IC101', U, 2, 104.14, yb); w(r['2'], (X, yb + 2.54), q['6']) ; w((91.44, yb - 2.54), (91.44, yb - 10.16)) if 0 else None; end('AGND', 91.44, yb - 2.54, 'd') if 0 else d.lab('AGND', *q['5'], 'l')
    dot(X, yb + 2.54); d.lab('B.-', 71.12, yb + 2.54, 'u'); c, p = d.hpart('C108', 104.14, yb + 15.24), d.hpart('R107', 121.92, yb + 27.94); w((X, yb + 2.54), (X, yb + 15.24), (X, yb + 27.94), p['1']); w((X, yb + 15.24), c['1']); dot(X, yb + 15.24)
    o = d.hpart('R121', 134.62, yb); w(q['7'], (119.38, yb), o['1']); w(c['2'], (119.38, yb + 15.24), (119.38, yb)); dot(119.38, yb); d.lab('B.O', 119.38, yb + 7.62, 'r'); w(o['2'], (149.86, yb)); w(p['2'], (149.86, yb + 27.94), (149.86, yb)); dot(149.86, yb)
    q = d.unit('IC101', U, 1, 195.58, ya); d.lab('AGND', *q['3'], 'l'); X = 175.26; w((X, ya + 2.54), q['2']); dot(X, ya + 2.54)
    r = d.hpart('R106', 165.1, ya + 2.54); w((149.86, yb + 27.94), (149.86, ya + 2.54), r['1']); dot(149.86, yb + 27.94); w(r['2'], (X, ya + 2.54)); d.lab('A.-', X, ya + 7.62, 'l')
    c, p = d.hpart('C104', 195.58, ya + 15.24), d.hpart('R104', 213.36, ya + 27.94); w((X, ya + 2.54), (X, ya + 15.24), (X, ya + 27.94), p['1']); w((X, ya + 15.24), c['1']); dot(X, ya + 15.24)
    o = d.hpart('R120', 226.06, ya); w(q['1'], (210.82, ya), o['1']); w(c['2'], (210.82, ya + 15.24), (210.82, ya)); dot(210.82, ya); d.lab('A.O', 210.82, ya + 7.62, 'r'); w(o['2'], (241.3, ya)); w(p['2'], (241.3, ya + 27.94), (241.3, ya)); dot(241.3, ya)
    c = d.part('C103', 256.54, 199.39); w((149.86, yb), (256.54, yb), c['1']); w((241.3, ya), (256.54, ya), c['2']); dot(256.54, yb); dot(256.54, ya); a, b = d.hpart('C113', 279.4, yb), d.hpart('C114', 279.4, ya); w((256.54, yb), a['1']); w((256.54, ya), b['1']); d.lab('OUT+', 266.7, yb, 'u'); d.lab('OUT-', 266.7, ya, 'u'); d.lab('O+', *a['2'], 'r'); d.lab('O-', *b['2'], 'r')
