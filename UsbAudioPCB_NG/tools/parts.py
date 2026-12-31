# Netlist of the Forge DSP USB audio / COM board, rebuilt from the Eagle exports of the original
# (pcbs/usb/com_audio/V40i, USB_AUDIO-SCHEMA1..3.png, Mark Duprau, CC BY-NC-SA 4.0).
# One entry per part: ref, symbol, value, footprint, LCSC, side, {pin: net}.
# symbol "Device:R" etc. = KiCad library; "UA:<name>" = generated box symbol (see SYMBOLS).
# Deviations from the original are marked "PORT:".

# Two galvanically separated sides (hardware#18):
#   mainboard side: GND, +3V3 (X101 pin 11): X101, X104, X106, X107, microSD, button, clock select
#   USB side: GNDU, +3V3U made from the VBUS of the USB host: both USB sockets, hub, CP2102N, XMOS, QSPI flash
# Only IC103, IC104, IC117 (and the EMC parts C117/R128) touch both sides.
GND, V33, GNDU, V33U, X10, X50 = 'GND', '+3V3', 'GNDU', '+3V3U', 'XMOS.1V0', 'XMOS.5V0'
X33 = V33U

R0603 = 'Resistor_SMD:R_0603_1608Metric'
R0402 = 'Resistor_SMD:R_0402_1005Metric'
C0402 = 'Capacitor_SMD:C_0402_1005Metric'
C0603 = 'Capacitor_SMD:C_0603_1608Metric'
C0805 = 'Capacitor_SMD:C_0805_2012Metric'
ISO = 'Package_SO:SSOP-16_3.9x4.9mm_P0.635mm'

