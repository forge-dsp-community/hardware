#!/usr/bin/env python3
"""AD/DA V4.0: Bauteile, Netze und Padlagen (einzige Quelle für Schaltplan und Platine).

Koordinaten in mm, x von links, y von oben, Draufsicht (Durchsicht für die Unterseite),
gemessen an den Lötstopp-Bildern der Eurocircuits-PDF und den Eagle-Bildern.
P(ref, wert, bauform, seite, {pad: (netz, x, y)}, mpn, herkunft)
herkunft: 'S' = im Original-Schaltplan benannt, 'L' = nur aus dem Original-Layout (Wert/Typ gewählt)
"""
PARTS = []

def P(ref, value, fp, side, pads, mpn='', src='S', **kw):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, pads=pads, mpn=mpn, src=src, **kw))

X7R06, C0G06, X7R08 = 'GRM188R71C104KA01D', 'GRM1885C1H%s', 'GRM21BR71H104KA01L'
TANT = 'TPSC476K016R0110'
C100P, C2N7 = C0G06 % '101JA01D', C0G06 % '272JA01D'

# ---- Wandler ------------------------------------------------------------------------------
PCM = {1: 'VREFL.{n}', 2: 'GND', 3: 'VCOML.{n}', 4: 'VINL+.{n}', 5: 'VINL-.{n}', 6: 'GND', 7: 'GND', 8: '3V3', 9: 'FS0',
       10: 'FS1', 11: 'GND', 12: 'HPFD', 13: 'GND', 14: '3V3', 15: 'AD.OUT.{n}', 16: 'BCLK.IN', 17: 'LRCLK', 18: 'MCLK',
       19: 'nRST.PCM4202', 20: 'CLIPR.{n}', 21: 'CLIPL.{n}', 22: '5V0', 23: 'GND', 24: 'VINR-.{n}', 25: 'VINR+.{n}',
       26: 'VCOMR.{n}', 27: 'GND', 28: 'VREFR.{n}'}
NAMES = {  # je ADC: Tantal VREFL/VREFR/VCC/VDD, 100n VREFL/VCOML/VREFR/VCOMR/VCC/VDD
    3: ('C111', 'C110', 'C109', 'C112', 'C128', 'C129', 'C127', 'C126', 'C125', 'C130'),
    2: ('C107', 'C106', 'C105', 'C108', 'C122', 'C123', 'C121', 'C120', 'C119', 'C124'),
    1: ('C103', 'C102', 'C101', 'C104', 'C116', 'C117', 'C115', 'C114', 'C113', 'C118')}
for n, o in ((3, 0.0), (2, 15.24), (1, 30.48)):
    pads = {}
    for i in range(1, 15):
        pads[str(i)] = (PCM[i].format(n=n), 18.16 + o, 13.0 + (i - 1) * 0.65)
        pads[str(29 - i)] = (PCM[29 - i].format(n=n), 11.24 + o, 13.0 + (i - 1) * 0.65)
    P('IC10%d' % n, 'PCM4202', 'SSOP-28', 'B', pads, 'PCM4202IDB')
    a = NAMES[n]; v = lambda s: '%s.%d' % (s, n)
    P(a[0], '47uF 16V', 'TANT-C', 'B', {'1': (v('VREFL'), 20.62 + o, 7.56), '2': ('GND', 15.66 + o, 7.56)}, TANT)
    P(a[1], '47uF 16V', 'TANT-C', 'B', {'1': (v('VREFR'), 8.76 + o, 7.56), '2': ('GND', 13.72 + o, 7.56)}, TANT)
    P(a[2], '47uF 16V', 'TANT-C', 'B', {'1': ('5V0', 8.36 + o, 20.21), '2': ('GND', 8.36 + o, 25.17)}, TANT)
    P(a[3], '47uF 16V', 'TANT-C', 'B', {'1': ('3V3', 17.17 + o, 24.6), '2': ('GND', 12.21 + o, 24.6)}, TANT)
    P(a[4], '100nF', '0805', 'B', {'1': (v('VREFL'), 18.42 + o, 10.63), '2': ('GND', 16.52 + o, 10.63)}, X7R08)
    P(a[5], '100nF', '0805', 'B', {'1': (v('VCOML'), 20.36 + o, 14.88), '2': ('GND', 20.36 + o, 12.98)}, X7R08)
    P(a[6], '100nF', '0805', 'B', {'1': (v('VREFR'), 10.93 + o, 10.63), '2': ('GND', 12.83 + o, 10.63)}, X7R08)
    P(a[7], '100nF', '0805', 'B', {'1': (v('VCOMR'), 9.02 + o, 14.88), '2': ('GND', 9.02 + o, 12.98)}, X7R08)
    P(a[8], '100nF', '0805', 'B', {'1': ('5V0', 9.05 + o, 17.65), '2': ('GND', 7.15 + o, 17.65)}, X7R08)
    P(a[9], '100nF', '0805', 'B', {'1': ('3V3', 20.36 + o, 22.12), '2': ('GND', 20.36 + o, 20.22)}, X7R08)

