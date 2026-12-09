# Repository-Aktualisierung — Audit Fix 1

1. Vor dem Austausch Repository sichern. Das vollständige Archiv enthält den vorgesehenen neuen Dateibaum. Inhalte des obersten Ordners in das bestehende Repository übernehmen (nicht als zusätzlicher Unterordner). Git-Metadaten und lokale Änderungen erhalten.
2. Veraltete `sdcard_content/sdcard_content.ZIP` entfernen; neuer Name: `sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip`. Drei identische Bildduplikate wurden entfernt: `02_OSC_MORPH_PWM.jpg`, `04_FILTER_ENVELOPE.jpg`, `05_AMP_ENVELOPE.jpg`; ebenso das obsolete `12_SIGNAL_FLOW.png` (unter `docs/images`). Alte `gitkeep`-Platzhalter können entfernt werden.
3. Die ergänzten PDF-Handbücher, MIDI-Referenz und DSP-Analyse unter `docs` übernehmen. Die beiden README-Dateien im Root und die neuen Unterordner-READMEs ersetzen.
4. Release-Assets auf GitHub gesondert pflegen: SD-ZIP bei Bedarf ersetzen; Firmware ist weiterhin V1.0.0, kein neuer Funktionsstand. Die Archivprüfung bestätigt nicht die live hinterlegten Release-Assets oder die Sound-Demo.
5. Vor einer Freigabe als vollständig funktionsvalidierte Version die [offenen DSP-Befunde](validation/KNOWN_ISSUES.md) prüfen; die beiden Punkte sind in FIX1 nicht repariert.

Bei bestehenden SD-Karten niemals Benutzerdaten ungesichert überschreiben. Die V2-Factory-Presets entsprechen den alten Werten plus Reverb-Defaults.