# generated symbols: name -> (left pins, right pins) as [(number, name, type)], description
SYMBOLS = {
    'XU208-128-TQ64': (
        [('22', 'USB.VDD.33', 'power_in'), ('3', 'VDD.IO.1', 'power_in'), ('13', 'VDD.IO.2', 'power_in'),
         ('34', 'VDD.IO.3', 'power_in'), ('44', 'VDD.IO.4', 'power_in'), ('55', 'VDD.IO.5', 'power_in'),
         ('27', 'USB.VDD', 'power_in'), ('9', 'VDD.1', 'power_in'), ('10', 'VDD.2', 'power_in'),
         ('20', 'VDD.3', 'power_in'), ('31', 'VDD.4', 'power_in'), ('39', 'VDD.5', 'power_in'),
         ('40', 'VDD.6', 'power_in'), ('41', 'VDD.7', 'power_in'), ('52', 'VDD.8', 'power_in'),
         ('56', 'VDD.9', 'power_in'), ('59', 'VDD.10', 'power_in'), ('53', 'PLL.VDD', 'power_in'),
         ('54', 'PLL.GND', 'power_in'), ('58', 'CLK', 'input'), ('57', 'RESET', 'input'),
         ('25', 'USB.DP', 'bidirectional'), ('26', 'USB.DM', 'bidirectional'), ('23', 'USB.VBUS', 'input'),
         ('24', 'USB.RTUNE', 'passive'),
         ('14', 'NC.1', 'no_connect'), ('16', 'NC.2', 'no_connect'), ('21', 'NC.3', 'no_connect'),
         ('30', 'NC.4', 'no_connect'), ('32', 'NC.5', 'no_connect'), ('33', 'NC.6', 'no_connect'),
         ('60', 'NC.7', 'no_connect'), ('61', 'NC.8', 'no_connect'), ('62', 'NC.9', 'no_connect'),
         ('63', 'NC.10', 'no_connect')],
        [('2', 'DOUT/DSD_R', 'output'), ('4', 'BCLK/DSD_CLK', 'output'), ('1', 'LRCK/DSD_L', 'output'),
         ('42', 'SPDIF', 'output'), ('64', 'MCLK', 'input'), ('28', 'SDA', 'bidirectional'),
         ('29', 'SCL', 'bidirectional'), ('43', 'GPI.0', 'input'), ('45', 'GPI.1', 'input'),
         ('47', 'GPI.2', 'input'), ('49', 'GPI.3', 'input'), ('50', 'GPI.4', 'input'), ('51', 'GPI.5', 'input'),
         ('46', 'GPI.6', 'input'), ('48', 'GPI.7', 'input'), ('35', 'GPIO.0/S_AUD_STRM', 'output'),
         ('36', 'GPIO.1/S_USB_HOST', 'output'), ('37', 'GPIO.2/S_DSD_MODE', 'output'),
         ('38', 'GPIO.3/MCLK_SEL', 'output'), ('5', 'GPIO.4/S_DSD_128', 'bidirectional'),
         ('6', 'GPIO.5/S_SP_1', 'bidirectional'), ('7', 'GPIO.6', 'bidirectional'), ('8', 'GPIO.7', 'bidirectional'),
         ('11', 'SPI.CS.N', 'output'), ('12', 'SPI.CLK', 'output'), ('15', 'QSPI.D0/SELF.PWR', 'bidirectional'),
         ('17', 'QSPI.D1/UAC1_SEL', 'bidirectional'), ('18', 'QSPI.D2/384K_EN', 'bidirectional'),
         ('19', 'QSPI.D3/HID_EN', 'bidirectional'), ('65', 'PAD', 'power_in')],
        'XMOS xCORE-200 XU208-128-TQ64, USB 2.0 audio (pin names as in the original schematic)'),
    'CP2102N': (
        [('7', 'VREGIN', 'power_in'), ('8', 'VBUS', 'input'), ('6', 'VDD', 'power_in'), ('4', 'D+', 'bidirectional'),
         ('5', 'D-', 'bidirectional'), ('3', 'GND', 'power_in'), ('29', 'EP', 'power_in')],
        [('9', 'RSTb', 'input'), ('12', 'SUSPEND', 'output'), ('11', '~{SUSPEND}', 'output'), ('2', 'RI', 'input'),
         ('1', 'DCD', 'input'), ('28', 'DTR', 'output'), ('27', 'DSR', 'input'), ('26', 'TXD', 'output'),
         ('25', 'RXD', 'input'), ('24', 'RTS', 'output'), ('23', 'CTS', 'input'), ('10', 'NC', 'no_connect')]
        + [(str(n), f'GPIO/CHR.{n}', 'no_connect') for n in range(13, 23)],
        'Silicon Labs CP2102N-A02-GQFN28 USB to UART bridge (pin compatible with CP2102, AN976)'),
    'USB2422': (
        [('20', 'USBDP_UP', 'bidirectional'), ('19', 'USBDM_UP', 'bidirectional'), ('16', 'VBUS_DET', 'input'),
         ('22', 'XTALIN', 'input'), ('21', 'XTALOUT', 'output'), ('24', 'RBIAS', 'passive'), ('15', 'RESET_N', 'input'),
         ('14', 'SMBCLK/CFG_SEL', 'bidirectional'), ('13', 'SMBDATA/NON_REM1', 'bidirectional'),
         ('17', 'SUSP_IND/NON_REM0', 'bidirectional'), ('6', 'NC', 'no_connect'), ('25', 'VSS', 'power_in')],
        [('3', 'USBDP_DN1', 'bidirectional'), ('2', 'USBDM_DN1', 'bidirectional'), ('5', 'USBDP_DN2', 'bidirectional'),
         ('4', 'USBDM_DN2', 'bidirectional'), ('7', 'PRTPWR1/BC_EN1', 'output'), ('8', 'OCS1_N', 'input'),
         ('11', 'PRTPWR2', 'output'), ('12', 'OCS2_N', 'input'), ('1', 'VDD33.1', 'power_in'), ('9', 'VDD33.2', 'power_in'),
         ('18', 'VDD33.3', 'power_in'), ('10', 'CRFILT', 'passive'), ('23', 'PLLFILT', 'passive')],
        'Microchip USB2422 2-port USB 2.0 hub, SQFN-24 4x4 (strap configuration)'),
    'TS3USB221A': (
        [('8', 'D+', 'bidirectional'), ('7', 'D-', 'bidirectional'), ('9', 'S', 'input'), ('6', '~{OE}', 'input'),
         ('5', 'GND', 'power_in')],
        [('1', '1D+', 'bidirectional'), ('2', '1D-', 'bidirectional'), ('3', '2D+', 'bidirectional'),
         ('4', '2D-', 'bidirectional'), ('10', 'VCC', 'power_in')],
        'TI TS3USB221A USB 2.0 1:2 switch, UQFN-10 (S=L: D=1D, S=H: D=2D)'),
    'SN74CB3Q3245PW': (
        [(str(n + 1), f'A{n}', 'bidirectional') for n in range(1, 9)] + [('1', 'NC', 'no_connect'), ('10', 'GND', 'power_in')],
        [(str(19 - n), f'B{n}', 'bidirectional') for n in range(1, 9)] + [('19', '~{OE}', 'input'), ('20', 'VCC', 'power_in')],
        'TI SN74CB3Q3245 8-bit FET bus switch, TSSOP-20'),
    'SN74CB3Q3305': (
        [('2', 'A1', 'bidirectional'), ('5', 'A2', 'bidirectional'), ('1', 'OE1', 'input'), ('7', 'OE2', 'input'), ('4', 'GND', 'power_in')],
        [('3', 'B1', 'bidirectional'), ('6', 'B2', 'bidirectional'), ('8', 'VCC', 'power_in')],
        'TI SN74CB3Q3305 dual FET bus switch, active-high OE'),
    'IS25LP016D': (
        [('1', '~{CS}', 'input'), ('6', 'SCK', 'input'), ('5', 'SI/IO0', 'bidirectional'), ('2', 'SO/IO1', 'bidirectional'), ('4', 'GND', 'power_in')],
        [('3', '~{WP}/IO2', 'bidirectional'), ('7', '~{HOLD}/IO3', 'bidirectional'), ('8', 'VCC', 'power_in')],
        'ISSI IS25LP016D 16 Mbit QSPI flash, SOIC-8 150 mil'),
    'TPD2E001': (
        [('1', 'VCC', 'passive'), ('4', 'GND', 'passive'), ('2', 'NC', 'no_connect')],
        [('3', 'IO1', 'passive'), ('5', 'IO2', 'passive')],
        'TI TPD2E001 2-channel ESD protection, SOT-553 (DRL)'),
    'TPS62A01A': (
        [('3', 'VIN', 'power_in'), ('4', 'EN', 'input'), ('1', 'GND', 'power_in')],
        [('2', 'SW', 'power_out'), ('5', 'FB', 'input'), ('6', 'PG', 'open_collector')],
        'TI TPS62A01A 2.4 MHz 1 A step-down, forced PWM, adjustable, SOT-563 (DRL)'),
    'STM1061': (
        [('3', 'VCC', 'power_in'), ('2', 'GND', 'power_in')],
        [('1', '~{OUT}', 'open_collector')],
        'ST STM1061 voltage detector, open drain, SOT-23-3 (threshold for 3.3 V rail)'),
    'TPS3808G01': (
        [('6', 'VDD', 'power_in'), ('5', 'SENSE', 'input'), ('3', '~{MR}', 'input'), ('4', 'CT', 'passive'), ('2', 'GND', 'power_in')],
        [('1', '~{RESET}', 'open_collector')],
        'TI TPS3808G01 supervisor, 0.405 V sense input, adjustable delay, open drain, SOT-23-6'),
    'SN74LVC1G04': (
        [('2', 'A', 'input'), ('3', 'GND', 'power_in'), ('1', 'NC', 'no_connect')],
        [('4', 'Y', 'output'), ('5', 'VCC', 'power_in')],
        'Single inverter, SOT-23-5'),
    'SN74LVC1G08': (
        [('1', 'A', 'input'), ('2', 'B', 'input'), ('3', 'GND', 'power_in')],
        [('4', 'Y', 'output'), ('5', 'VCC', 'power_in')],
        'Single AND gate, SOT-23-5'),
    'OSC_4PIN': (
        [('4', 'VDD', 'power_in'), ('1', 'EN', 'input'), ('2', 'GND', 'power_in')],
        [('3', 'OUT', 'output')],
        'Crystal oscillator 3.2x2.5 mm'),
    'USB_MICRO_B': (
        [('1', 'VBUS', 'passive'), ('2', 'D-', 'passive'), ('3', 'D+', 'passive'), ('4', 'ID', 'passive'), ('5', 'GND', 'passive')],
        [('SH', 'SHIELD', 'passive')],
        'Micro USB B, bottom mount'),
    'USB_B': (
        [('1', 'VBUS', 'passive'), ('2', 'D-', 'passive'), ('3', 'D+', 'passive'), ('4', 'GND', 'passive')],
        [('SH', 'SHIELD', 'passive')],
        'USB B receptacle, through hole (original: FCI/Berg 61729-0010BLF)'),
    'MICROSD_DM3BT': (
        [('1', 'DAT2', 'passive'), ('2', 'CD/DAT3', 'passive'), ('3', 'CMD/DI', 'passive'), ('4', 'VDD', 'passive'),
         ('5', 'CLK', 'passive'), ('6', 'VSS', 'passive'), ('7', 'DAT0/DO', 'passive'), ('8', 'DAT1/RSV', 'passive')],
        [('9', 'COMMON', 'passive'), ('10', 'CARD_SWITCH', 'passive'), ('SH', 'SHIELD', 'passive')],
        'Hirose DM3BT-DSF-PEJS microSD push-push with card detect'),
    'CMC_2012': (
        [('1', 'A.1', 'passive'), ('2', 'B.1', 'passive')], [('4', 'A.2', 'passive'), ('3', 'B.2', 'passive')],
        'Common-mode choke 2012 (0805), windings 1-4 and 2-3'),
    'UFL': (
        [('1', 'SIG', 'passive')], [('2', 'GND', 'passive')], 'Hirose U.FL-R-SMT-1'),
    'SW_SIDE': (
        [('1', '1', 'passive')], [('2', '2', 'passive')],
        'Side-actuated tact switch in a cut-out of the board edge'),
    'ISO7741': (
        [('1', 'VCC1', 'power_in'), ('3', 'INA', 'input'), ('4', 'INB', 'input'), ('5', 'INC', 'input'), ('6', 'OUTD', 'tri_state'),
         ('7', 'EN1', 'input'), ('2', 'GND1', 'power_in'), ('8', 'GND1', 'passive')],
        [('16', 'VCC2', 'power_in'), ('14', 'OUTA', 'tri_state'), ('13', 'OUTB', 'tri_state'), ('12', 'OUTC', 'tri_state'),
         ('11', 'IND', 'input'), ('10', 'EN2', 'input'), ('9', 'GND2', 'power_in'), ('15', 'GND2', 'passive')],
        'TI ISO7741 digital isolator 3/1, default high, SSOP-16 (DBQ)'),
    'ISO7742': (
        [('1', 'VCC1', 'power_in'), ('3', 'INA', 'input'), ('4', 'INB', 'input'), ('5', 'OUTC', 'tri_state'), ('6', 'OUTD', 'tri_state'),
         ('7', 'EN1', 'input'), ('2', 'GND1', 'power_in'), ('8', 'GND1', 'passive')],
        [('16', 'VCC2', 'power_in'), ('14', 'OUTA', 'tri_state'), ('13', 'OUTB', 'tri_state'), ('12', 'INC', 'input'),
         ('11', 'IND', 'input'), ('10', 'EN2', 'input'), ('9', 'GND2', 'power_in'), ('15', 'GND2', 'passive')],
        'TI ISO7742 digital isolator 2/2, default high, SSOP-16 (DBQ)'),
    'ISO7761': (
        [('1', 'VCC1', 'power_in'), ('2', 'INA', 'input'), ('3', 'INB', 'input'), ('4', 'INC', 'input'), ('5', 'IND', 'input'),
         ('6', 'INE', 'input'), ('7', 'OUTF', 'output'), ('8', 'GND1', 'power_in')],
        [('16', 'VCC2', 'power_in'), ('15', 'OUTA', 'output'), ('14', 'OUTB', 'output'), ('13', 'OUTC', 'output'), ('12', 'OUTD', 'output'),
         ('11', 'OUTE', 'output'), ('10', 'INF', 'input'), ('9', 'GND2', 'power_in')],
        'TI ISO7761 digital isolator 5/1, default high, SSOP-16 (DBQ)'),
    'TPS2116': (
        [('3', 'VIN1', 'power_in'), ('6', 'VIN2', 'power_in'), ('5', 'MODE', 'input'), ('4', 'PR1', 'input'), ('1', 'GND', 'power_in')],
        [('2', 'VOUT', 'power_out'), ('7', 'VOUT', 'passive'), ('8', 'ST', 'open_collector')],
        'TI TPS2116 power multiplexer with reverse current blocking, SOT-583'),
    'SN74LVC2G06': (
        [('1', '1A', 'input'), ('3', '2A', 'input'), ('2', 'GND', 'power_in')],
        [('6', '1Y', 'open_collector'), ('4', '2Y', 'open_collector'), ('5', 'VCC', 'power_in')],
        'Dual inverter, open drain, SC70-6'),
    'SN74LVC1G126': (
        [('1', 'OE', 'input'), ('2', 'A', 'input'), ('3', 'GND', 'power_in')],
        [('4', 'Y', 'tri_state'), ('5', 'VCC', 'power_in')],
        'Single buffer, active-high OE, SOT-23-5'),
}

