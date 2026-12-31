# DSP-Karte mit FIR: ein TMS320C6747 mit 32-Bit-SDRAM ersetzt die beiden TAS3108 von forge_x_core_v30.
# Einzige Quelle für Schaltplan und Platine. symbol "Device:R" = KiCad-Bibliothek, "FIR:<Name>" = erzeugtes Kastensymbol.
from itertools import permutations
PROJ = 'forge_x_core_fir'
GND, V33, VIO, V12 = 'GND', '3V3', '3V3.IO', '1V2'
C0402, C0603, C0805 = 'Capacitor_SMD:C_0402_1005Metric', 'Capacitor_SMD:C_0603_1608Metric', 'Capacitor_SMD:C_0805_2012Metric'
R0402, R0603 = 'Resistor_SMD:R_0402_1005Metric', 'Resistor_SMD:R_0603_1608Metric'


# ---- Anschlüsse des TMS320C6747 im Gehäuse ZKB (Datenblatt SPRS377F), bei Mehrfachbelegung der erste Name
BALLS = """
A1:VSS A2:VSS A3:USB1_DP A4:AHCLKR0 A5:AXR0[11] A6:AXR0[7] A7:AXR0[3] A8:EMB_RAS A9:EMB_A[10] A10:EMB_A[3] A11:EMB_A[7] A12:EMB_WE_DQM[3] A13:EMB_D[24] A14:EMB_D[26]
A15:VSS A16:VSS B1:RSV2 B2:VSS B3:USB1_DM B4:ACLKR0 B5:AHCLKX0 B6:AXR0[8] B7:AXR0[4] B8:AXR0[0] B9:EMB_BA[1] B10:EMB_A[2] B11:EMB_A[6] B12:EMB_A[11] B13:EMB_WE_DQM[2]
B14:EMB_D[25] B15:EMB_A[12] B16:DVDD C1:USB1_VDDA33 C2:USB1_VDDA18 C3:USB0_VDDA12 C4:AFSR0 C5:ACLKX0 C6:UART1_RXD C7:AXR0[5] C8:AXR0[1] C9:EMB_BA[0] C10:EMB_A[1]
C11:EMB_A[5] C12:EMB_A[9] C13:EMB_SDCKE C14:EMB_CLK C15:EMB_WE_DQM[1] C16:EMB_D[8] D1:PLL0_VDDA D2:USB0_ID D3:USB0_VBUS D4:AMUTE1 D5:AFSX0 D6:UART1_TXD D7:AXR0[6]
D8:AXR0[2] D9:EMB_CS[0] D10:EMB_A[0] D11:EMB_A[4] D12:EMB_A[8] D13:EMB_D[9] D14:EMB_D[10] D15:EMB_D[11] D16:EMB_D[12] E1:PLL0_VSSA E2:OSCVSS E3:USB0_VDDA18
E4:USB0_DRVVBUS E5:DVDD E6:VSS E7:VSS E8:DVDD E9:DVDD E10:VSS E11:VSS E12:DVDD E13:EMB_D[13] E14:EMB_D[27] E15:EMB_D[28] E16:EMB_D[14] F1:OSCOUT F2:OSCIN F3:NC F4:USB0_DP
F5:DVDD F6:CVDD F7:RSV1 F8:VSS F9:VSS F10:VSS F11:DVDD F12:DVDD F13:EMB_D[15] F14:EMB_D[29] F15:EMB_D[30] F16:EMB_D[0] G1:RTC_CVDD G2:RTC_VSS G3:~{RESET} G4:USB0_DM
G5:DVDD G6:CVDD G7:CVDD G8:VSS G9:VSS G10:CVDD G11:CVDD G12:DVDD G13:EMB_D[1] G14:EMB_D[31] G15:EMB_D[16] G16:EMB_D[2] H1:RTC_XI H2:RTC_XO H3:TCK H4:NC H5:USB0_VDDA33
H6:RVDD H7:CVDD H8:VSS H9:VSS H10:CVDD H11:CVDD H12:RVDD H13:EMB_D[3] H14:EMB_D[17] H15:EMB_D[18] H16:EMB_D[4] J1:TMS J2:TDI J3:TDO J4:TRST J5:EMU[0] J6:CVDD J7:CVDD
J8:VSS J9:VSS J10:CVDD J11:CVDD J12:CVDD J13:EMB_D[5] J14:EMB_D[19] J15:EMB_D[6] J16:EMB_D[7] K1:RTCK K2:AHCLKX1 K3:ACLKX1 K4:AFSX1 K5:DVDD K6:CVDD K7:CVDD K8:VSS K9:VSS
K10:CVDD K11:CVDD K12:DVDD K13:EMB_D[20] K14:EMB_WE_DQM[0] K15:EMB_WE K16:EMB_D[21] L1:AHCLKR1 L2:ACLKR1 L3:AFSR1 L4:AMUTE0 L5:DVDD L6:CVDD L7:VSS L8:VSS L9:VSS L10:VSS
L11:DVDD L12:DVDD L13:EMB_CAS L14:EMB_D[22] L15:EMB_D[23] L16:EMA_CAS M1:AXR1[9] M2:AXR1[8] M3:AXR1[7] M4:AXR1[6] M5:DVDD M6:VSS M7:VSS M8:DVDD M9:DVDD M10:VSS M11:VSS
M12:DVDD M13:EMA_WE M14:EMA_WE_DQM[0] M15:EMA_D[7] M16:EMA_D[15] N1:AXR1[5] N2:AXR1[4] N3:AXR1[10] N4:SPI0_SCS[0] N5:SPI1_SIMO[0] N6:EMA_WAIT[0] N7:EMA_RAS N8:EMA_A[10]
N9:EMA_A[3] N10:EMA_A[7] N11:EMA_A[12] N12:EMA_D[8] N13:EMA_D[6] N14:EMA_D[14] N15:EMA_D[5] N16:EMA_D[13] P1:AXR1[3] P2:AXR1[2] P3:UART0_TXD P4:SPI1_SCS[0]
P5:SPI1_SOMI[0] P6:SPI0_SIMO[0] P7:EMA_CS[2] P8:EMA_BA[1] P9:EMA_A[2] P10:EMA_A[6] P11:EMA_A[11] P12:EMA_WE_DQM[1] P13:EMA_D[4] P14:EMA_D[12] P15:EMA_D[3] P16:EMA_D[11]
R1:DVDD R2:AXR1[1] R3:UART0_RXD R4:SPI1_ENA R5:SPI0_ENA R6:SPI0_SOMI[0] R7:EMA_OE R8:EMA_BA[0] R9:EMA_A[1] R10:EMA_A[5] R11:EMA_A[9] R12:EMA_CLK R13:EMA_D[2]
R14:EMA_D[10] R15:EMA_D[1] R16:DVDD T1:VSS T2:VSS T3:AXR1[0] T4:AXR1[11] T5:SPI0_CLK T6:SPI1_CLK T7:EMA_CS[3] T8:EMA_CS[0] T9:EMA_A[0] T10:EMA_A[4] T11:EMA_A[8]
T12:EMA_SDCKE T13:EMA_D[0] T14:EMA_D[9] T15:VSS T16:VSS
"""
BALL = dict(b.split(':', 1) for b in BALLS.split()); ROWS = 'ABCDEFGHJKLMNPRT'
assert list(BALL) == [r + str(c) for r in ROWS for c in range(1, 17)]
SUPPLY = {'CVDD': V12, 'RVDD': V12, 'DVDD': VIO, 'VSS': GND}
# ---- SDRAM 32 Bit im TFBGA-90 8 x 13 mm, Belegung gleich bei ISSI IS42S32x00, Alliance AS4CxM32S und Winbond W98xxG2 (Spalten 1 2 3 7 8 9)
_sd = """A DQ26 DQ24 VSS VDD DQ23 DQ21|B DQ28 VDDQ VSSQ VDDQ VSSQ DQ19|C VSSQ DQ27 DQ25 DQ22 DQ20 VDDQ|D VSSQ DQ29 DQ30 DQ17 DQ18 VDDQ|E VDDQ DQ31 NC NC DQ16 VSSQ|F VSS DQM3 A3 A2 DQM2 VDD|G A4 A5 A6 A10 A0 A1
H A7 A8 NC NC BA1 A11|J CLK CKE A9 BA0 ~{CS} ~{RAS}|K DQM1 NC NC ~{CAS} ~{WE} DQM0|L VDDQ DQ8 VSS VDD DQ7 VSSQ|M VSSQ DQ10 DQ9 DQ6 DQ5 VDDQ|N VSSQ DQ12 DQ14 DQ1 DQ3 VDDQ|P DQ11 VDDQ VSSQ VDDQ VSSQ DQ4|R DQ13 DQ15 VSS VDD DQ0 DQ2"""
SD = {l.split()[0] + c: n for l in _sd.replace('\n', '|').split('|') for c, n in zip('123789', l.split()[1:])}
def _t(n): return 'power_in' if n in SUPPLY or n.startswith(('VDD', 'VSS')) or n in ('PLL0_VDDA', 'PLL0_VSSA', 'RTC_CVDD', 'RTC_VSS', 'OSCVSS') else 'no_connect' if n == 'NC' else 'passive' if n == 'RTC_XI' else 'bidirectional'
def _sides(d):
    """Signale links, Versorgung rechts, gleiche Namen durchnummeriert"""
    n = {}; sig, sup = [], []
    for b, s in d.items():
        n[s] = n.get(s, 0) + 1; (sup if _t(s) in ('power_in', 'no_connect') else sig).append((b, s if list(d.values()).count(s) == 1 else '%s.%d' % (s, n[s]), _t(s)))
    k = (len(sig) + len(sup) + 1) // 2; a = sig + sorted(sup, key=lambda p: p[1].split('.')[0]); return a[:k], a[k:]
