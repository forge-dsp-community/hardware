# DSP-Karte mit FIR: ein ADSP-21565 ersetzt die beiden TAS3108 von forge_x_core_v30.
# Einzige Quelle für Schaltplan und Platine. symbol "Device:R" = KiCad-Bibliothek, "FIR:<Name>" = erzeugtes Kastensymbol.
PROJ = 'forge_x_core_fir'
GND, V33, VIO, V18, V10 = 'GND', '3V3', '3V3.IO', '1V8', '1V0'
C0402, C0603, C0805 = 'Capacitor_SMD:C_0402_1005Metric', 'Capacitor_SMD:C_0603_1608Metric', 'Capacitor_SMD:C_0805_2012Metric'
R0402, R0603 = 'Resistor_SMD:R_0402_1005Metric', 'Resistor_SMD:R_0603_1608Metric'

# ---- Anschlüsse des ADSP-21565 im LQFP-120 (Datenblatt Rev. B, Tabellen "120-Lead LQFP Lead Assignments")
INT = (1, 3, 4, 8, 13, 17, 22, 29, 32, 33, 44, 45, 57, 59, 60, 61, 69, 80, 87, 88, 89, 91, 93, 94, 95, 110, 117, 118, 119)
EXT = (12, 24, 38, 50, 68, 78, 101, 111)
REF = (7, 11, 23, 39, 51, 67, 79, 100, 112)
VSS = (2, 9, 30, 31, 58, 62, 86, 90, 92, 120, 121)
SIG = {5: 'SYS_CLKIN0', 6: 'SYS_XTAL0', 10: 'SYS_CLKOUT', 81: 'HADC0_VIN0', 82: 'HADC0_VIN1', 83: 'HADC0_VREFP', 84: 'HADC0_VREFN', 85: 'VDD_ANA',
       96: 'JTG_TDI', 97: 'JTG_TCK', 98: 'JTG_TMS', 99: 'JTG_TDO', 102: 'SYS_FAULT', 103: '~{JTG_TRST}', 104: '~{SYS_HWRST}', 105: 'SYS_BMODE0', 106: 'SYS_BMODE1', 107: '~{SYS_RESOUT}',
       14: 'PA_00/SPI2_MISO', 15: 'PA_01/SPI2_MOSI', 16: 'PA_02/SPI2_D2', 18: 'PA_03/SPI2_D3', 19: 'PA_04/SPI2_CLK', 20: 'PA_05/SPI2_SEL1', 21: 'PA_06/UART0_TX', 25: 'PA_07/UART0_RX',
       26: 'PA_08', 27: 'PA_09', 28: 'PA_10/TWI0_SCL', 34: 'PA_11/TWI0_SDA', 35: 'PA_12', 36: 'PA_13', 37: 'PA_14/TWI2_SCL', 40: 'PA_15/TWI2_SDA',
       108: 'PB_00', 109: 'PB_01', 113: 'PB_02', 114: 'PB_03', 115: 'PB_04', 116: 'PB_05',
       **{p: 'DAI0_%02d' % n for p, n in zip((41, 42, 43, 46, 47, 48, 49, 52, 53, 54, 55, 56), (*range(1, 11), 19, 20))},
       **{p: 'DAI1_%02d' % n for p, n in zip((77, 76, 75, 74, 73, 72, 71, 70, 66, 65, 64, 63), (*range(1, 11), 19, 20))}}
