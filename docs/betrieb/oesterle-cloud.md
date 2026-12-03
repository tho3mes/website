# Betriebsdoku: oesterle.cloud
**Zweck:** Statische Projektseite für Wortlaut-Downloads, privaten Klarschiff-Hinweis, Rechtliches und Kontakt (Kritikalität M).
**Owner:** Thomas Oesterle · **Paket:** WEB-CLEANUP-01 · **Stand:** 2026-12-03 · **Umfang bestätigt:** 03.12.2026 09:15 Europe/Berlin · **Merge:** offen

## Trigger
GitHub Pages nach Push/Merge auf `main`; Release-Bot täglich `23 4 * * *`, manuell und per `repository_dispatch`; Tests lokal mit Python.

## Inputs
Öffentliches `tho3mes/website` und Release-Metadaten aus `tho3mes/wortlaut-releases`; keine Datenbank, Formulare oder Trackingdaten.

## Outputs
Statische Seiten/Sitemap auf GitHub Pages; Release-Bot aktualisiert nur markierte Neuigkeiten, `softwareVersion`, CSP-Hash und Sitemap-Daten.

## Schreibende Schritte
WEB-CLEANUP-01: keine Live-Schreibung. Nach Freigabe/Merge: Pages-Deployment. `neuigkeiten`: Commit/Push mit `contents: write`. Die einfache Variante enthält keinen zusätzlichen CI-Workflow; Tests werden lokal ausgeführt.

## Betrieb und Störungen
Monitoring über den Release-Workflow und lokale Tests; nach Merge Startseite und Downloads prüfen. Bei Linkfehlern `python3 -m unittest discover -s tests -v`; bei CSP-Fehlern Hash-Erneuerung in `tools/neuigkeiten.py` prüfen, nie `unsafe-inline`; bei Python-Syntaxfehlern Vorspann vor `#!/usr/bin/env python3` prüfen.

## Risiken und Grenzen
Kein Browser-/W3C-/HTTP-/Mobiltest im Offline-Lauf. Weiterleitungsbedarf alter Wortmeldung-URLs offen. App-.NET-Migration und öffentliches Release-README sind nicht Bestandteil.

## Rollback
Vorherigen Website-Commit erneut über GitHub Pages bereitstellen und Tests erneut ausführen; Release-Bot bei Bedarf pausieren.