# ---- Analogeingänge: Steckplatz-Kontakte + Filter ------------------------------------------
# (Steckplatz, Netz-Kennung, ADC, x-Versatz, C(IN- nach GND), C(IN+/IN-), C(IN+ nach GND))
for j, ch, n, k, cm, cd, cp in (('J11', 'R', 3, 0, 'C41', 'C42', 'C40'), ('J12', 'L', 3, 1, 'C39', 'C36', 'C19'),
                               ('J13', 'R', 2, 2, 'C47', 'C52', 'C46'), ('J14', 'L', 2, 3, 'C43', 'C44', 'C45'),
                               ('J15', 'R', 1, 4, 'C51', 'C54', 'C50'), ('J16', 'L', 1, 5, 'C48', 'C53', 'C49')):
    o = 7.62 * k; ip, im = 'VIN%s+.%d' % (ch, n), 'VIN%s-.%d' % (ch, n)
    P(j, 'Eingangskarte %s%d' % (ch, n), 'IN-SLOT' if k < 5 else 'IN-SLOT-R', 'B',
      {'1': (im, (12.38 if k < 5 else 12.17) + o, 1.17), '2': (ip, (12.38 if k < 5 else 12.17) + o, 3.17)}, '-')
    if k < 5:
        P(cm, '100pF C0G', '0603', 'B', {'1': (im, 13.93 + o, 1.14), '2': ('GND', 15.63 + o, 1.14)}, C100P)
        P(cd, '2.7nF C0G', '0603', 'B', {'1': (ip, 13.91 + o, 3.05), '2': (im, 15.61 + o, 3.05)}, C2N7)
    else:
        P(cm, '100pF C0G', '0603', 'B', {'1': (im, 51.97, 2.87), '2': ('GND', 51.97, 1.17)}, C100P)
        P(cd, '2.7nF C0G', '0603', 'B', {'1': (ip, 49.87, 4.91), '2': (im, 51.57, 4.91)}, C2N7)
    xp, xg = {4: (42.25, 43.95), 5: (47.03, 45.33)}.get(k, (13.93 + o, 15.63 + o))
    P(cp, '100pF C0G', '0603', 'B', {'1': (ip, xp, 4.91), '2': ('GND', xg, 4.91)}, C100P)

# ---- Portexpander --------------------------------------------------------------------------
pca = {1: '3V3', 2: 'CLIPL.3', 3: 'CLIPR.3', 4: 'CLIPL.2', 5: 'CLIPR.2', 6: 'GND', 7: 'CLIPL.1', 8: 'CLIPR.1',
       9: 'nRST.PCM4202', 10: 'RST.ES9018', 11: 'OVF-AD', 12: 'SCL.PIPE.1', 13: 'SDA.PIPE.1', 14: '3V3', 15: '3V3',
       16: '3V3', 17: 'GND'}
