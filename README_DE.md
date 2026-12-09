# RTAL MioSaurus Synthesizer

[English](README.md) | [Deutsch](README_DE.md)

**RealTimeAudioLab · RTAL-EAI-016 · Firmware V1.0.0 FINAL**

![MioSaurus](docs/images/00_MIOSAURUS_HERO.jpg)

Eigenständiger monophoner und zweinotig-paraphoner Digital-Synthesizer auf ESP32-S3 mit subtraktiver Klangerzeugung, Touch-Bedienung und nativer USB-MIDI-Eingabe.

> [!IMPORTANT]
> FIX1 ist eine Repository-Revision. Eine erneute statische Prüfung hat zwei offene DSP-Befunde (PARA2-Tonhöhen und globale LFO-Zeitbasis) identifiziert. Sie sind in [Known Issues](validation/KNOWN_ISSUES.md) dokumentiert; die Firmware ist unverändert.

## Sound-Demo

https://github.com/user-attachments/assets/e4182e42-5c0f-431b-ac0a-019e10d87a53

## Funktionsumfang

| Bereich | Funktion |
|---|---|
| DSP | 32 kHz, 256 frames, 8 ms block budget, stereo I²S |
| OSC | 2 main oscillators + SUB; PolyBLEP; SAW ↔ SQR morph (128 steps), PW/PWM |
| Performance | MONO / PARA2, LEGATO, LAST / LOW / HIGH, GLIDE OFF / ms / s (3 s max) |
| Filter | 4-stage resonant cascade, nonlinear drive, key tracking, filter ADSR |
| Amp | ADSR, velocity, master |
| MOD | Triangle LFO FREE/SYNC, PWM, filter LFO, velocity/aftertouch routing, pitch bend, CC1 |
| FX | Stereo flanger, ping-pong delay, four-line FDN reverb, additive returns |
| MIDI | DIN RX, USB MIDI Device input, channel 1–16/OMNI, B0/B1 Learn, PC, clock |
| Presets | 128 named slots P000–P127, V1 reader / V2 writer, payload CRC32, async SD |
| GUI | JC4827W543 480 × 272 capacitive touch, NV3041A / GT911 |

## Schnellstart

1. DAC und MIDI-Schaltung gemäß [Schaltplan](schematic/Schaltplan_MioSaurus_V1.0.1.pdf) anschließen; Audiopegel zunächst niedrig einstellen.
2. [Factory-SD-ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip) entpacken und `RTAL_MIOSAURUS` ins Stammverzeichnis der microSD kopieren. Eigene Presets zuvor sichern.
3. Einschalten, Startbild abwarten, MIDI-Empfangskanal im MIDI-Fenster einstellen (Default CH1; OMNI optional).
4. P000 wählen und LOAD betätigen; Note spielen. Ohne gültiges Preset bleibt der INIT-Klang spielbar, ohne SD kein Speichern.
5. OSC, FILTER, F-ENV und A-ENV einstellen; danach MOD und FX hinzufügen.

## Signalfluss und Echtzeitarchitektur

![Signal flow](docs/images/12_SIGNAL_FLOW_V3.png)

![Realtime architecture](docs/images/15_REALTIME_CORE_MAP.png)

MONO wählt eine Zielnote nach Priority. PARA2 soll bis zu zwei Noten auf die Hauptoszillatoren, während Filter und Hüllkurven gemeinsam bleiben. GLIDE zeigt die nominelle Einschwingzeit (99,9 % Frequenzannäherung) an: OFF bzw. ca. 3 ms bis 3 s. CC78 und Presetwerte bleiben normiert; kurze Zeiten sind fein einstellbar. Die erste Note nach Stille startet ohne Glide.

Die drei Effekt-Returns werden zum Dry-Signal addiert; Reverb erhält zusätzlich 0,18 × (Delay L + Delay R). MASTER sitzt vor den Effekten; vorhandene Tails können nachklingen. Hohe Returns können die Ausgangssättigung verstärken.

## Bedienoberfläche

### MAIN — Mixer / filter / master

![MAIN](docs/images/01_MAIN.jpg)

### OSC — SAW–SQR, PW, PWM

![OSC](docs/images/02_OSC_MORPH.jpg)

### FILTER — Cutoff, resonance, drive

![FILTER](docs/images/03_FILTER.jpg)

### F-ENV — Filter ADSR

