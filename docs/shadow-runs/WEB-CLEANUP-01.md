# Shadow-Run WEB-CLEANUP-01
**Ergebnis:** 7 Offline-Tests erfolgreich (`wasSuccessful=True`), keine Netz- oder Live-Schreibung.
**Stand:** 2026-12-03

Befehl für lokal/CI: `python3 -m unittest discover -s tests -v`. In der Sandbox lief dieselbe Suite prozessintern, da Teilprozesse nicht unterstützt werden.

Geprüft: Umfang/Löschungen, interne Links/Assets/Fragmente, Sitemap/Datumswerte, CSP/JSON-LD/JSON-Syntax/Inline-Styles, `noscript`, Kontaktfragmente, mobile/reduzierte Bewegung, 404, Wortlaut-Downloadtexte und Marker, Python-Import und CSP-Hash-Erneuerung/Idempotenz, CI/Doku.

Zusatzfund und Korrektur: `tools/neuigkeiten.py` enthielt einen ungültigen Code-Graph-Vorspann mit `---` vor dem Shebang. Der Vorspann wurde entfernt; Import und Hash-Test sind grün.

Ein vorgelagerter Sitemap-Test war zunächst durch einen Fehler im neuen Testcode rot (Wurzel-URL nicht auf `index.html` abgebildet). Nach Testkorrektur laufen alle 7 Tests grün.

Nicht geprüft: Browser/Mobil, W3C am Testdeployment, echte HTTP-Header/Live-Links, Release-Binärdateien/Signaturen. Der Umfang wurde am 03.12.2026 um 09:15 Uhr (Europe/Berlin) bestätigt; unabhängiges Architekt-Review bleibt offen. `git apply --check` muss bei der manuellen Anwendung noch ausgeführt werden.
