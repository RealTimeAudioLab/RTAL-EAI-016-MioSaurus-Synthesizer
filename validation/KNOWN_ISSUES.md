# Static review findings — V1.0.0 FINAL

The source was intentionally not changed in repository Audit Fix 1. The following two functional risks were found on renewed inspection. They require a separate hardware-tested firmware revision; do not treat the repository revision as resolving them.

## A. PARA2 pitch targets

`Z_MiosaurusAudio.cpp`: `setParaphonicNotes()` calculates independent `targetFreq2` and `targetSubFreq`. However, `updateParams()` overwrites `targetFreq2` with `targetFreq * osc2Ratio` while the gate is active. `updateGlide()` also sets or slews `currentFreq2` to `targetFreq * osc2Ratio` and `currentSubFreq` to `targetFreq * 0.5f`, irrespective of PARA2's independently selected notes. `process()` uses those current values for active second/sub voices. Thus the intended two-note intervals and lowest-note sub tracking are not preserved by these paths. This is a source-level finding, not a new listening measurement.

**Test:** with FX off, PARA2 active, oscillator detune zero and Glide OFF, hold C3 and G3; isolate each oscillator and SUB in turn. Verify frequencies for both priority orders. Repeat with Glide enabled and overlapping notes. Proposed future repair: preserve independent targets in PARA2, retain mono detune/sub semantics, and regression-test single-note unison and release transitions.

## B. Global modulation LFO timing

`Z_MiosaurusAudio.cpp`: `SimpleLFO::updatePhaseInc()` calculates rateHz/sampleRate, and the synth calls `pwmLfo.setSampleRate(32000)`. `processControlLfo()` advances the oscillator once per `CONTROL_INTERVAL=32` audio samples and interpolates between successive values, so the steady-state phase advance is at 1/32 of the nominal requested rate (except where phase increment/rate clamps intervene). The flanger has a separate LFO processed per sample. This affects the global PWM and filter LFO; clock-synced nominal divisions may also run too slowly.

**Test:** at nominal 1 Hz with filter LFO clearly audible, record at least two cycles and measure the actual period. Test external clock at 120 BPM with quarter-note division. Proposed future repair: use an effective control-rate timebase or advance phase by 32 sample increments, preserving interpolation and sync reset; validate phase/rate and audible modulation.

## Other open checks

- Exact build toolchain and library versions; board flash capacity and electrical interfaces; USB device functionality on host; long-run audio deadlines. No Arduino build or hardware test was executed for this audit.
- Internal profiling remains active despite removal of serial output and periodic validation task. Do not equate silent logging with absence of timing overhead.
- The original source includes historical comments. They were left untouched to maintain the firmware hash. Copyright/provenance of code and assets must be confirmed by the repository owner.