pads = {'17': ('GND', 4.53, 12.78)}
for i in range(4):
    a = -0.75 + 0.5 * i
    pads[str(1 + i)] = (pca[1 + i], 4.53 + 1.52, 12.78 + a)
    pads[str(5 + i)] = (pca[5 + i], 4.53 - a, 12.78 + 1.52)
    pads[str(9 + i)] = (pca[9 + i], 4.53 - 1.52, 12.78 - a)
    pads[str(13 + i)] = (pca[13 + i], 4.53 + a, 12.78 - 1.52)
P('IC104', 'PCA9554ABS3', 'HVQFN-16', 'B', pads, 'PCA9554ABS3')
P('C131', '100nF', '0805', 'B', {'1': ('3V3', 4.91, 9.3), '2': ('GND', 4.91, 7.4)}, X7R08)
P('R12', '4k7', 'R0603', 'B', {'1': ('nRST.PCM4202', 3.02, 16.8), '2': ('GND', 3.02, 18.5)}, 'RC0603FR-074K7L')
P('R11', '4k7', 'R0603', 'B', {'1': ('3V3', 11.83, 29.92), '2': ('RST.ES9018', 13.53, 29.92)}, 'RC0603FR-074K7L')

# ---- ES9018S -------------------------------------------------------------------------------
ES = {1: '1V2_AVCC', 2: 'VOUT1+', 3: 'VOUT1-', 4: 'VOUT3-', 5: 'VOUT3+', 6: 'AGND', 7: '3V3_AVCC_L', 8: 'RST.ES9018', 9: 'GND',
      10: '3V3_AVCC_L', 11: 'AGND', 12: 'VOUT5+', 13: 'VOUT5-', 14: 'VOUT7-', 15: 'VOUT7+', 16: '1V2_AVCC', 17: '3V3_AVCC_L',
      18: 'AGND', 19: 'GND', 20: '1V2_DVCC', 21: 'SDA.PIPE.2', 22: 'SCL.PIPE.2', 23: None, 24: 'MCLK.DA', 25: '3V3.NOHF',
      26: 'OVF-DA_LOCK', 27: None, 28: None, 29: '1V2_DVCC', 30: 'GND', 31: 'AGND', 32: '3V3_AVCC_R', 33: '1V2_AVCC',
      34: 'VOUT8+', 35: 'VOUT8-', 36: 'VOUT6-', 37: 'VOUT6+', 38: 'AGND', 39: '3V3_AVCC_R', 40: 'AUTOMUTE', 41: 'GND',
      42: '3V3_AVCC_R', 43: 'AGND', 44: 'VOUT4+', 45: 'VOUT4-', 46: 'VOUT2-', 47: 'VOUT2+', 48: '1V2_AVCC', 49: '3V3_AVCC_R',
      50: 'AGND', 51: 'GND', 52: 'GND', 53: 'GND', 54: 'GND', 55: 'DA.X.4', 56: 'DA.X.3', 57: 'DA.X.2', 58: 'DA.X.1',
      59: 'LRCLK', 60: 'BCLK.OUT', 61: '1V2_DVCC', 62: '3V3.NOHF', 63: 'AGND', 64: '3V3_AVCC_L'}
CX, CY, R = 23.30, 36.78, 5.62
pads = {}
for i in range(16):
    a = -3.75 + 0.5 * i
    for n, x, y in ((1 + i, CX + a, CY - R), (17 + i, CX + R, CY + a), (33 + i, CX - a, CY + R), (49 + i, CX - R, CY - a)):
        pads[str(n)] = (ES[n], x, y)