# ref, symbol, value, footprint, lcsc, side, pins
P = []
def part(ref, sym, val, fp, lcsc='', side='B', dnp=False, **pins):
    P.append(dict(ref=ref, sym=sym, val=val, fp=fp, lcsc=lcsc, side=side, dnp=dnp, pins={k.lstrip('_'): v for k, v in pins.items()}))
def R(ref, val, a, b, lcsc='', fp=R0603, dnp=False): part(ref, 'Device:R', val, fp, lcsc, dnp=dnp, _1=a, _2=b)
def C(ref, val, a, b, lcsc='', fp=C0603): part(ref, 'Device:C', val, fp, lcsc, _1=a, _2=b)

# ---------------- sheet 1: USB-COM (CP2102), microSD, connector to the base board
# PORT: footprint with four plated slots and holes for the legs of the shell (105017-0001) at the same place. The pads of
# the 47346-0001 of the original coincide, so both fit; on the original the shell pads were torn off with the socket.
part('X105', 'UA:USB_MICRO_B', 'Molex 105017-0001', 'Connector_USB:USB_Micro-B_Molex-105017-0001', 'C136000', 'B',
     _1='COM.VBUS', _2='COM.D-', _3='COM.D+', _4='', _5=GNDU, SH='USB.SHIELD')     # PORT: shell with the shield of X102