SYMBOLS = {
    'TMS320C6747': (*_sides(BALL), 'TI TMS320C6747, Gleitkomma-DSP C674x, BGA-256 17 x 17 mm'),
    'SDRAM-X32-BGA90': (*_sides(SD), 'SDRAM 32 Bit breit, 3,3 V, TFBGA-90 8 x 13 mm'),
    'TPS62A02A': ([('3', 'VIN', 'power_in'), ('4', 'EN', 'input'), ('1', 'GND', 'power_in')], [('2', 'SW', 'power_out'), ('5', 'FB', 'input'), ('6', 'PG', 'open_collector')], 'TI TPS62A02A, Abwärtswandler 2 A, 2,4 MHz, SOT-563'),
    'TPS22918': ([('1', 'VIN', 'power_in'), ('3', 'ON', 'input'), ('2', 'GND', 'power_in')], [('6', 'VOUT', 'power_out'), ('5', 'QOD', 'passive'), ('4', 'CT', 'passive')], 'TI TPS22918, Lastschalter 2 A, SOT-23-6'),
    'TPS3808G01': ([('6', 'VDD', 'power_in'), ('5', 'SENSE', 'input'), ('3', '~{MR}', 'input'), ('4', 'CT', 'passive'), ('2', 'GND', 'power_in')], [('1', '~{RESET}', 'open_collector')], 'TI TPS3808G01, Spannungswächter, SOT-23-6'),
    '24LC512': ([('1', 'A0', 'input'), ('2', 'A1', 'input'), ('3', 'A2', 'input'), ('7', 'WP', 'input'), ('6', 'SCL', 'input'), ('5', 'SDA', 'bidirectional')], [('8', 'VCC', 'power_in'), ('4', 'GND', 'power_in')], 'EEPROM 64 KByte, TSSOP-8'),
    'W25Q32JV': ([('1', '~{CS}', 'input'), ('6', 'CLK', 'input'), ('5', 'DI/IO0', 'bidirectional'), ('2', 'DO/IO1', 'bidirectional'), ('3', 'WP/IO2', 'bidirectional'), ('7', 'HOLD/IO3', 'bidirectional')], [('8', 'VCC', 'power_in'), ('4', 'GND', 'power_in')], 'SPI-Flash 4 MByte, SOIC-8'),
    'STL20': ([(str(i), n, 'passive') for i, n in enumerate(['1', '2', '3', '4', 'SCL', 'SDA', '7', '8', '9', '10', '11', '~{RST}', 'MCLK', 'BCLK', 'BCLK.2', 'LRCLK', 'IN.1', 'IN.2', 'IN.3', 'IN.4'], 1)], [], 'Stiftleiste 1x20, 2,0 mm'),
    'STL4': ([(str(i), 'OUT.%d' % i, 'passive') for i in (1, 2, 3, 4)], [], 'Stiftleiste 1x04, 2,0 mm'),
    'STL6': ([(str(i), n, 'passive') for i, n in enumerate(['1', '2', 'GND', 'GND', '3V3', '3V3'], 1)], [], 'Stiftleiste 2x03, 2,0 mm'),
    'JTAG20': ([(str(i), n, 'passive') for i, n in enumerate(['TMS', '~{TRST}', 'TDI', 'TDIS', 'VTREF', '', 'TDO', 'GND', 'RTCK', 'GND', 'TCK', 'GND', 'EMU0', 'EMU1', '~{RESET}', 'GND', 'EMU2', 'EMU3', 'EMU4', 'GND'], 1) if n], [], 'TI-Debug-Stecker cTI-20, 2x10, 1,27 x 2,54 mm'),
}
P = []
def part(ref, sym, val, fp, mpn='', at=None, **pins):
    P.append(dict(ref=ref, sym=sym, val=val, fp=fp, mpn=mpn, at=at, pins={k.lstrip('_'): v for k, v in pins.items()}))