![F-ENV](docs/images/04_FILTER_ENV.jpg)

### A-ENV — Amp ADSR / Glide

![A-ENV](docs/images/05_AMP_ENV.jpg)

### MOD — LFO, clock, modulation

![MOD](docs/images/06_MOD_LFO.jpg)

### FLANGER — Additive return

![FLANGER](docs/images/07_FX_FLANGER.jpg)

### DELAY — Ping-pong / sync

![DELAY](docs/images/08_FX_DELAY.jpg)

### REVERB — Size, decay, damp

![REVERB](docs/images/09_FX_REVERB.jpg)

### MIDI — Learn and channel

![MIDI](docs/images/10_MIDI_LEARN.jpg)

### PRESETS — Browse / LOAD / SAVE / AS

![PRESETS](docs/images/11_PRESET_MANAGER.jpg)

> Einige GUI-Fotos stammen aus der Entwicklungsphase; GLIDE wird in V1.0.0 als Zeit dargestellt.

## Modulation und MIDI

![Modulation map](docs/images/13_MODULATION_MAP.png)

CC1 erhöht die vorzeichenabhängige LFO-Filtertiefe um bis zu 0,5 (begrenzt auf −1…+1). Auch bei LFO→FLT = 0 erzeugt das Modwheel Filterbewegung. Kein Vibrato und keine direkte PWM-Steuerung. PWM, Velocity und Channel Aftertouch sind separat einstellbar.

| CC | Function |
|---:|---|
| 1 | Modwheel |
| 32 = 0 | B0 (31 synth parameters) |
| 32 = 1 | B1 (17 FX + 8 performance targets) |
| 32 = 2–127 | Ignored |
| 120 / 123 | Panic |

Diese vier CC-Nummern sind nicht lernbar. MIDI-Learn-Zuordnungen werden je Bank gespeichert. DIN und USB teilen die Empfangskanal- und Banklogik. USB Host, MIDI-OUT-Nachrichtenerzeugung und dediziertes Sustain CC64 sind in V1.0.0 nicht implementiert.

[CC Reference PDF](docs/RTAL_MIOSAURUS_MIDI_CC_Reference.pdf) · [Excel](docs/RTAL_MIOSAURUS_MIDI_CC_Reference.xlsx) · [CSV](docs/RTAL_MIOSAURUS_MIDI_CC_Reference.csv)

## Factory library

![Preset lifecycle](docs/images/14_PRESET_LIFECYCLE.png)

| Slots | Category | Count |
|---|---|---:|
| P000–P015 | Deep / Sub | 16 |
| P016–P031 | Classic Analog | 16 |
| P032–P047 | Acid / Resonant | 16 |
| P048–P063 | PWM / Motion | 16 |
| P064–P079 | Pluck / Sequence | 16 |
| P080–P095 | Para | 16 |
| P096–P111 | FX / Space | 16 |
| P112–P127 | Experimental / Performance | 16 |

Alle 128 Presets wurden verlustfrei nach V2 migriert. Die ursprünglichen 44 Parameter und Performance-Daten sind byteidentisch erhalten; vier Reverb-Defaults (VOL 0, SIZE 45 %, DECAY 42 %, DAMP 50 %) wurden ergänzt. Die Klangbibliothek wurde nicht neu abgestimmt. PC 0–127 adressiert direkt P000–P127; der letzte PC eines kurzen Bursts wird nach 45 ms Ruhe geladen. LOAD lädt das Ziel, SAVE speichert den geladenen Slot, AS das ausgewählte Ziel.

[SD ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip) · [Preset list](sdcard_content/PRESET_LIST.csv) · [Validation](validation/PRESET_VALIDATION.md)

## Hardware und Installation

| Board front | Board rear |
|---|---|
| ![Front](images/hardware/JC4827W543_Front.jpg) | ![Rear](images/hardware/JC4827W543_Rear.jpg) |
| ![RSTI modification](images/hardware/JC4827W543_GPIO5_RSTI_Mod.jpg) | ![GPIO expansion photograph](images/hardware/JC4827W543_GPIO_Expansion_Mod.jpg) |