P('IC105', 'ES9018S', 'LQFP-64', 'B', pads, 'ES9018S')
for ref, net, gnd, x1, y1, x2, y2 in (
        ('C20', '1V2_AVCC', 'AGND', 19.18, 28.96, 17.48, 28.96), ('C16', '3V3_AVCC_L', 'AGND', 22.53, 28.96, 20.83, 28.96),
        ('C6', '3V3_AVCC_L', 'AGND', 24.05, 28.96, 25.75, 28.96), ('C21', '1V2_AVCC', 'AGND', 27.38, 28.96, 29.08, 28.96),
        ('C29', '3V3_AVCC_L', 'AGND', 17.17, 31.38, 15.47, 31.38), ('C28', '3V3_AVCC_L', 'AGND', 29.42, 31.38, 31.12, 31.38),
        ('C22', '1V2_AVCC', 'AGND', 19.18, 44.68, 17.48, 44.68), ('C23', '3V3_AVCC_R', 'AGND', 22.53, 44.68, 20.83, 44.68),
        ('C24', '3V3_AVCC_R', 'AGND', 24.05, 44.68, 25.75, 44.68), ('C25', '1V2_AVCC', 'AGND', 27.38, 44.68, 29.08, 44.68),
        ('C26', '3V3_AVCC_R', 'AGND', 17.17, 42.25, 15.47, 42.25), ('C27', '3V3_AVCC_R', 'AGND', 29.42, 42.25, 31.12, 42.25),
        ('C34', '1V2_DVCC', 'GND', 31.2, 33.42, 32.9, 33.42), ('C33', '3V3.NOHF', 'GND', 31.2, 36.94, 32.9, 36.94),
        ('C32', '1V2_DVCC', 'GND', 31.2, 40.24, 32.9, 40.24), ('C30', '3V3.NOHF', 'GND', 14.61, 33.4, 12.91, 33.4),
        ('C31', '1V2_DVCC', 'GND', 14.61, 35.32, 12.91, 35.32)):
    P(ref, '100nF', '0603', 'B', {'1': (net, x1, y1), '2': (gnd, x2, y2)}, X7R06)
P('X103', 'X-MCLK-DA', 'U.FL', 'F', {'1': ('MCLK.DA', 26.23, 36.62), '2': ('GND', 24.7, 35.15)}, 'U.FL-R-SMT-1(10)')

# ---- MCLK-Abschluss und Betriebsart (Oberseite) --------------------------------------------
P('C35', '10nF', '0603', 'F', {'1': ('MCLK', 44.72, 23.76), '2': ('MCLK.RC', 43.02, 23.76)}, 'GRM188R71H103KA01D')
P('R10', '49R9', 'R0603', 'F', {'1': ('MCLK.RC', 43.02, 25.6), '2': ('GND', 44.72, 25.6)}, 'RC0603FR-0749R9L')
for r, v, x, y in (('JP1', 'FS0', 17.95, 19.5), ('JP2', 'FS1', 33.53, 20.0), ('JP3', 'HPFD', 48.77, 20.0)):
    P(r, v, 'SJ3', 'F', {'1': ('GND', x, y - 1.2), '2': (v, x, y), '3': ('3V3', x, y + 1.2)}, '-')

# ---- 3V3.NOHF und 1V2_DVCC (ES9018 digital) -------------------------------------------------
FB = 'BLM21AG601SN1D'
C10U, C1U = 'GRM21BR61E106KA73L', 'GRM188R61E105KA12D'
P('FB201', '600R@100MHz', 'L0805', 'B', {'1': ('3V3', 9.8, 27.7), '2': ('3V3.NOHF', 7.9, 27.7)}, FB, 'L')
P('C201', '10uF 25V', '0805', 'B', {'1': ('3V3.NOHF', 7.9, 29.92), '2': ('GND', 9.8, 29.92)}, C10U, 'L')
P('U202', 'MCP1700T-1202E/MB', 'SOT-89', 'B', {'1': ('GND', 10.71, 32.38), '2': ('3V3.NOHF', 10.71, 33.88), '3': ('1V2_DVCC', 10.71, 35.38)},
  'MCP1700T-1202E/MB', 'L')