part('SC101', 'UA:TPD2E001', 'TPD2E001DRLR', 'Package_TO_SOT_SMD:SOT-553', 'C150526', 'B',
     _1='COM.VBUS', _2='', _3='COM.D+', _4=GNDU, _5='COM.D-')
C('C103', '4.7µF/16V', 'COM.VBUS', GNDU, fp=C0805)
part('D101', 'Device:D_TVS', 'SD05C', 'Diode_SMD:D_SOD-323', 'C85200', 'B', _1='COM.VBUS', _2=GNDU)   # PORT: VBUS surge protection
C('C101', '100nF', V33U, GNDU, fp=C0402)
C('C102', '4.7µF/16V', V33U, GNDU, fp=C0805)
part('IC101', 'UA:CP2102N', 'CP2102N-A02-GQFN28R', 'Package_DFN_QFN:QFN-28-1EP_5x5mm_P0.5mm_EP3.35x3.35mm', 'C964632', 'B',
     _7=V33U,                   # PORT: CP2102N, VREGIN tied to VDD (3.3 V supply, regulator unused)
     # PORT: VBUS sense tied to VDD. The switch IC116 only ever connects D+/D- to a live host side (hub on the same
     # +3V3, or X105 while VBUS is there), so there is nothing to detect. The former BAT54C divider reached only
     # about 2.7 V at 4.4 V VBUS, which is just the VIH of the pin (VIO - 0.6 V, datasheet table 3.7).
     _8=V33U, _6=V33U, _4='CP.D+', _5='CP.D-', _3=GNDU, _29=GNDU,
     _9='COM.RST', _12='', _11='COM.SUSPEND', _2=V33U, _1=GNDU, _28='COM.DTR', _27='',      # DSR carried the update button in the original, no host software reads it
     _26='COM.TXD', _25='COM.RXD', _24='COM.RTS_CTS', _23='COM.RTS_CTS',
     **{f'_{n}': '' for n in [10] + list(range(13, 23))})
R('R102', '1K', V33U, 'COM.RST', fp=R0402)         # PORT: 1K as recommended for the CP2102N (was 4K7)
R('R101', '10K', 'COM.SUSPEND', GNDU, fp=R0402)
part('X101', 'Connector_Generic:Conn_02x06_Odd_Even', 'X-COM 2x6 2.54', 'Connector_PinHeader_2.54mm:PinHeader_2x06_P2.54mm_Vertical', '', 'B',
     _1=GND, _2=GND, _3='FIRMWARE.UPDATE', _4='SPI1.~{CS}', _5='EXT.USB.TX', _6='SPI1.MOSI', _7='EXT.USB.RX',
     _8='SPI1.SCK', _9='EXT.USB.DTR_DSR', _10='SPI1.MISO', _11=V33, _12='CARD.SWITCH')