JC4827W543 mit NV3041A-QSPI-LCD, GT911 und microSD. Externer I²S-DAC und geeignete MIDI-Eingangsschaltung erforderlich. Das Entwicklungsboard besitzt einen GPIO5→220 Ω→RSTI-Umbau (Knoten R10/C35; R25 entfernt). GPIO5 wird als Open Drain für 50 ms auf LOW gesetzt, danach folgen 150 ms Wartezeit. R10/C35 bleiben erhalten. Die GPIO-Erweiterung ist als Foto dokumentiert, aber keine benötigte Mehrprozessorfunktion von MioSaurus V1.0.0. Vor Lötarbeiten konkrete PCB-Revision und Netze überprüfen, Stromversorgung trennen. Nicht direkt an DIN- oder RS-232-Pegel anschließen.

| Interface | GPIO / configuration |
|---|---|
| I²S | BCLK 16 / LRCK 15 / DOUT 7 |
| DIN MIDI UART1 | RX 17 / TX 18 (initialized; no active output implementation) |
| SD SPI | SCK 12 / MISO 13 / MOSI 11 / CS 10; 8 MHz |
| GT911 | SDA 8 / SCL 4 / INT 3 / RESET 38 |
| LCD QSPI | CS 45 / SCK 47 / D0 21 / D1 48 / D2 40 / D3 39 / BL 1; 32 MHz |
| LCD RSTI | GPIO5 (modified board, enabled by default) |

[Pin definitions](firmware/RTAL_MIOSAURUS_V1_0_0_FINAL/PINS_JC4827W543.h) · [Schematic and limitations](schematic/README.md)

### Arduino build

| Setting | Recommended target configuration |
|---|---|
| Arduino IDE | 2.3.10 |
| Arduino-ESP32 | 3.3.11 |
| Board | ESP32S3 Dev Module |
| CPU | 240 MHz |
| Flash | 4 MB (32 Mbit), QIO |
| PSRAM | 8 MB, OPI |
| Partition | Huge APP (3 MB, no OTA) |
| USB Mode | USB-OTG (TinyUSB) |
| Libraries | LVGL 8.4.x, Arduino_GFX_Library, TAMC_GT911 |
| Upload speed | 921600, reduce if unreliable |

Diese Einstellungen sind das vorgesehene RTAL-Plattformprofil; vor dem Flashen die tatsächlich bestückte Flash-/PSRAM-Größe prüfen. Kein unabhängiger Rebuild mit exakt diesen Versionsständen durchgeführt. Den Sketch im gleichnamigen Ordner öffnen, alle `.cpp` / `.h` zusammen belassen. LVGL mit mitgelieferter `lv_conf.h` konfigurieren; Bibliotheksversionen für reproduzierbare Builds festhalten. Keine fertige BIN enthalten.

[Arduino sketch](firmware/RTAL_MIOSAURUS_V1_0_0_FINAL/RTAL_MIOSAURUS_V1_0_0_FINAL.ino) · [Firmware guide](firmware/README.md)

## Performance

| Historical development test | A avg | A max | i2s / short |
|---|---:|---:|---:|
| V0.13C FIX2 | 4.9–5.5 ms | ~27 ms cumulative | 0 / 0 |
| V0.14A Morph | 6.0–6.2 ms | 28.45 ms cumulative | 0 / 0 |
| V0.14B Reverb | ~6.72 ms | 8.117 ms | 0 / 0 |

Historische Entwicklungswerte, kein FINAL-Benchmark. 8 ms sind das rechnerische Blockbudget; Spitzen darüber sind möglich. Null I²S-Schreibfehler beweisen keine durchgängige Deadline-Einhaltung. Firmware-Serial-Ausgaben und der periodische Validation-Task sind abgeschaltet; interne Diagnosezähler bleiben aktiv.

## Documentation / downloads

- [German manual](docs/RTAL_MIOSAURUS_Handbuch_DE.pdf) · [English manual](docs/RTAL_MIOSAURUS_Manual_EN.pdf)
- [DSP architecture DE](docs/RTAL_MIOSAURUS_DSP_Architecture_DE.pdf) · [DSP architecture EN](docs/RTAL_MIOSAURUS_DSP_Architecture_EN.pdf)
- [MIDI CC reference](docs/RTAL_MIOSAURUS_MIDI_CC_Reference.pdf) · [Factory SD ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip)
- [Release notes](RELEASE_NOTES.md) · [Changelog](CHANGELOG.md) · [Validation](validation/README.md)
- [License](LICENSE) · [Credits and third-party notices](THIRD_PARTY_NOTICES.md)