P('C202', '10uF 25V', '0805', 'B', {'1': ('1V2_DVCC', 8.88, 37.87), '2': ('GND', 6.98, 37.87)}, C10U, 'L')
P('C203', '100nF', '0603', 'B', {'1': ('1V2_DVCC', 9.05, 39.94), '2': ('GND', 7.35, 39.94)}, X7R06, 'L')

# ---- 1V2_AVCC (ES9018 VDD_L/R) --------------------------------------------------------------
P('FB202', '600R@100MHz', 'L0805', 'B', {'1': ('5V0', 2.39, 48.68), '2': ('5V0_1V2', 2.39, 50.58)}, FB, 'L')
P('C204', '10uF 25V', '0805', 'B', {'1': ('5V0_1V2', 4.94, 50.58), '2': ('AGND', 4.94, 48.68)}, C10U, 'L')
P('U201', 'TPS7A2012PDBV', 'SOT-23-5', 'B', {'1': ('5V0_1V2', 7.12, 50.6), '2': ('AGND', 7.12, 49.65), '3': ('EN_1V2', 7.12, 48.7),
                                             '4': ('ADJ_1V2', 9.72, 48.7), '5': ('1V2_AVCC', 9.72, 50.6)}, 'TPS7A2012PDBVR', 'L')
P('R201', 'n.b.', 'R0603', 'B', {'1': ('1V2_AVCC', 10.6, 46.84), '2': ('ADJ_1V2', 8.83, 46.84)}, '', 'L', dnp=True)
P('R202', 'n.b.', 'R0603', 'B', {'1': ('ADJ_1V2', 8.83, 46.84), '2': ('AGND', 7.06, 46.84)}, '', 'L', dnp=True)
P('C205', '10uF 25V', '0805', 'B', {'1': ('1V2_AVCC', 9.15, 52.55), '2': ('AGND', 7.25, 52.55)}, C10U, 'L')
P('C206', '100nF', '0603', 'B', {'1': ('1V2_AVCC', 9.3, 54.68), '2': ('AGND', 7.6, 54.68)}, X7R06, 'L')
P('JP5', 'EN 1V2', 'SJ3L-B', 'F', {'1': ('5V0_1V2', 6.55, 50.88), '2': ('EN_1V2', 7.8, 50.88), '3': ('AGND', 8.2, 52.45)}, '-', 'L')

# ---- 3,3-V-Referenz und Puffer für AVCC_L / AVCC_R -------------------------------------------
P('FB203', '600R@100MHz', 'L0805', 'B', {'1': ('5V0', 39.37, 48.79), '2': ('5V0_F', 39.37, 46.89)}, FB, 'L')
P('C207', '10uF 25V', '0805', 'B', {'1': ('5V0_F', 47.6, 46.89), '2': ('AGND', 47.6, 48.79)}, C10U, 'L')
P('U204', 'TPS7A2033PDBV', 'SOT-23-5', 'B', {'1': ('5V0_F', 51.45, 48.52), '2': ('AGND', 50.5, 48.52), '3': ('EN_REF', 49.55, 48.52),
                                             '4': ('ADJ_REF', 49.55, 45.92), '5': ('REF_3V3', 51.45, 45.92)}, 'TPS7A2033PDBVR', 'L')