part('X103', 'UA:MICROSD_DM3BT', 'DM3BT-DSF-PEJS', 'Connector_Card:microSD_HC_Hirose_DM3BT-DSF-PEJS', '', 'F',
     _1='', _2='SPI1.~{CS}', _3='SPI1.MOSI', _4=V33, _5='SPI1.SCK', _6=GND, _7='SPI1.MISO', _8='SD.DAT1',
     _9=GND, _10='CARD.SWITCH', SH=GND)
part('RN101', 'Device:R_Pack04', '4x47K', 'Resistor_SMD:R_Array_Convex_4x0603', '', 'B',
     _1='SPI1.MISO', _8=V33, _2='CARD.SWITCH', _7=V33, _3='SD.DAT1', _6=V33, _4=GND, _5='FIRMWARE.UPDATE')
C('C104', '100nF', V33, GND)
C('C105', '4.7µF/6.3V', V33, GND, fp=C0805)
# As on the original the button sits in the cut-out of the board edge, which takes the force. Its metal frame has no pads
# and touches no copper: it lies next to the shell of X105, which belongs to the other side (hardware#18)
part('SW101', 'UA:SW_SIDE', 'EVPAEBB2A', 'UsbAudioPCB_NG:SW_Panasonic_EVPAE_Kante', 'C79149', 'B',
     _1='FIRMWARE.UPDATE', _2='SW.UPD')
R('R126', '2K2', 'SW.UPD', V33)       # PORT: R121..R126 are single resistors instead of the arrays RN102, RN104, RN105

# ---------------- sheet 2: XMOS, clock select, QSPI flash shared with the base board
xu = dict(_22=X33, _3=X33, _13=X33, _34=X33, _44=X33, _55=X33,
          _27=X10, _9=X10, _10=X10, _20=X10, _31=X10, _39=X10, _40=X10, _41=X10, _52=X10, _56=X10, _59=X10,
          _53='XMOS.PLL.VDD', _54=GNDU, _58='XMOS.CLK', _57='XMOS.POR', _25='USB.1.DP', _26='USB.1.DM',
          _23='XMOS.VBUS.SENSE', _24='XMOS.RTUNE',
          _2='I2S.SDATA.X', _4='I2S.BCLK.X', _1='I2S.LRCK.X', _42='SPDIF.X', _64='XMOS.MCLK',
          _35='XMOS.LED1', _36='XMOS.LED2', _38='MCLK.SEL',
          _11='XQ.CS', _12='XQ.CLK', _15='XQ.D0', _17='XQ.D1', _18='XQ.D2', _19='XQ.D3', _65=GNDU)
for n in (14, 16, 21, 30, 32, 33, 60, 61, 62, 63, 28, 29, 43, 45, 47, 49, 50, 51, 46, 48, 37, 5, 6, 7, 8):
    xu[f'_{n}'] = ''
part('IC114', 'UA:XU208-128-TQ64', 'XU208-128-TQ64-I10', 'Package_QFP:TQFP-64-1EP_10x10mm_P0.5mm_EP5.305x5.305mm_ThermalVias', '', 'B', **xu)
for i in range(1, 7): C(f'C{i}', '100nF', X33, GNDU)
for i in range(7, 18): C(f'C{i}', '100nF', X10, GNDU)
R('R3', '4R7', X10, 'XMOS.PLL.VDD')
C('C20', '100nF', 'XMOS.PLL.VDD', GNDU)
part('Q101', 'UA:OSC_4PIN', '24.000MHz OT322524MJBA4SL', 'Oscillator:Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm', 'C717686', 'B',
     _4=X33, _1=X33, _2=GNDU, _3='XMOS.CLK.OSC')
C('C21', '100nF', X33, GNDU)
R('R4', '50R', 'XMOS.CLK.OSC', 'XMOS.CLK')       # PORT: E24 51R would also do
R('R6', '10K', X50, 'XMOS.VBUS.SENSE')
R('R7', '47K', X50, GNDU)          # bleeder of the VBUS input capacitance, not a divider (XU208 datasheet fig. 15)
C('C34', '100nF', 'XMOS.VBUS.SENSE', GNDU)
R('R2', '43R2', 'XMOS.RTUNE', GNDU)
part('RN103', 'Device:R_Pack04', '4x50R', 'Resistor_SMD:R_Array_Convex_4x0603', '', 'B',
     _1='ISO.SDATA', _8='IN.I2S.SDATA.0', _3='ISO.BCLK', _6='IN.I2S.BCLK.0', _2='ISO.LRCK', _7='IN.I2S.LRCK.0',
     _4='ISO.SPDIF', _5='IN.SPDIF.1')
part('X104', 'Connector_Generic:Conn_02x02_Odd_Even', 'X-USBI2S 2x2 2.54', 'Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical', '', 'B',
     _1='IN.SPDIF.1', _2='IN.I2S.BCLK.0', _3='IN.I2S.LRCK.0', _4='IN.I2S.SDATA.0')
part('LED1', 'Device:LED', 'AUDIO STREAM', 'LED_SMD:LED_0603_1608Metric', '', 'B', _1=GNDU, _2='LED1.A')
part('LED2', 'Device:LED', 'USB HOST', 'LED_SMD:LED_0603_1608Metric', '', 'B', _1=GNDU, _2='LED2.A')
R('R121', '330R', 'XMOS.LED1', 'LED1.A')
R('R122', '330R', 'XMOS.LED2', 'LED2.A')
part('X106', 'UA:UFL', '22.5792MHz IN', 'Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical', 'C88373', 'B', _1='MCLK.22M', _2=GND)
part('X107', 'UA:UFL', '24.576MHz IN', 'Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical', 'C88373', 'B', _1='MCLK.24M', _2=GND)
# clock select on the mainboard side: only the selected master clock crosses the barrier
part('IC113', 'UA:SN74CB3Q3305', 'SN74CB3Q3305DCUR', 'Package_SO:VSSOP-8_2.3x2mm_P0.5mm', 'C2653303', 'B',
     _1='ISO.MCLK.SEL', _2='MCLK.22M', _3='ISO.MCLK', _4=GND, _5='MCLK.24M', _6='ISO.MCLK', _7='MCLK.SEL.N', _8=V33)