def R(ref, val, a, b, at, fp=R0402, mpn=''): part(ref, 'Device:R', val, fp, mpn, at, _1=a, _2=b)
def C(ref, val, a, b, at, fp=C0402, mpn=''): part(ref, 'Device:C', val, fp, mpn or {'100nF': 'GRM155R71C104KA88D', '1uF': 'GRM188R71C105KA12D', '10uF': 'GRM188R61A106KE69D', '22uF': 'GRM21BR61A226ME51L', '10nF': 'GRM155R71C103KA01D', '12pF': 'GRM1555C1H120JA01D'}.get(val, ''), at, _1=a, _2=b)
SCL, SDA = 'SCL.PIPE.2', 'SDA.PIPE.2'
CX, CY = 19.5, 29.5      # Mitte des DSP, um 180 Grad gedreht: Ballreihe A unten, Spalte 16 links
SX, SY, SR = 4.9, 31.5, 180      # Mitte des SDRAM und Drehung
def ball(b): return round(CX - (int(b[1:]) - 8.5), 3), round(CY - (ROWS.index(b[0]) - 7.5), 3)
def sball(b):
    x, y = (int(b[1:]) - 5) * .8, ('ABCDEFGHJKLMNPR'.index(b[0]) - 7) * .8; s = 1 if SR == 0 else -1; return SX + s * x, SY + s * y