NC_OUT = {10, 107, 6}
assert sorted([*INT, *EXT, *REF, *VSS, *SIG]) == list(range(1, 122))
def _t(p): return 'input' if p in (5, 96, 97, 98, 103, 104, 105, 106, 81, 82, 83, 84) else 'power_in' if p == 85 else 'output' if p in (6, 10, 99, 107) else 'bidirectional'
_l = lambda ps: [(str(p), SIG[p], _t(p)) for p in ps]
SYMBOLS = {
    'ADSP-21565': (_l([5, 6, 104, 105, 106, 96, 97, 98, 99, 103, 102, 28, 34, 37, 40, 20, 19, 15, 14, 16, 18, 21, 25, 81, 82, 83, 84, 85]) + [(str(p), 'VDD_INT.%d' % (i + 1), 'power_in') for i, p in enumerate(INT)],
                   _l([54, 53, 52, 48, 46, 42, 49, 47, 43, 41, 55, 56, 77, 76, 75, 74, 73, 72, 71, 70, 66, 65, 64, 63, 26, 27, 35, 36, 108, 109, 113, 114, 115, 116, 10, 107])
                   + [(str(p), '%s.%d' % (n, i + 1), 'power_in') for n, ps in (('VDD_EXT', EXT), ('VDD_REF', REF), ('GND', VSS)) for i, p in enumerate(ps)], 'Analog Devices ADSP-21565, SHARC+ mit FIR- und IIR-Rechenwerk, LQFP-120 14x14 mm'),
    'TPS62A02A': ([('3', 'VIN', 'power_in'), ('4', 'EN', 'input'), ('1', 'GND', 'power_in')], [('2', 'SW', 'power_out'), ('5', 'FB', 'input'), ('6', 'PG', 'open_collector')], 'TI TPS62A02A, Abwärtswandler 2 A, 2,4 MHz, SOT-563'),
    'TLV755P': ([('1', 'IN', 'power_in'), ('3', 'EN', 'input'), ('2', 'GND', 'power_in')], [('5', 'OUT', 'power_out'), ('4', 'NC', 'no_connect')], 'TI TLV755P, Linearregler 500 mA, SOT-23-5'),
    'TPS22918': ([('1', 'VIN', 'power_in'), ('3', 'ON', 'input'), ('2', 'GND', 'power_in')], [('6', 'VOUT', 'power_out'), ('5', 'QOD', 'passive'), ('4', 'CT', 'passive')], 'TI TPS22918, Lastschalter 2 A, SOT-23-6'),
    'TPS3808G01': ([('6', 'VDD', 'power_in'), ('5', 'SENSE', 'input'), ('3', '~{MR}', 'input'), ('4', 'CT', 'passive'), ('2', 'GND', 'power_in')], [('1', '~{RESET}', 'open_collector')], 'TI TPS3808G01, Spannungswächter, SOT-23-6'),
    '24LC512': ([('1', 'A0', 'input'), ('2', 'A1', 'input'), ('3', 'A2', 'input'), ('7', 'WP', 'input'), ('6', 'SCL', 'input'), ('5', 'SDA', 'bidirectional')], [('8', 'VCC', 'power_in'), ('4', 'GND', 'power_in')], 'EEPROM 64 KByte, TSSOP-8'),
    'W25Q32JV': ([('1', '~{CS}', 'input'), ('6', 'CLK', 'input'), ('5', 'DI/IO0', 'bidirectional'), ('2', 'DO/IO1', 'bidirectional'), ('3', 'WP/IO2', 'bidirectional'), ('7', 'HOLD/IO3', 'bidirectional')], [('8', 'VCC', 'power_in'), ('4', 'GND', 'power_in')], 'SPI-Flash 4 MByte, SOIC-8'),
    'STL20': ([(str(i), n, 'passive') for i, n in enumerate(['1', '2', '3', '4', 'SCL', 'SDA', '7', '8', '9', '10', '11', '~{RST}', 'MCLK', 'BCLK', 'BCLK.2', 'LRCLK', 'IN.1', 'IN.2', 'IN.3', 'IN.4'], 1)], [], 'Stiftleiste 1x20, 2,0 mm'),
    'STL4': ([(str(i), 'OUT.%d' % i, 'passive') for i in (1, 2, 3, 4)], [], 'Stiftleiste 1x04, 2,0 mm'),
    'STL6': ([(str(i), n, 'passive') for i, n in enumerate(['1', '2', 'GND', 'GND', '3V3', '3V3'], 1)], [], 'Stiftleiste 2x03, 2,0 mm'),
    'JTAG10': ([(str(i), n, 'passive') for i, n in enumerate(['VREF', 'TMS', 'GND', 'TCK', 'GND', 'TDO', 'frei', 'TDI', '~{TRST}', '~{RESET}'], 1)], [], 'Debug-Stecker 2x05, 1,27 mm'),
}
P = []
def part(ref, sym, val, fp, mpn='', at=None, **pins):
    P.append(dict(ref=ref, sym=sym, val=val, fp=fp, mpn=mpn, at=at, pins={k.lstrip('_'): v for k, v in pins.items()}))
