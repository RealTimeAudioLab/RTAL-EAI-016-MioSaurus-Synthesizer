# RTAL MioSaurus Synthesizer

[English](README.md) | [Deutsch](README_DE.md)

**RealTimeAudioLab · RTAL-EAI-016 · Firmware V1.0.0 FINAL**

![MioSaurus](docs/images/00_MIOSAURUS_HERO.jpg)

Standalone mono and two-note paraphonic virtual-analog synthesizer on ESP32-S3, combining subtractive synthesis, touchscreen control and native USB MIDI input.

> [!IMPORTANT]
> FIX1 is a repository revision. Renewed static inspection found two unresolved DSP issues (PARA2 pitch targets and global LFO timing). See [Known Issues](validation/KNOWN_ISSUES.md); firmware is unchanged.

## Sound demo

https://github.com/user-attachments/assets/e4182e42-5c0f-431b-ac0a-019e10d87a53

## Highlights

| Area | Implementation |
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

## Quick start

1. Connect the DAC and MIDI circuitry according to the [schematic](schematic/Schaltplan_MioSaurus_V1.0.1.pdf); start with low listening volume.
2. Extract the [factory SD ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip) and copy `RTAL_MIOSAURUS` to the card root. Back up existing patches first.
3. Power on, wait for the splash, and set the receive channel in MIDI (default CH1; OMNI optional).
4. Select P000 and press LOAD; play a note. With no valid preset the INIT sound remains playable; saving requires SD.
5. Shape OSC, FILTER, F-ENV and A-ENV, then add MOD and FX.

## Signal flow and realtime architecture

![Signal flow](docs/images/12_SIGNAL_FLOW_V3.png)

![Realtime architecture](docs/images/15_REALTIME_CORE_MAP.png)

MONO selects a target note by priority. PARA2 is intended to assign up to two notes to the main oscillators while sharing the filter and envelopes. GLIDE displays nominal settling time (99.9% frequency convergence): OFF or approximately 3 ms to 3 s. CC78 and stored values remain normalized. The first note after silence starts without glide.

The three effect returns are added to the dry signal; reverb also receives 0.18 × (delay L + delay R). MASTER precedes the effects; existing tails may persist. High returns can increase output saturation.

## Touch interface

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

> Some GUI photographs are from development builds; V1.0.0 displays GLIDE as time.

## Modulation and MIDI

![Modulation map](docs/images/13_MODULATION_MAP.png)

CC1 adds up to 0.5 to the signed LFO-to-filter depth (clamped to −1…+1). Even with LFO→FLT at zero, the wheel introduces filter motion. No vibrato or direct PWM control. PWM, velocity and channel aftertouch are configured separately.

| CC | Function |
|---:|---|
| 1 | Modwheel |
| 32 = 0 | B0 (31 synth parameters) |
| 32 = 1 | B1 (17 FX + 8 performance targets) |
| 32 = 2–127 | Ignored |
| 120 / 123 | Panic |

These four CC numbers are reserved from Learn. Mappings persist separately per bank. DIN and USB share receive-channel and bank logic. USB Host, active MIDI message output and dedicated CC64 sustain are not implemented in V1.0.0.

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

All 128 presets were migrated losslessly to V2. Original 44 parameters and performance data are byte-identical; four reverb defaults were added (VOL 0, SIZE 45%, DECAY 42%, DAMP 50%). No musical retuning was applied. PC 0–127 directly addresses P000–P127; the last PC of a burst is loaded after 45 ms of quiet. LOAD applies the target, SAVE writes the loaded slot, AS writes the selected target.

[SD ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip) · [Preset list](sdcard_content/PRESET_LIST.csv) · [Validation](validation/PRESET_VALIDATION.md)

## Hardware and installation

| Board front | Board rear |
|---|---|
| ![Front](images/hardware/JC4827W543_Front.jpg) | ![Rear](images/hardware/JC4827W543_Rear.jpg) |
| ![RSTI modification](images/hardware/JC4827W543_GPIO5_RSTI_Mod.jpg) | ![GPIO expansion photograph](images/hardware/JC4827W543_GPIO_Expansion_Mod.jpg) |

JC4827W543 with NV3041A QSPI LCD, GT911 and microSD. External I²S DAC and proper MIDI input circuitry required. The development board has a GPIO5→220 Ω→RSTI modification (R10/C35 junction; R25 removed). GPIO5 is open-drain LOW for 50 ms, followed by 150 ms release delay. R10/C35 remain fitted. The GPIO expansion photograph documents the development board, not a required multi-controller feature of MioSaurus V1.0.0. Verify PCB revision and nets, disconnect power before soldering; do not connect directly to DIN or RS-232 voltages.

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

This is the intended RTAL platform profile; confirm actual flash/PSRAM fitted before flashing. An independent rebuild with these exact versions was not performed. Open the sketch inside its matching directory, keep sibling `.cpp` / `.h` files together, and configure LVGL with the supplied `lv_conf.h`. Record actual library versions for reproducibility. No ready-to-flash BIN is included.

[Arduino sketch](firmware/RTAL_MIOSAURUS_V1_0_0_FINAL/RTAL_MIOSAURUS_V1_0_0_FINAL.ino) · [Firmware guide](firmware/README.md)

## Performance

| Historical development test | A avg | A max | i2s / short |
|---|---:|---:|---:|
| V0.13C FIX2 | 4.9–5.5 ms | ~27 ms cumulative | 0 / 0 |
| V0.14A Morph | 6.0–6.2 ms | 28.45 ms cumulative | 0 / 0 |
| V0.14B Reverb | ~6.72 ms | 8.117 ms | 0 / 0 |

Historical development readings, not a FINAL benchmark. The calculated block budget is 8 ms; peaks above it occurred. Zero I²S write errors do not establish deadline compliance. Firmware serial logging and the periodic validation task are disabled; internal counters remain active.

## Documentation / downloads

- [German manual](docs/RTAL_MIOSAURUS_Handbuch_DE.pdf) · [English manual](docs/RTAL_MIOSAURUS_Manual_EN.pdf)
- [DSP architecture DE](docs/RTAL_MIOSAURUS_DSP_Architecture_DE.pdf) · [DSP architecture EN](docs/RTAL_MIOSAURUS_DSP_Architecture_EN.pdf)
- [MIDI CC reference](docs/RTAL_MIOSAURUS_MIDI_CC_Reference.pdf) · [Factory SD ZIP](sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip)
- [Release notes](RELEASE_NOTES.md) · [Changelog](CHANGELOG.md) · [Validation](validation/README.md)
- [License](LICENSE) · [Credits and third-party notices](THIRD_PARTY_NOTICES.md)