def under(p, q):
    """Kondensator auf der Unterseite, Anschluss 1 unter Ball p, Anschluss 2 unter dem Nachbarball q"""
    (a, b), (c, d) = ball(p), ball(q); return (a + c) / 2, (b + d) / 2, {(1, 0): 180, (0, -1): 270, (-1, 0): 0, (0, 1): 90}[round(a - c), round(b - d)], 'B'

# ==== DSP und SDRAM
_dsp = {b: SUPPLY[n] for b, n in BALL.items() if n in SUPPLY}
_dsp |= {'D1': 'PLL.VDD', 'E1': 'PLL.GND', 'G1': V12, 'G2': GND, 'H1': GND, 'F2': 'XI', 'F1': 'XO', 'E2': 'OSC.GND', 'C3': 'USB.CAP', 'G3': 'DSP.RST',
         'J1': 'TMS', 'J2': 'TDI', 'J3': 'TDO', 'J4': 'TRST', 'H3': 'TCK', 'J5': 'EMU0', 'K1': 'RTCK', 'P3': SCL, 'R3': SDA, 'P5': SCL, 'N5': SDA,
         'T5': 'FL.CLK', 'R6': 'FL.MISO', 'P6': 'FL.MOSI', 'N4': 'FL.CS', 'C6': 'UART.RX', 'D6': 'UART.TX', 'D4': 'LED',
         'C5': 'BCLK', 'B4': 'BCLK', 'D5': 'LRCLK', 'C4': 'LRCLK', 'A5': 'DSP.IN.1', 'A6': 'DSP.IN.2', 'A7': 'DSP.IN.3', 'B6': 'DSP.IN.4', 'B7': 'OUT.1', 'C7': 'OUT.2', 'B8': 'OUT.3', 'C8': 'OUT.4'}
_sdn = {b: {'VDD': VIO, 'VDDQ': VIO, 'VSS': GND, 'VSSQ': GND}[n] for b, n in SD.items() if n[:3] in ('VDD', 'VSS')}
_find = {n: b for b, n in BALL.items()}; _sf = {n: b for b, n in SD.items()}
for s, d in [('A%d' % i, 'EMB_A[%d]' % i) for i in range(12)] + [('BA0', 'EMB_BA[0]'), ('BA1', 'EMB_BA[1]'), ('CKE', 'EMB_SDCKE'), ('~{CS}', 'EMB_CS[0]'), ('~{RAS}', 'EMB_RAS'), ('~{CAS}', 'EMB_CAS'), ('~{WE}', 'EMB_WE')]:
    _sdn[_sf[s]] = _dsp[_find[d]] = 'SD.' + s.strip('~{}')
_dsp['C14'] = 'SD.CLK.R'; _sdn['J1'] = 'SD.CLK'
# Bytes und Bits innerhalb eines Bytes dürfen am SDRAM vertauscht werden: kürzeste, damit kreuzungsfreie Zuordnung
def _len(a, b): (x, y), (u, v) = ball(a), sball(b); return ((x - u) ** 2 + (y - v) ** 2) ** .5
def _match(i, j):
    m = list(range(8)); a = [_find['EMB_D[%d]' % (8 * i + k)] for k in range(8)]; b = [_sf['DQ%d' % (8 * j + k)] for k in range(8)]; c = [[_len(p, q) for q in b] for p in a]; go = True
    while go:
        go = False
        for p in range(8):
            for q in range(p):
                if c[p][m[q]] + c[q][m[p]] < c[p][m[p]] + c[q][m[q]] - 1e-6: m[p], m[q] = m[q], m[p]; go = True
    return sum(c[k][m[k]] for k in range(8)) + _len(_find['EMB_WE_DQM[%d]' % i], _sf['DQM%d' % j]), m
_mm = {(i, j): _match(i, j) for i in range(4) for j in range(4)}
LANES = min(permutations(range(4)), key=lambda p: sum(_mm[i, p[i]][0] for i in range(4)))
for i, j in enumerate(LANES):
    _dsp[_find['EMB_WE_DQM[%d]' % i]] = _sdn[_sf['DQM%d' % j]] = 'SD.DQM%d' % i
    for k, l in enumerate(_mm[i, j][1]): _dsp[_find['EMB_D[%d]' % (8 * i + k)]] = _sdn[_sf['DQ%d' % (8 * j + l)]] = 'SD.D%d' % (8 * i + k)
part('U1', 'FIR:TMS320C6747', 'TMS320C6747', PROJ + ':BGA-256_17x17mm_P1.0mm_Pad0.4mm', 'TMS320C6747DZKBT3', (CX, CY, 180, 'F'), **{'_' + k: v for k, v in _dsp.items()})
part('U9', 'FIR:SDRAM-X32-BGA90', 'SDRAM 2Mx32', PROJ + ':BGA-90_8x13mm_P0.8mm_Pad0.34mm', 'AS4C2M32S-6BIN', (SX, SY, SR, 'F'), **{'_' + k: v for k, v in _sdn.items()})
R('R20', '22R', 'SD.CLK.R', 'SD.CLK', (9.95, 35.6, 90, 'F'))
n = 1
for net_, l in ((V12, ('G7 G8', 'G10 G9', 'J7 J8', 'J10 J9', 'L6 L7')), (VIO, ('E5 E6', 'E8 E7', 'E9 E10', 'E12 E11', 'M5 M6', 'M8 M7', 'M9 M10', 'M12 M11', 'B16 A16', 'R1 T1', 'R16 T16'))):
    for pq in l: C('C%d' % n, '100nF', net_, GND, under(*pq.split())); n += 1