C('C32', '100nF', V33, GND)
part('IC112', 'UA:SN74LVC1G04', '74LVC1G04DBV', 'Package_TO_SOT_SMD:SOT-23-5', '', 'B',
     _2='ISO.MCLK.SEL', _4='MCLK.SEL.N', _5=V33, _3=GND, _1='')
# isolator for audio and clock. Without USB supply its outputs rest high, so the receiver sees no edges
part('IC104', 'UA:ISO7761', 'ISO7761DBQR', ISO, 'C5216450', 'F',
     _1=V33U, _2='I2S.SDATA.X', _3='I2S.BCLK.X', _4='I2S.LRCK.X', _5='SPDIF.X', _6='MCLK.SEL', _7='XMOS.MCLK', _8=GNDU,
     _16=V33, _15='ISO.SDATA', _14='ISO.BCLK', _13='ISO.LRCK', _12='ISO.SPDIF', _11='ISO.MCLK.SEL', _10='ISO.MCLK', _9=GND)
C('C30', '100nF', V33U, GNDU, fp=C0402)
C('C31', '100nF', V33, GND, fp=C0402)
part('IC102', 'UA:IS25LP016D', 'IS25LP016D-JNLE', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', 'C2653501', 'B',
     _1='XQ.CS', _2='XQ.D1', _3='XQ.D2', _4=GNDU, _5='XQ.D0', _6='XQ.CLK', _7='XQ.D3', _8=V33U)
C('C29', '100nF', V33U, GNDU)
R('R12', '1K', V33U, 'XQ.CS')
# The mainboard reaches the flash as before while no USB host is on X102 and no microSD card is in: the XMOS is then
# in reset (pins high-Z with weak pull-downs) and IC103 drives the flash. USB supply comes from X105 in that case.
part('IC103', 'UA:ISO7741', 'ISO7741DBQR', ISO, 'C913840', 'F',
     _1=V33, _3='ISO.FL.~{CS}', _4='SPI1.SCK', _5='SPI1.MOSI', _6='SPI1.MISO', _7='ISO.FL.EN', _2=GND, _8=GND,
     _16=V33U, _14='XQ.CS', _13='XQ.CLK', _12='XQ.D0', _11='XQ.D1', _10='XMOS.HELD', _9=GNDU, _15=GNDU)
C('C33', '100nF', V33, GND, fp=C0402)
C('C35', '100nF', V33U, GNDU, fp=C0402)
part('IC105', 'UA:SN74LVC1G04', '74LVC1G04DBV', 'Package_TO_SOT_SMD:SOT-23-5', '', 'B',
     _2='XMOS.POR', _4='XMOS.HELD', _5=V33U, _3=GNDU, _1='')
# chip select only without a card (CARD.SWITCH high), else card commands would reach the flash
part('IC106', 'UA:SN74LVC1G126', '74LVC1G126DBV', 'Package_TO_SOT_SMD:SOT-23-5', '', 'B',
     _1='CARD.SWITCH', _2='SPI1.~{CS}', _4='ISO.FL.~{CS}', _5=V33, _3=GND)
R('R10', '10K', V33, 'ISO.FL.~{CS}', fp=R0402)
# MISO is driven only while the flash is selected (the bus is shared with the card and the module slot)
part('IC107', 'UA:SN74LVC1G04', '74LVC1G04DBV', 'Package_TO_SOT_SMD:SOT-23-5', '', 'B',
     _2='ISO.FL.~{CS}', _4='ISO.FL.EN', _5=V33, _3=GND, _1='')
C('C36', '100nF', V33, GND, fp=C0402)

# ---------------- sheet 3: USB audio connector and supplies of the XMOS
part('X102', 'UA:USB_B', 'USB-B 61729-0010BLF', 'Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal', '', 'F',
     _1='AUD.VBUS', _2='USB.B.DM', _3='USB.B.DP', _4=GNDU, SH='USB.SHIELD')
# PORT (hardware#4, long cables in the car): shield not hard on GNDU but via 1M || 4.7nF (no ground loop over the
# cable shield, RF still drained), ESD with 0.7 pF instead of TPD2E001, common-mode choke in front of the hub
R('R115', '1M', 'USB.SHIELD', GNDU, fp=R0402)
C('C113', '4.7nF/1kV X7R', 'USB.SHIELD', GNDU, 'C3905080', fp=C0805)     # 8 kV ESD (150 pF) charges it to about 250 V
part('SC102', 'Power_Protection:TPD2EUSB30', 'TPD2EUSB30DRTR', 'Package_TO_SOT_SMD:Texas_DRT-3', 'C97502', 'B',
     _1='USB.B.DP', _2='USB.B.DM', _3=GNDU)
part('L101', 'UA:CMC_2012', 'DLW21SN900SQ2L', 'Inductor_SMD:L_CommonModeChoke_Coilank_ACM2012', 'C97856', 'B',
     _1='USB.B.DM', _4='USB.UP.DM', _2='USB.B.DP', _3='USB.UP.DP')   # both windings are equal, this way the pairs do not cross