P('JP4', 'EN REF', 'SJ3-B', 'F', {'1': ('5V0_F', 48.27, 48.2), '2': ('EN_REF', 49.47, 48.2), '3': ('AGND', 50.67, 48.2)}, '-', 'L')
P('R203', 'n.b.', 'R0603', 'B', {'1': ('REF_3V3', 51.22, 43.96), '2': ('ADJ_REF', 51.22, 42.26)}, '', 'L', dnp=True)
P('R204', 'n.b.', 'R0603', 'B', {'1': ('ADJ_REF', 49.5, 42.26), '2': ('AGND', 49.5, 43.96)}, '', 'L', dnp=True)
P('C208', '10uF 25V', '0805', 'B', {'1': ('REF_3V3', 50.72, 37.72), '2': ('AGND', 50.72, 35.82)}, C10U, 'L')
R1K, C1206 = 'RT0603BRD071KL', 'GRM31CR71E106KA12L'
P('R205', '1k 0.1%', 'R0603', 'B', {'1': ('REF_3V3', 48.7, 35.78), '2': ('REF_L', 47.0, 35.78)}, R1K, 'L')
P('R206', '1k 0.1%', 'R0603', 'B', {'1': ('REF_3V3', 48.7, 37.8), '2': ('REF_R', 47.0, 37.8)}, R1K, 'L')
P('C209', '10uF 25V', '1206', 'B', {'1': ('REF_L', 47.32, 33.5), '2': ('AGND', 50.12, 33.5)}, C1206, 'L')
P('C210', '10uF 25V', '1206', 'B', {'1': ('REF_R', 47.32, 40.08), '2': ('AGND', 50.12, 40.08)}, C1206, 'L')
P('U203', 'OPA2365AID', 'SOIC-8', 'B', {'1': ('3V3_AVCC_R', 41.38, 39.46), '2': ('3V3_AVCC_R', 40.11, 39.46), '3': ('REF_R', 38.84, 39.46),
  '4': ('AGND', 37.57, 39.46), '5': ('REF_L', 37.57, 34.2), '6': ('3V3_AVCC_L', 38.84, 34.2), '7': ('3V3_AVCC_L', 40.11, 34.2),
  '8': ('V+_AVCC', 41.38, 34.2)}, 'OPA2365AIDR', 'L')
P('X102', 'V+ AVCC', 'HDR-2.54', 'F', {'1': ('5V0_F', 45.13, 40.6), '2': ('V+_AVCC', 45.13, 38.06), '3': ('X102.34', 45.13, 35.52),
  '4': ('X102.34', 45.13, 32.98)}, 'Drahtbrücke auf 1-2, auf der Oberseite eingelötet (keine Stiftleiste)', 'L')
P('C211', '100nF', '0603', 'B', {'1': ('V+_AVCC', 43.16, 35.86), '2': ('AGND', 43.16, 34.16)}, X7R06, 'L')
P('C212', '10uF 25V', '0805', 'B', {'1': ('V+_AVCC', 43.08, 37.98), '2': ('AGND', 43.08, 39.88)}, C10U, 'L')
P('C213', '47uF 16V', 'TANT-C', 'B', {'1': ('3V3_AVCC_L', 42.37, 30.07), '2': ('AGND', 47.33, 30.07)}, TANT, 'L')
P('C214', '47uF 16V', 'TANT-C', 'B', {'1': ('3V3_AVCC_R', 42.37, 43.54), '2': ('AGND', 47.33, 43.54)}, TANT, 'L')
# Halbe AVCC als Bezug der I/V-Wandler
for (a, b, c), av, vr, s, y0 in ((('R207', 'R208', 'C215'), '3V3_AVCC_L', 'I.1-VREF', 1, 36.8), (('R209', 'R210', 'C216'), '3V3_AVCC_R', 'I.2-VREF', -1, 36.8)):
    y = lambda d: y0 - s * d
    P(a, '1k 0.1%', 'R0603', 'B', {'1': (av, 39.67, y(7.18)), '2': (vr, 39.67, y(5.48))}, R1K, 'L')
    P(b, '1k 0.1%', 'R0603', 'B', {'1': (vr, 37.79, y(5.48)), '2': ('AGND', 37.79, y(7.18))}, R1K, 'L')
    P(c, '10uF 25V', '1206', 'B', {'1': (vr, 35.65, y(2.81)), '2': ('AGND', 35.65, y(5.61))}, C1206, 'L')