def R(ref, val, a, b, at, fp=R0402, mpn=''): part(ref, 'Device:R', val, fp, mpn, at, _1=a, _2=b)
def C(ref, val, a, b, at, fp=C0402, mpn=''): part(ref, 'Device:C', val, fp, mpn or {'100nF': 'GRM155R71C104KA88D', '1uF': 'GRM188R71C105KA12D', '10uF': 'GRM188R61A106KE69D', '22uF': 'GRM21BR61A226ME51L', '10nF': 'GRM155R71C103KA01D', '12pF': 'GRM1555C1H120JA01D'}.get(val, ''), at, _1=a, _2=b)
SCL, SDA = 'SCL.PIPE.2', 'SDA.PIPE.2'
CX, CY = 17.6, 21.5      # Mitte des DSP
def ring(pin, r, off=0):
    """Platz hinter Anschluss pin im Abstand r von der Mitte (DSP um 90 Grad gedreht), Bauteil radial"""
    s, k = divmod(pin - 1, 30); a = -5.8 + .4 * k + off
    if r < 6: a = max(-4.2, min(4.2, a))      # in den Ecken nicht übereinander
    x, y, rot = ((a, r, 90), (r, -a, 0), (-a, -r, 270), (-r, a, 180))[s]
    return round(CX + x, 3), round(CY + y, 3), rot

# ==== DSP
_dsp = {**{str(p): V10 for p in INT}, **{str(p): VIO for p in EXT}, **{str(p): V18 for p in (*REF, 85)}, **{str(p): GND for p in (*VSS, 81, 82, 83, 84)},
        '5': 'XI', '6': 'XO', '104': 'DSP.RST', '105': 'BMODE0', '106': 'BMODE1', '96': 'TDI', '97': 'TCK', '98': 'TMS', '99': 'TDO', '103': 'TRST', '102': 'FAULT', '113': 'LED',
        '14': 'FL.MISO', '15': 'FL.MOSI', '16': 'FL.D2', '18': 'FL.D3', '19': 'FL.CLK', '20': 'FL.CS', '21': 'UART.TX', '25': 'UART.RX', '28': SCL, '34': SDA, '37': SCL, '40': SDA,
        '41': 'OUT.4', '42': 'DSP.IN.4', '43': 'OUT.3', '46': 'DSP.IN.3', '47': 'OUT.2', '48': 'DSP.IN.2', '49': 'OUT.1', '52': 'DSP.IN.1', '53': 'LRCLK', '54': 'BCLK'}
part('U1', 'FIR:ADSP-21565', 'ADSP-21565', PROJ + ':LQFP-120-1EP_14x14mm_P0.4mm_EP5.4mm', 'ADSP-21565BSWZ8', (CX, CY, 90, 'F'), **{'_' + k: v for k, v in _dsp.items()})
n = 1
for a, b in ((11, 12), (23, 24), (39, 38), (51, 50), (67, 68), (79, 78), (100, 101), (112, 111)):      # je Paar VDD_REF und VDD_EXT
    o = .3 if a > b else -.3
    C('C%d' % n, '100nF', V18, GND, (*ring(a, 9.6, o), 'B')); C('C%d' % (n + 1), '100nF', VIO, GND, (*ring(b, 9.6, -o), 'B')); n += 2
C('C17', '100nF', V18, GND, (*ring(85, 9.6), 'B')); C('C18', '10nF', V18, GND, (*ring(7, 9.6), 'B')); n = 19
for p in (3, 13, 22, 33, 44, 59, 61, 69, 80, 88, 94, 110, 118):
    C('C%d' % n, '100nF', V10, GND, (*ring(p, 5.7, {33: .3, 59: -.3, 61: .3, 3: .3, 118: -.3, 88: -.3, 94: .3}.get(p, 0)), 'B')); n += 1