for y in range(7): C('C%d' % n, '100nF', VIO, GND, (SX, round(SY - 5.7 + 1.9 * y, 2), 90, 'B')); n += 1      # C17 bis C23 unter dem SDRAM
C('C24', '10uF', VIO, GND, (4.9, 23.9, 0, 'B'), C0402, 'GRM155R60J106ME15D'); C('C25', '10uF', V12, GND, (18.0, 19.6, 0, 'B'), C0603); C('C26', '10uF', V12, GND, (21.6, 19.6, 180, 'B'), C0603); C('C27', '10uF', VIO, GND, (14.0, 40.0, 0, 'B'), C0603)
# PLL-Versorgung über zwei Ferrite, Quarz und USB-Kondensator
part('FB1', 'Device:FerriteBead', '60R', 'Inductor_SMD:L_0402_1005Metric', 'BLM15PD600SN1D', (28.95, 37.0, 90, 'F'), _1=V12, _2='PLL.VDD'); part('FB2', 'Device:FerriteBead', '60R', 'Inductor_SMD:L_0402_1005Metric', 'BLM15PD600SN1D', (28.95, 31.0, 90, 'F'), _1='PLL.GND', _2=GND)
C('C28', '100nF', 'PLL.VDD', 'PLL.GND', (28.95, 35.0, 270, 'F')); C('C29', '10nF', 'PLL.VDD', 'PLL.GND', (28.95, 33.0, 270, 'F'))
part('Y1', 'Device:Crystal_GND24', '25 MHz', 'Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm', 'ABM8-25.000MHZ-B2-T', (27.9, 35.6, 90, 'B'), _1='XO', _3='XI', _2='OSC.GND', _4='OSC.GND')
C('C36', '12pF', 'XI', 'OSC.GND', (28.0, 32.95, 0, 'B')); C('C37', '12pF', 'XO', 'OSC.GND', (28.0, 38.2, 180, 'B')); C('C38', '220nF', 'USB.CAP', GND, (24.6, 36.5, 0, 'B'), C0402, 'GRM155R71A224KE01D')
# ==== SPI-Flash, der DSP startet daraus: BOOT[7,2,1,0] = 0101, zwei Pull-ups, der Rest über innere Pull-downs
part('U2', 'FIR:W25Q32JV', 'W25Q32JV', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', 'W25Q32JVSNIQ', (21.5, 12.2, 0, 'F'), _1='FL.CS', _2='FL.MISO', _3='FL.D2', _4=GND, _5='FL.MOSI', _6='FL.CLK', _7='FL.D3', _8=VIO)
C('C39', '100nF', VIO, GND, (25.8, 10.6, 270, 'F')); R('R1', '10K', VIO, 'FL.CS', (17.3, 11.2, 270, 'F')); R('R2', '10K', VIO, 'FL.D3', (25.8, 13.2, 90, 'F')); R('R3', '10K', VIO, 'FL.D2', (17.3, 13.6, 270, 'F'))
R('R15', '2K2', VIO, 'FL.CLK', (24.6, 20.2, 0, 'F')); R('R16', '2K2', VIO, 'FL.MISO', (20.4, 20.2, 0, 'F'))
# ==== Stiftleisten zum Mainboard, Plätze und Belegung wie forge_x_core_v30
part('X1', 'FIR:STL20', '1x20', PROJ + ':STL-1x20', '', (30.717, 21.48, 0, 'F'), _5=SCL, _6=SDA, _12='RST.2.DEVICES', _14='BCLK', _16='LRCLK', _17='DSP.IN.1', _18='DSP.IN.2', _19='DSP.IN.3', _20='DSP.IN.4', **{'_%d' % i: '' for i in (1, 2, 3, 4, 7, 8, 9, 10, 11, 13, 15)})
part('X2', 'FIR:STL4', '1x04', PROJ + ':STL-1x04', '', (33.257, 37.482, 0, 'F'), _1='DSP.X.OUT.1', _2='DSP.X.OUT.2', _3='DSP.X.OUT.3', _4='DSP.X.OUT.4')
part('X4', 'FIR:STL6', '2x03', PROJ + ':STL-2x03', '', (3.92, 21.421, 270, 'F'), _1='', _2='', _3=GND, _4=GND, _5=V33, _6=V33)
for i in (1, 2, 3, 4): R('R%d' % (3 + i), '47R', 'OUT.%d' % i, 'DSP.X.OUT.%d' % i, (27.2, 38.2 + i, 0, 'F'))
R('R8', '1K', VIO, SCL, (28.7, 11.2, 90, 'F')); R('R9', '1K', VIO, SDA, (27.5, 11.2, 90, 'F'))
# ==== EEPROMs: die Firmware sucht und beschreibt sie, solange der DSP noch im Reset steht. Der DSP lädt nicht daraus.
for r, c, a0, x in (('U3', 'C40', GND, 25.2), ('U4', 'C41', V33, 17.4)):
    part(r, 'FIR:24LC512', '24LC512', 'Package_SO:TSSOP-8_4.4x3mm_P0.65mm', '24LC512-I/ST', (x, 5.5, 0, 'F'), _1=a0, _2=GND, _3=GND, _4=GND, _5=SDA, _6=SCL, _7=GND, _8=V33); C(c, '100nF', V33, GND, (x + .9, 2.1, 180, 'F'))
# ==== Versorgung: 1V2 Kern zuerst, 3V3.IO erst wenn der Wandler "Spannung gut" meldet
part('U5', 'FIR:TPS62A02A', 'TPS62A02A', 'Package_TO_SOT_SMD:SOT-563', 'TPS62A02ADRLR', (4.0, 8.1, 270, 'F'), _1=GND, _2='SW', _3=V33, _4=V33, _5='FB', _6='PG')
part('L1', 'Device:L', '1uH', 'Inductor_SMD:L_1008_2520Metric', 'DFE252012P-1R0M=P2', (4.85, 5.5, 0, 'F'), _1='SW', _2=V12)
C('C42', '10uF', V33, GND, (1.7, 7.4, 90, 'F'), C0805, 'GRM21BR61E106KA73L'); C('C43', '22uF', V12, GND, (7.95, 6.0, 270, 'F'), C0805); C('C44', '22uF', V12, GND, (7.95, 10.0, 270, 'F'), C0805)
R('R10', '100K 1%', V12, 'FB', (5.4, 10.3, 180, 'F')); R('R11', '100K 1%', 'FB', GND, (3.3, 10.3, 180, 'F')); R('R14', '100K', V33, 'PG', (5.6, 12.1, 0, 'F'))      # 0,6 V x (1 + 100/100) = 1,20 V
part('U7', 'FIR:TPS22918', 'TPS22918', 'Package_TO_SOT_SMD:SOT-23-6', 'TPS22918DBVR', (4.4, 14.6, 0, 'F'), _1=V33, _2=GND, _3='PG', _4='SW.CT', _5=VIO, _6=VIO)
C('C45', '1uF', V33, GND, (2.9, 12.1, 0, 'F'), C0603); C('C46', '10uF', VIO, GND, (7.6, 14.3, 270, 'F'), C0603); C('C47', '1nF', 'SW.CT', GND, (6.6, 16.7, 180, 'F'), C0402, 'GRM1555C1H102JA01D')
# ==== Reset: vom Mainboard (RST.2) oder Kernspannung unter 1,11 V
part('U8', 'FIR:TPS3808G01', 'TPS3808G01', 'Package_TO_SOT_SMD:SOT-23-6', 'TPS3808G01DBVR', (11.7, 11.4, 0, 'F'), _1='DSP.RST', _2=GND, _3='RST.2.DEVICES', _4='', _5='SENSE', _6=V33)
R('R12', '17K4 1%', V12, 'SENSE', (14.8, 12.4, 180, 'F')); R('R13', '10K 1%', 'SENSE', GND, (14.8, 11.2, 0, 'F')); R('R17', '10K', VIO, 'DSP.RST', (11.7, 14.2, 180, 'F')); C('C48', '100nF', V33, GND, (14.8, 10.0, 0, 'F'))      # 0,405 V x (1 + 17,4/10) = 1,11 V
# ==== Entwicklung
part('X5', 'FIR:JTAG20', 'JTAG', PROJ + ':CTI-20_2x10_P1.27x2.54mm', '', (13.4, 18.2, 0, 'F'), _1='TMS', _2='TRST', _3='TDI', _4=GND, _5=VIO, _7='TDO', _8=GND, _9='RTCK', _10=GND, _11='TCK', _12=GND, _13='EMU0', _14='', _15='DSP.RST', _16=GND, _17='', _18='', _19='', _20=GND)
R('R18', '4K7', 'TRST', GND, (28.2, 17.6, 270, 'F')); R('R21', '4K7', VIO, 'EMU0', (27.1, 17.6, 270, 'F'))
part('D1', 'Device:LED', 'grün', 'LED_SMD:LED_0603_1608Metric', '150060VS75000', (22.6, 41.2, 0, 'F'), _1=GND, _2='LED.A'); R('R19', '1K', 'LED', 'LED.A', (22.6, 39.7, 180, 'F'))
for r, net_, x in (('TP1', 'UART.TX', 17.6), ('TP2', 'UART.RX', 19.6), ('TP3', GND, 15.6)): part(r, 'Connector:TestPoint', net_, 'TestPoint:TestPoint_Pad_D1.0mm', '', (x, 40.6, 0, 'F'), _1=net_)

OUTLINE = [(0, 0), (32.173, 0), (32.173, 33.062), (34.629, 33.062), (34.629, 41.741), (33.528, 42.884), (0, 42.884)]
_all = [(-.5, -.5), (35.2, -.5), (35.2, 43.4), (-.5, 43.4)]
LAYERS = 6
# Kupferflächen (Netz, Lage, Rang, Vieleck)
_v12 = [(5.5, 3.0), (11.5, 3.0), (11.5, 12.0), (12.6, 14.0), (12.6, 19.5), (22.6, 19.5), (22.6, 32.6), (17.6, 32.6), (17.6, 31.5), (16.4, 31.4), (15.9, 30.4), (15.9, 28.6), (16.4, 28.4), (16.4, 27.6), (17.6, 27.4), (17.6, 26.5), (20.4, 26.5), (20.4, 21.2), (9.4, 21.2), (9.4, 12.2), (5.5, 11.0)]
_up = lambda poly, d: [(x, round(y + d, 2)) for x, y in poly]
ZONES = [(GND, 'In1_Cu', 0, _all), (VIO, 'In2_Cu', 0, _all), (GND, 'F_Cu', 0, _all), (GND, 'B_Cu', 0, _all), (V12, 'In2_Cu', 3, _v12)] + ([(GND, 'In4_Cu', 0, _all)] if LAYERS == 6 else []) + [
         (V12, 'F_Cu', 4, _up([(5.3, 23.45), (7.2, 23.45), (7.2, 24.0), (9.1, 24.0), (9.1, 25.9), (7.5, 25.9), (7.5, 29.7), (6.4, 29.7), (6.4, 27.0), (5.3, 27.0)], -20)), ('SW', 'F_Cu', 4, _up([(3.2, 24.2), (4.7, 24.2), (4.7, 26.8), (3.2, 26.8)], -20)),
         (V33, 'F_Cu', 4, [(.5, 5.9), (3.0, 5.9), (3.0, 7.3), (3.6, 7.3), (3.6, 7.9), (2.6, 8.3), (2.6, 8.8), (1.3, 8.8), (1.3, 11.4), (2.6, 11.4), (2.6, 12.9), (3.9, 13.2), (3.9, 14.0), (2.4, 14.2), (2.4, 19.0), (3.0, 19.0), (3.0, 22.8), (.5, 22.8)])]
WIDTH = {n: .2 for n in (GND, V12, V33, VIO, 'SW', 'PLL.VDD', 'PLL.GND')}      # breiter passt nicht zwischen die Bälle, die großen Ströme laufen über Flächen
# feste Vias: Kernspannung von der Drossel in die Versorgungslage, Masse am Wandler, 3V3.IO hinter dem Lastschalter
VIAS = [(V12, 6.75, 3.75), (V12, 6.75, 4.4), (V12, 6.95, 7.6), (V12, 6.95, 8.3), (GND, 1.7, 9.4), (GND, 2.4, 9.4), (GND, 7.6, 12.1), (GND, 8.4, 12.1), (VIO, 6.55, 13.25), (VIO, 6.9, 12.8)]
# Stege zu diesen Vias (Lage F, Breite 0,4 mm)
STUBS = [(V12, _up([(5.9, 25.0), (6.75, 24.4), (6.75, 23.75), (6.75, 24.4), (7.7, 25.05)], -20)), (V12, _up([(6.95, 27.6), (6.95, 28.3), (7.7, 29.05)], -20)), (VIO, [(5.6, 13.65), (6.55, 13.25), (6.9, 12.8), (6.55, 13.25), (7.6, 13.5)])]
# Zeichen auf dem Bestückungsdruck, aus dem GitHub-Profilbild von psych0d0g nachgezeichnet (Einheit: Bildpunkte, 300 breit)
LOGO = [[(-45.2,-33.0),(-51.2,-30.0),(-55.5,-24.8),(-57.5,-19.8),(-57.5,-12.5),(-54.5,-5.5),(-48.2,-0.2),(-45.2,0.8),(-36.0,0.8),(-30.0,-2.2),(-25.8,-6.5),(-23.8,-11.5),(-23.8,-20.8),(-25.8,-25.8),(-30.0,-30.0),(-36.0,-33.0)],[(24.8,-36.0),(18.5,-29.5),(20.0,-29.2),(26.5,-22.8),(31.5,-15.5),(18.5,-2.5),(24.8,3.8),(26.0,3.8),(37.2,-6.5),(38.8,-9.2),(40.0,-9.2),(48.8,0.8),(54.0,3.8),(59.2,-1.5),(59.2,-2.8),(46.2,-15.5),(46.2,-16.8),(59.2,-29.5),(59.2,-30.8),(54.0,-36.0),(52.8,-36.0),(40.0,-23.0),(38.8,-23.0),(26.0,-36.0)],[(-149.5,-24.8),(-147.5,-21.5),(-105.5,22.2),(-105.5,23.5),(-100.5,27.2),(-100.5,28.5),(-89.5,39.2),(-89.5,40.5),(-84.5,44.2),(-84.5,45.5),(-73.5,56.2),(-73.5,57.5),(-68.5,61.2),(-68.5,62.5),(-58.5,72.2),(-58.5,73.5),(-52.5,78.2),(-52.5,79.5),(-36.5,95.2),(-36.5,96.5),(-0.2,134.8),(16.2,118.5),(16.2,117.2),(32.2,101.5),(32.2,100.2),(47.2,85.5),(47.2,84.2),(61.2,70.5),(61.2,69.2),(65.2,66.5),(65.2,65.2),(75.2,55.5),(75.2,54.2),(80.2,50.5),(80.2,49.2),(90.2,39.5),(90.2,38.2),(110.8,16.8),(112.2,16.5),(112.2,15.2),(122.2,5.5),(122.2,4.2),(127.2,0.5),(127.2,-0.8),(138.2,-11.5),(138.2,-12.8),(142.0,-15.2),(150.2,-24.5),(132.8,-23.0),(127.0,-21.0),(119.8,-21.0),(119.0,-20.0),(112.8,-20.0),(112.0,-19.0),(104.2,-19.5),(110.2,-31.5),(110.2,-33.8),(112.2,-35.5),(112.2,-37.8),(116.2,-44.5),(121.2,-58.8),(125.2,-65.5),(125.2,-67.8),(127.2,-69.5),(127.2,-71.8),(132.0,-82.0),(126.0,-79.0),(123.8,-79.0),(122.0,-77.0),(112.0,-72.0),(109.8,-72.0),(106.0,-69.0),(94.8,-64.0),(86.5,-39.8),(86.5,-36.5),(72.5,3.5),(96.5,4.5),(83.0,15.0),(72.8,21.0),(66.0,27.0),(62.8,28.0),(60.0,31.0),(55.8,33.0),(53.0,36.0),(48.8,38.0),(46.0,41.0),(25.8,54.0),(22.0,58.0),(11.8,64.0),(-0.2,73.0),(-7.0,67.0),(-13.2,64.0),(-27.0,53.0),(-37.2,47.0),(-40.0,44.0),(-43.2,43.0),(-47.0,39.0),(-67.2,26.0),(-71.0,22.0),(-81.2,16.0),(-84.0,13.0),(-96.8,4.5),(-72.8,3.5),(-95.0,-64.0),(-131.2,-82.0),(-129.5,-75.5),(-126.5,-70.8),(-123.5,-61.5),(-118.5,-52.8),(-118.5,-50.5),(-114.5,-43.8),(-112.5,-36.5),(-104.5,-19.5),(-111.2,-19.0),(-112.0,-20.0),(-126.2,-21.0),(-132.0,-23.0)],[(-125.5,-116.8),(-20.2,-47.2),(-20.8,-51.8),(-22.8,-54.5),(-26.8,-66.8),(-28.8,-68.5),(-28.8,-70.8),(-34.8,-83.5),(-34.2,-85.2),(-1.2,-66.2),(1.0,-66.2),(7.0,-69.2),(8.8,-71.2),(35.0,-85.2),(30.5,-72.5),(28.5,-69.8),(28.5,-67.5),(26.5,-64.8),(26.5,-62.5),(19.5,-47.8),(21.0,-47.2),(32.8,-56.2),(47.0,-64.2),(55.8,-71.2),(65.0,-76.2),(69.8,-80.2),(73.0,-81.2),(78.8,-86.2),(91.0,-93.2),(95.8,-97.2),(99.0,-98.2),(101.8,-101.2),(113.8,-109.2),(117.0,-110.2),(125.2,-116.5),(122.8,-117.0),(111.0,-113.0),(107.8,-113.0),(107.0,-112.0),(103.8,-112.0),(103.0,-111.0),(99.8,-111.0),(99.0,-110.0),(95.8,-110.0),(95.0,-109.0),(91.8,-109.0),(91.0,-108.0),(87.8,-108.0),(87.0,-107.0),(65.8,-102.0),(65.2,-104.8),(67.2,-107.5),(69.2,-116.8),(71.2,-119.5),(71.2,-122.8),(73.2,-125.5),(75.0,-133.0),(72.8,-133.0),(59.0,-126.0),(46.8,-122.0),(26.0,-112.0),(23.8,-112.0),(1.0,-102.0),(-1.2,-102.0),(-6.0,-105.0),(-18.2,-109.0),(-23.0,-112.0),(-28.2,-113.0),(-30.0,-115.0),(-32.2,-115.0),(-49.0,-123.0),(-61.2,-127.0),(-73.0,-133.0),(-75.5,-132.5),(-65.5,-105.8),(-66.0,-102.0),(-87.2,-107.0),(-88.0,-108.0),(-91.2,-108.0),(-92.0,-109.0),(-95.2,-109.0),(-96.0,-110.0),(-99.2,-110.0),(-100.0,-111.0),(-103.2,-111.0),(-104.0,-112.0),(-107.2,-112.0),(-108.0,-113.0),(-111.2,-113.0),(-118.0,-116.0)]]