P('D201', 'grün', 'LED-HOLE', 'B', {'2': ('REF_3V3', 50.19, 51.42), '1': ('LED.K', 48.59, 51.42)}, 'LTST-C190KGKT', 'L')
P('R211', '1k', 'R0603', 'B', {'1': ('LED.K', 48.52, 53.24), '2': ('AGND', 50.22, 53.24)}, 'RC0603FR-071KL', 'L')
P('JP6', 'GND-AGND', 'SJ2', 'F', {'1': ('GND', 35.88, 37.0), '2': ('AGND', 37.18, 37.0)}, '-', 'L')

# ---- Steckplätze und Randkontakt -------------------------------------------------------------
for k in range(4):
    x = 14.86 + 10.16 * k - (0.1 if k == 0 else 0)
    a, b = 2 * k + 1, 2 * k + 2
    nets = ('VOUT%d+' % b, 'I.2-VREF', 'VOUT%d-' % b, 'VOUT%d+' % a, 'I.1-VREF', 'VOUT%d-' % a)
    P('J%d' % (k + 1), 'I/V-Karte %d' % (k + 1), 'OUT-SLOT', 'B', {str(i + 1): (nets[i], 14.98 + 10.16 * k, 48.93 + 1.27 * i) for i in range(6)}, '-')
XN = ['OVF-AD', 'nRST.1.DEVICES', 'SDA.PIPE.1', 'SCL.PIPE.1', 'SCL.PIPE.2', 'SDA.PIPE.2', 'AD.OUT.3', 'AD.OUT.2', 'AD.OUT.1', 'AD.OUT.4',
      'OVF-DA_LOCK', 'nRST.2.DEVICES', 'MCLK', 'BCLK.IN', 'BCLK.OUT', 'LRCLK', 'DA.IN.1', 'DA.IN.2', 'DA.IN.3', 'DA.IN.4']
pads = {str(i + 1): (XN[i] if XN[i] not in ('nRST.1.DEVICES', 'AD.OUT.4', 'nRST.2.DEVICES', 'DA.IN.1', 'DA.IN.2', 'DA.IN.3', 'DA.IN.4') else None,
                     0.127, 7.12 + 2.0 * i) for i in range(20)}
pads.update({'21': ('GND', 0.127, 0.087), '22': ('3V3', 0.127, 2.796), '23': ('5V0', 0.127, 48.008), '24': (None, 0.127, 51.564),
             '25': ('AGND', 0.127, 56.221), '26': ('AGND', 53.044, 56.221), '27': (None, 53.044, 4.32)})
P('X100', 'Randkontakt', 'EDGE', 'B', pads, '-')
P('X101', 'DA von x_core', 'HDR-2.00', 'F', {str(i + 1): ('DA.X.%d' % (i + 1), 2.64, 39.12 + 2.0 * i) for i in range(4)}, 'Buchsenleiste 1x04 2,0 mm, 4,5 mm hoch')

NCNAME = {('IC105', '23'): 'XO', ('IC105', '27'): 'NC', ('IC105', '28'): 'NC'}           # Pinnamen offener Pins
NCNAME.update({('X100', str(i + 1)): n for i, n in enumerate(['OVF-AD', 'nRST.1', 'SDA.1', 'SCL.1', 'SCL.2', 'SDA.2', 'AD.OUT.3', 'AD.OUT.2', 'AD.OUT.1', 'AD.OUT.4', 'LOCK', 'nRST.2', 'MCLK', 'BCLK.IN', 'BCLK.OUT', 'LRCLK', 'DA.IN.1', 'DA.IN.2', 'DA.IN.3', 'DA.IN.4', 'GND', '3V3', '5V0', 'frei', 'AGND', 'AGND', 'frei'])})
BYREF = {p['ref']: p for p in PARTS}
assert len(BYREF) == len(PARTS)