for i, (x, y, r) in enumerate(((0, 3.75, 0), (3.75, 0, 90), (0, -3.75, 180), (-3.75, 0, 270))): C('C%d' % (32 + i), '10uF', V10, GND, (CX + x, CY + y, r, 'B'), C0603)
part('Y1', 'Device:Crystal_GND24', '25 MHz', 'Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm', 'ABM8-25.000MHZ-B2-T', (12.3, 34.2, 0, 'F'), _1='XI', _3='XO', _2=GND, _4=GND)
C('C36', '12pF', 'XI', GND, (9.3, 34.9, 90, 'F')); C('C37', '12pF', 'XO', GND, (15.3, 33.9, 270, 'F'))
part('U2', 'FIR:W25Q32JV', 'W25Q32JV', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', 'W25Q32JVSNIQ', (20.6, 36.0, 0, 'F'), _1='FL.CS', _2='FL.MISO', _3='FL.D2', _4=GND, _5='FL.MOSI', _6='FL.CLK', _7='FL.D3', _8=VIO)
C('C38', '100nF', VIO, GND, (24.9, 34.0, 270, 'F')); R('R1', '10K', VIO, 'FL.CS', (16.3, 36.0, 270, 'F')); R('R2', '10K', VIO, 'FL.D3', (24.9, 37.2, 90, 'F')); R('R3', '10K', VIO, 'FL.D2', (16.3, 38.4, 270, 'F'))
# ==== Stiftleisten zum Mainboard, Plätze und Belegung wie forge_x_core_v30
part('X1', 'FIR:STL20', '1x20', PROJ + ':STL-1x20', '', (30.717, 21.48, 0, 'F'), _5=SCL, _6=SDA, _12='RST.2.DEVICES', _14='BCLK', _16='LRCLK', _17='DSP.IN.1', _18='DSP.IN.2', _19='DSP.IN.3', _20='DSP.IN.4', **{'_%d' % i: '' for i in (1, 2, 3, 4, 7, 8, 9, 10, 11, 13, 15)})
part('X2', 'FIR:STL4', '1x04', PROJ + ':STL-1x04', '', (33.257, 37.482, 0, 'F'), _1='DSP.X.OUT.1', _2='DSP.X.OUT.2', _3='DSP.X.OUT.3', _4='DSP.X.OUT.4')
part('X4', 'FIR:STL6', '2x03', PROJ + ':STL-2x03', '', (3.92, 21.421, 270, 'F'), _1='', _2='', _3=GND, _4=GND, _5=V33, _6=V33)
for i in (1, 2, 3, 4): R('R%d' % (3 + i), '47R', 'OUT.%d' % i, 'DSP.X.OUT.%d' % i, (28.0, 26.4 + 1.3 * i, 0, 'F'))
R('R8', '1K', VIO, SCL, (28.3, 11.2, 90, 'F')); R('R9', '1K', VIO, SDA, (27.1, 11.2, 90, 'F'))
# ==== EEPROMs: die Firmware sucht und beschreibt sie, solange der DSP noch im Reset steht. Der ADSP lädt nicht daraus.
for r, c, a0, x in (('U3', 'C39', GND, 25.2), ('U4', 'C40', V33, 16.4)):
    part(r, 'FIR:24LC512', '24LC512', 'Package_SO:TSSOP-8_4.4x3mm_P0.65mm', '24LC512-I/ST', (x, 5.5, 0, 'F'), _1=a0, _2=GND, _3=GND, _4=GND, _5=SDA, _6=SCL, _7=GND, _8=V33); C(c, '100nF', V33, GND, (x + .9, 2.1, 180, 'F'))
# ==== Versorgung: 1V0 Kern, 1V8 VDD_REF/VDD_ANA, 3V3.IO erst nach 1V8 (|VDD_EXT - VDD_REF| höchstens 1,89 V)
part('U5', 'FIR:TPS62A02A', 'TPS62A02A', 'Package_TO_SOT_SMD:SOT-563', 'TPS62A02ADRLR', (4.0, 28.1, 270, 'F'), _1=GND, _2='SW', _3=V33, _4=V33, _5='FB', _6='')
part('L1', 'Device:L', '1uH', 'Inductor_SMD:L_1008_2520Metric', 'DFE252012P-1R0M=P2', (4.85, 25.5, 0, 'F'), _1='SW', _2=V10)
C('C41', '10uF', V33, GND, (1.7, 27.4, 90, 'F'), C0805, 'GRM21BR61E106KA73L'); C('C42', '22uF', V10, GND, (7.95, 26.0, 270, 'F'), C0805); C('C43', '22uF', V10, GND, (7.95, 30.0, 270, 'F'), C0805)
R('R10', '100K 1%', V10, 'FB', (5.4, 30.3, 180, 'F')); R('R11', '150K 1%', 'FB', GND, (3.3, 30.3, 180, 'F'))      # 0,6 V x (1 + 100/150) = 1,00 V
part('U6', 'FIR:TLV755P', 'TLV75518P', 'Package_TO_SOT_SMD:SOT-23-5', 'TLV75518PDBVR', (4.0, 33.0, 0, 'F'), _1=V33, _2=GND, _3=V33, _4='', _5=V18)
C('C44', '1uF', V33, GND, (1.1, 34.4, 270, 'F'), C0603); C('C45', '1uF', V18, GND, (7.0, 33.95, 270, 'F'), C0603)
part('U7', 'FIR:TPS22918', 'TPS22918', 'Package_TO_SOT_SMD:SOT-23-6', 'TPS22918DBVR', (4.0, 37.2, 0, 'F'), _1=V33, _2=GND, _3=V18, _4='SW.CT', _5=VIO, _6=VIO)
C('C46', '1uF', V33, GND, (1.1, 38.6, 270, 'F'), C0603); C('C47', '10uF', VIO, GND, (7.0, 36.9, 270, 'F'), C0603); C('C48', '10nF', 'SW.CT', GND, (6.0, 39.4, 180, 'F'))
# ==== Reset: vom Mainboard (RST.2) oder Kernspannung unter 0,9 V
part('U8', 'FIR:TPS3808G01', 'TPS3808G01', 'Package_TO_SOT_SMD:SOT-23-6', 'TPS3808G01DBVR', (3.6, 16.4, 0, 'F'), _1='DSP.RST', _2=GND, _3='RST.2.DEVICES', _4='', _5='SENSE', _6=V33)
R('R12', '12K1 1%', V10, 'SENSE', (6.7, 17.2, 180, 'F')); R('R13', '10K 1%', 'SENSE', GND, (6.7, 15.9, 0, 'F')); R('R14', '10K', VIO, 'DSP.RST', (1.1, 13.7, 270, 'F')); C('C49', '100nF', V33, GND, (6.7, 14.6, 0, 'F'))
R('R15', '10K', VIO, 'BMODE0', (7.97, 21.0, 0, 'F')); R('R16', '10K', 'BMODE1', GND, (7.97, 22.2, 180, 'F')); R('R17', '10K', VIO, 'FAULT', (7.97, 19.8, 0, 'F')); R('R18', '4K7', 'TRST', GND, (7.97, 18.5, 180, 'F'))      # BMODE = 01: Start aus dem SPI-Flash
# ==== Entwicklung
part('X5', 'FIR:JTAG10', 'JTAG', 'Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical', '', (1.8, 4.6, 0, 'F'), _1=VIO, _2='TMS', _3=GND, _4='TCK', _5=GND, _6='TDO', _7='', _8='TDI', _9='TRST', _10='DSP.RST')
part('D1', 'Device:LED', 'grün', 'LED_SMD:LED_0603_1608Metric', '150060VS75000', (9.6, 38.6, 0, 'F'), _1=GND, _2='LED.A'); R('R19', '1K', 'LED', 'LED.A', (9.6, 37.0, 180, 'F'))
for r, net_, x in (('TP1', 'UART.TX', 12.2), ('TP2', 'UART.RX', 14.2), ('TP3', GND, 10.2)): part(r, 'Connector:TestPoint', net_, 'TestPoint:TestPoint_Pad_D1.0mm', '', (x, 40.8, 0, 'F'), _1=net_)

OUTLINE = [(0, 0), (32.173, 0), (32.173, 33.062), (34.629, 33.062), (34.629, 41.741), (33.528, 42.884), (0, 42.884)]
_all = [(-.5, -.5), (35.2, -.5), (35.2, 43.4), (-.5, 43.4)]
# Kupferflächen (Netz, Lage, Rang, Vieleck)
ZONES = [(GND, 'In1_Cu', 0, _all), (VIO, 'In2_Cu', 0, _all), (GND, 'F_Cu', 0, _all), (GND, 'B_Cu', 0, _all),
         (V10, 'In2_Cu', 3, [(10.4, 14.3), (24.8, 14.3), (24.8, 28.7), (10.4, 28.7), (10.4, 31.6), (5.4, 31.6), (5.4, 23.4), (10.4, 23.4)]),
         (V10, 'F_Cu', 4, [(5.3, 23.45), (7.2, 23.45), (7.2, 24.0), (9.1, 24.0), (9.1, 25.9), (7.5, 25.9), (7.5, 29.7), (6.4, 29.7), (6.4, 27.0), (5.3, 27.0)]), ('SW', 'F_Cu', 4, [(3.2, 24.2), (4.7, 24.2), (4.7, 26.8), (3.2, 26.8)]),
         (V33, 'F_Cu', 4, [(.6, 20.0), (3.0, 20.0), (3.0, 27.3), (3.6, 27.3), (3.6, 27.9), (2.6, 28.3), (.6, 28.3)])]
WIDTH = {n: .2 for n in (GND, V10, V33, VIO, V18, 'SW')}      # breiter passt nicht zwischen die Beine, die großen Ströme laufen über Flächen
# feste Vias: Kernspannung von der Drossel in die Versorgungslage, Masse am Wandler
VIAS = [(V10, 6.75, y) for y in (23.75, 24.4)] + [(V10, 6.95, y) for y in (27.6, 28.3)] + [(GND, 1.7, 29.4), (GND, 2.4, 29.4), (GND, 7.6, 32.1), (GND, 8.4, 32.1)]
# Stege zu diesen Vias (Lage F, Breite 0,4 mm)
STUBS = [(V10, [(5.9, 25.0), (6.75, 24.4), (6.75, 23.75), (6.75, 24.4), (7.7, 25.05)]), (V10, [(6.95, 27.6), (6.95, 28.3), (7.7, 29.05)])]
