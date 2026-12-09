# Factory bank migration report

Original archive SHA-256: `d18766be986391c5f193b1d7bdaccbd1bf2e9c49c30956d30eb72bf050084f9f`

New SD archive SHA-256: `2713c740225316f021e770f4c63a19178d2c96d03f5c371a12019b54ff2000cd`

128/128 original headers, CRCs, parameter ranges and performance flags passed. 128/128 V2 payloads retain the original name, 44 float values, flags, reserved bytes and two modulation amounts byte-for-byte; only four reverb defaults were inserted after the original values. Header version 2, payload 240 bytes, total 256 bytes; CRC32 is over the payload. Removed LAST_SLOT.bin, MIDI_CFG.bin, MIDI_LEARN.bin. No Glide retuning or individual reverb programming. Audible results must be checked on the instrument.
