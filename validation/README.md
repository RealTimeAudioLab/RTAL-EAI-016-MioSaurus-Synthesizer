# Validation

Run `python validation/validate_presets.py` from repository root (Python 3). Optionally pass `--original path/to/original-sd.zip` to prove migration. `FIRMWARE_SHA256.txt` lists all unchanged source and splash assets; run `sha256sum -c validation/FIRMWARE_SHA256.txt` from root on platforms supporting that command.

This is static file validation, not an Arduino build or device test. The internal profiling counters remain active in V1.0.0; the serial output and periodic diagnostic task are absent. A measured performance revision would require a separate firmware build and hardware acceptance.

See [known DSP findings](KNOWN_ISSUES.md) before treating this release as functionally validated.
