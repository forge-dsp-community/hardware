# Forge DSP Hardware

Hardware-Erweiterungen für Forge DSP 96ELN/96ELN-3/96LN und ETON CORE D8, entworfen mit KiCad 10.

| Ordner | Inhalt | Issue |
|---|---|---|
| [`ExtensionPCB/`](ExtensionPCB) | Aufsatzplatine mit Modulsteckplatz, S/PDIF, SPI und 12-V-Anschluss | [#1](https://github.com/forge-dsp-community/hardware/issues/1) |
| [`Modulkarte/`](Modulkarte) | Vorlage für Einschubmodule im Steckplatz der ExtensionPCB | [#14](https://github.com/forge-dsp-community/hardware/issues/14) |
| [`UsbAudioPCB/`](UsbAudioPCB) | **Originalnachbau** der USB-Audio/COM-Platine V4.0i | [#3](https://github.com/forge-dsp-community/hardware/issues/3) |
| [`UsbAudioPCB_NG/`](UsbAudioPCB_NG) | **Weiterentwicklung** dieser Platine mit USB-Hub und galvanischer Trennung | [#13](https://github.com/forge-dsp-community/hardware/issues/13), [#17](https://github.com/forge-dsp-community/hardware/issues/17), [#23](https://github.com/forge-dsp-community/hardware/issues/23) |
| [`forge_es9018_iv_opa_v30/`](forge_es9018_iv_opa_v30) | KiCad-Rekonstruktion der I/V-Ausgangsplatine V3.0 (96ELN) | – |
| [`forge_es9018_pcm4202_ad_v40/`](forge_es9018_pcm4202_ad_v40) | KiCad-Nachbau der AD/DA-Trägerplatine V4.0 (96ELN, CORE D8) | [#29](https://github.com/forge-dsp-community/hardware/issues/29) |
| [`forge_input_opamp_v30/`](forge_input_opamp_v30) | KiCad-Nachbau der Eingangskarte V3.0 (96ELN, CORE D8) | [#33](https://github.com/forge-dsp-community/hardware/issues/33) |
| [`forge_board_clock_v40/`](forge_board_clock_v40) | KiCad-Nachbau der Taktplatine V4.0 (96ELN, CORE D8) | [#33](https://github.com/forge-dsp-community/hardware/issues/33) |
| [`forge_x_core_v30/`](forge_x_core_v30) | KiCad-Nachbau der DSP-Zusatzkarte V3.0 (96ELN, CORE D8) | [#33](https://github.com/forge-dsp-community/hardware/issues/33) |
| [`forge_board_v40/`](forge_board_v40) | KiCad-Nachbau der Grundplatine V4.0 (96ELN) | [#36](https://github.com/forge-dsp-community/hardware/issues/36) |
| [`forge_x_core_fir/`](forge_x_core_fir) | Entwurf einer DSP-Karte mit FIR-Filtern (TMS320C6747 mit SDRAM statt der zwei TAS3108), nicht gefertigt | – |
| [`gehaeuse/`](gehaeuse) | Originalgehäuse als STEP (vier Teile), nach Scans gezeichnet, zum Prüfen von Bauhöhen und Ausschnitten | – |
| [`tools/nachbau/`](tools/nachbau) | Skripte, die aus den Originalbildern KiCad-Projekte machen | – |

Geplante Einschubmodule: Bluetooth ([#2](https://github.com/forge-dsp-community/hardware/issues/2)),
CAN über MCP2515 ([firmware#73](https://github.com/forge-dsp-community/firmware/issues/73)).

**Stand:** Entwürfe, nicht gefertigt, nicht am Gerät geprüft. Beschreibung, Stand und offene Punkte jeder Platine stehen in der
README ihres Ordners.

## Umbauten

| Ordner | Inhalt |
|---|---|
| [`mods/spdif-out/`](mods/spdif-out) | Optischer Port 2 als S/PDIF-Ausgang: Sendemodul TOTX147PL, zwei Kondensatoren an Pin 3 auslöten, Lötjumper JP1 auf O. Mit Fotos, am 96ELN PCB 4.0 geprüft ([firmware#82](https://github.com/forge-dsp-community/firmware/issues/82)) |

## Ansichten

| | Seite F (KiCad vorne) | Seite B (KiCad hinten) |
|---|---|---|
| ExtensionPCB | ![ExtensionPCB Seite F](ExtensionPCB/images/ExtensionPCB-3d-top.png) | ![ExtensionPCB Seite B](ExtensionPCB/images/ExtensionPCB-3d-bottom.png) |
| UsbAudioPCB (Original) | ![UsbAudioPCB Seite F](UsbAudioPCB/images/UsbAudioPCB-3d-top.png) | ![UsbAudioPCB Seite B](UsbAudioPCB/images/UsbAudioPCB-3d-bottom.png) |
| UsbAudioPCB_NG | ![UsbAudioPCB_NG Seite F](UsbAudioPCB_NG/images/UsbAudioPCB_NG-3d-top.png) | ![UsbAudioPCB_NG Seite B](UsbAudioPCB_NG/images/UsbAudioPCB_NG-3d-bottom.png) |
| I/V-Ausgang V3.0 | ![V3.0 Seite F](forge_es9018_iv_opa_v30/images/forge_es9018_iv_opa_v30-3d-top.png) | ![V3.0 Seite B](forge_es9018_iv_opa_v30/images/forge_es9018_iv_opa_v30-3d-bottom.png) |
| AD/DA-Träger V4.0 | ![AD/DA V4.0 Seite F](forge_es9018_pcm4202_ad_v40/images/forge_es9018_pcm4202_ad_v40-3d-top.png) | ![AD/DA V4.0 Seite B](forge_es9018_pcm4202_ad_v40/images/forge_es9018_pcm4202_ad_v40-3d-bottom.png) |
| Eingangskarte V3.0 | ![Eingangskarte V3.0 Seite F](forge_input_opamp_v30/images/forge_input_opamp_v30-3d-top.png) | ![Eingangskarte V3.0 Seite B](forge_input_opamp_v30/images/forge_input_opamp_v30-3d-bottom.png) |
| Taktplatine V4.0 | ![Taktplatine V4.0 Seite F](forge_board_clock_v40/images/forge_board_clock_v40-3d-top.png) | ![Taktplatine V4.0 Seite B](forge_board_clock_v40/images/forge_board_clock_v40-3d-bottom.png) |
| DSP-Karte V3.0 | ![DSP-Karte V3.0 Seite F](forge_x_core_v30/images/forge_x_core_v30-3d-top.png) | ![DSP-Karte V3.0 Seite B](forge_x_core_v30/images/forge_x_core_v30-3d-bottom.png) |
| DSP-Karte mit FIR | ![DSP-Karte mit FIR Seite F](forge_x_core_fir/images/forge_x_core_fir-3d-top.png) | ![DSP-Karte mit FIR Seite B](forge_x_core_fir/images/forge_x_core_fir-3d-bottom.png) |
| Grundplatine V4.0 | ![Grundplatine V4.0 Seite F](forge_board_v40/images/forge_board_v40-3d-top.png) | ![Grundplatine V4.0 Seite B](forge_board_v40/images/forge_board_v40-3d-bottom.png) |

3D-Renderings aus KiCad, alle im selben Blickwinkel.