C('C18', '100nF', 'AUD.VBUS', GNDU)
part('D102', 'Device:D_TVS', 'SD05C', 'Diode_SMD:D_SOD-323', 'C85200', 'B', _1='AUD.VBUS', _2=GNDU)   # PORT: VBUS surge protection
part('P1', 'Device:FerriteBead', 'BLM21PG221SN1D', 'Inductor_SMD:L_0805_2012Metric', 'C85840', 'B', _1='AUD.VBUS', _2=X50)
C('C19', '100nF', X50, GNDU)
# PORT (hardware#18): the USB side lives on the VBUS of the host. IC109 takes X102 (headunit) first, else X105 (laptop),
# and blocks the way back into the other host. IC118 makes 3.3 V from it.
part('IC109', 'UA:TPS2116', 'TPS2116DRLR', 'Package_TO_SOT_SMD:SOT-583-8', 'C3235557', 'B',
     _3=X50, _5=X50, _4='VBUS.PR1', _6='COM.VBUS', _1=GNDU, _2='VBUS.SYS', _7='VBUS.SYS', _8='')
R('R127', '22K', X50, 'VBUS.PR1', fp=R0402)          # X102 is used above 3.2 V (3.5 V worst case)
R('R129', '10K', 'VBUS.PR1', GNDU, fp=R0402)
C('C22', '4.7µF/16V', 'VBUS.SYS', GNDU, fp=C0805)
part('IC118', 'UA:TPS62A01A', 'TPS62A01ADRLR', 'Package_TO_SOT_SMD:SOT-563', 'C5181455', 'B',
     _3='VBUS.SYS', _4='VBUS.SYS', _1=GNDU, _2='V33U.SW', _5='V33U.FB', _6='')
part('L2', 'Device:L', '1µH LQM2HPN1R0MG0L', 'Inductor_SMD:L_1008_2520Metric', '', 'B', _1='V33U.SW', _2=V33U)
R('R130', '100K 1%', V33U, 'V33U.FB', fp=R0402)      # 0.6 V x (1 + 100/22.1) = 3.31 V
R('R131', '22.1K 1%', 'V33U.FB', GNDU, fp=R0402)
C('C39', '22µF/10V', V33U, GNDU, fp=C0805)
# XMOS runs only with a host on X102 and the Forge switched on: ~MR of IC111 from VBUS (low below 1.0 V, high above 2.3 V), pulled
# down by IC119 while the mainboard is off, otherwise it is held in reset
R('R13', '10K', X50, 'XMOS.EN')
R('R5', '22K', 'XMOS.EN', GNDU)
C('C23', '4.7µF/16V', X33, GNDU, fp=C0805)
part('IC108', 'UA:STM1061', 'STM1061N27WX6F', 'Package_TO_SOT_SMD:SOT-23', '', 'B', _3=X33, _2=GNDU, _1='XMOS.3V3.PG')
R('R125', '2K2', X33, 'XMOS.3V3.PG')
C('C24', '100nF', X33, GNDU)
part('IC110', 'UA:TPS62A01A', 'TPS62A01ADRLR', 'Package_TO_SOT_SMD:SOT-563', 'C5181455', 'B',
     _3=X33,                   # PORT: buck input from +3V3U (was XMOS.5V0 = USB VBUS)
     _4='XMOS.3V3.PG', _1=GNDU, _2='XMOS.SW', _5='XMOS.FB', _6='')
part('L1', 'Device:L', '1µH LQM2HPN1R0MG0L', 'Inductor_SMD:L_1008_2520Metric', '', 'B', _1='XMOS.SW', _2=X10)
C('C25', '4.7µF/16V', X33, GNDU, fp=C0805)
R('R123', '10K 1%', X10, 'XMOS.FB')      # 0.6 V x (1 + 10/15) = 1.00 V
R('R124', '15K 1%', 'XMOS.FB', GNDU)
C('C27', '22µF/10V', X10, GNDU, fp=C0805)
# PORT: TPS3808 instead of the ADM1085 (last time buy). SENSE = core supply (reset below 0.89 V), delay about 13 ms (C28)
part('IC111', 'UA:TPS3808G01', 'TPS3808G01DBVR', 'Package_TO_SOT_SMD:SOT-23-6', 'C19653', 'B',
     _6=X33, _5='XMOS.1V0.DIV', _3='XMOS.EN', _4='XMOS.CEXT', _2=GNDU, _1='XMOS.POR')
R('R132', '10K', X33, 'XMOS.POR', fp=R0402)          # open drain output
R('R8', '12K 1%', X10, 'XMOS.1V0.DIV')
R('R9', '10K 1%', 'XMOS.1V0.DIV', GNDU)
C('C28', '2.2nF', 'XMOS.CEXT', GNDU)

# ---------------- PORT: USB hub on the USB B socket (hardware#4): port 1 = XMOS, port 2 = CP2102N, which
# switches automatically to the micro USB socket X105 as soon as a host supplies VBUS there
part('IC115', 'UA:USB2422', 'USB2422-I/MJ', 'Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.5x2.5mm', 'C220747', 'B',
     _20='USB.UP.DP', _19='USB.UP.DM', _16='HUB.VBUS_DET', _22='HUB.XI', _21='HUB.XO', _24='HUB.RBIAS', _15='HUB.RST',
     _14='HUB.CFG_SEL', _13='HUB.CFG_SEL',   # CFG_SEL and NON_REM1 both low, pin 13 has no internal pull-down
      _17='HUB.NON_REM0', _6='', _25=GNDU,
     _3='USB.1.DP', _2='USB.1.DM', _5='HUB.2.DP', _4='HUB.2.DM', _7='', _8='', _11='', _12='',
     _1=V33U, _9=V33U, _18=V33U, _10='HUB.CRFILT', _23='')
