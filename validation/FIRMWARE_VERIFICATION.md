# Firmware regression check — Audit Fix 1

Compared the supplied repository archive with the staged FIX1 directory. All 19 code/splash files matched byte-for-byte; only the two Markdown files inside the firmware sketch folder were updated. The `.ino` file matches its enclosing folder. SHA256 list: [FIRMWARE_SHA256.txt](FIRMWARE_SHA256.txt).

The repository intentionally retains the historical source comments (including internal project aliases), because changing them would break the source hash. Public README/SD instructions were rewritten. Firmware serial logging and the periodical validation task remain disabled. Internal diagnostic timing/counters are unchanged. See [known findings](KNOWN_ISSUES.md). No compile, flash or hardware test was executed.