C('C106', '1µF', V33U, GNDU, fp=C0402)               # pin 9
C('C107', '100nF', V33U, GNDU, fp=C0402)             # pin 1
C('C114', '100nF', V33U, GNDU, fp=C0402)             # pin 18
C('C108', '1µF', 'HUB.CRFILT', GNDU, fp=C0402)
R('R103', '12K 1%', 'HUB.RBIAS', GNDU, fp=R0402)
part('Y101', 'Device:Crystal_GND24', '24.000MHz X322524MOB4SI', 'Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm', 'C70590', 'B',
     _1='HUB.XI', _3='HUB.XO', _2=GNDU, _4=GNDU)
C('C109', '18pF', 'HUB.XI', GNDU, fp=C0402)
C('C110', '18pF', 'HUB.XO', GNDU, fp=C0402)
R('R104', '100K', 'AUD.VBUS', 'HUB.VBUS_DET', fp=R0402)    # 2:1 divider as in the datasheet
R('R105', '100K', 'HUB.VBUS_DET', GNDU, fp=R0402)
R('R106', '47K', V33U, 'HUB.NON_REM0', fp=R0402)          # NON_REM = 01: port 1 (XMOS) non-removable
R('R107', '47K', 'HUB.CFG_SEL', GNDU, fp=R0402)           # CFG_SEL = 0: strap configuration, self-powered; NON_REM1 = 0
R('R108', '10K', V33U, 'HUB.RST', fp=R0402)
C('C111', '1µF', 'HUB.RST', GNDU, fp=C0402)
part('IC116', 'UA:TS3USB221A', 'TS3USB221ARSER', 'Package_DFN_QFN:Texas_UQFN-10_1.5x2mm_P0.5mm', 'C128396', 'B',
     _8='CP.D+', _7='CP.D-', _9='MUX.S', _6=GNDU, _5=GNDU, _1='HUB.2.DP', _2='HUB.2.DM', _3='COM.D+', _4='COM.D-', _10=V33U)
C('C112', '100nF', V33U, GNDU, fp=C0402)
# VBUS of X105 (5 V) -> 22.1K/47.5K -> 3.4 V (3.0 V at 4.4 V) selects X105 (MUX.S; VIH of the TS3USB221A 0.46 x VCC = 1.5 V)
R('R109', '22.1K 1%', 'COM.VBUS', 'COM.VBUS.DIV', fp=R0402)
R('R110', '47.5K 1%', 'COM.VBUS.DIV', GNDU, fp=R0402)
R('R111', '10K', 'COM.VBUS.DIV', 'MUX.S', fp=R0402)
R('R113', '0R', 'MUX.S', V33U, fp=R0402, dnp=True)      # fit: serial port always on X105
R('R114', '0R', 'MUX.S', GNDU, fp=R0402, dnp=True)      # fit: serial port always on the USB B socket (hub)

# ---------------- PORT: isolation of the serial port (hardware#18)
# IC119 holds the CP2102N and the XMOS in reset while the mainboard has no supply (output of IC117 is then high), so
# serial port and sound card disappear with the Forge as before (the original V4.0i makes the XMOS wait for the 3.3 V
# of the mainboard, too). Nothing can feed the switched-off mainboard: the isolators have no path across.
# IC117: same pins and default high as well: ISO6042HDBQR, ISO6442DBQR (TI), CA-IS3742HB (Chipanalog). Not the types with
# default low (suffix F, L): MB.OFF has to go high without the mainboard. IC103: ISO6041HDBQR, ISO6441DBQR.
part('IC117', 'UA:ISO7742', 'ISO7742DBQR', ISO, 'C2868557', 'F',
     _1=V33, _3='EXT.USB.TX', _4=GND, _5='EXT.USB.RX', _6='EXT.USB.DTR_DSR', _7=V33, _2=GND, _8=GND,
     _16=V33U, _14='COM.RXD', _13='MB.OFF', _12='COM.TXD', _11='COM.DTR', _10=V33U, _9=GNDU, _15=GNDU)
C('C40', '100nF', V33, GND, fp=C0402)
C('C41', '100nF', V33U, GNDU, fp=C0402)
part('IC119', 'UA:SN74LVC2G06', 'SN74LVC2G06DCKR', 'Package_TO_SOT_SMD:SOT-363_SC-70-6', 'C105252', 'B',
     _1='MB.OFF', _6='COM.RST', _3='MB.OFF', _4='XMOS.EN', _5=V33U, _2=GNDU)
# bridge for EMC between the two grounds: bleeder, and a place for a capacitor in case emissions need it
R('R128', '1M', GND, GNDU, fp='Resistor_SMD:R_1206_3216Metric')
part('C117', 'Device:C', '1nF/1kV', 'Capacitor_SMD:C_1206_3216Metric', '', dnp=True, _1=GND, _2=GNDU)

if __name__ == '__main__':
    from collections import Counter
    nets = Counter(n for p in P for n in p['pins'].values() if n)
    print(len(P), 'parts,', len(nets), 'nets')
    for n, k in sorted(nets.items()):
        if k < 2: print('single-pin net:', n)
