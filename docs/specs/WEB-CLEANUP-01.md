# Spec WEB-CLEANUP-01 – oesterle.cloud bereinigen

**Kernaussage:** Die Website wird auf Wortlaut, Klarschiff als privaten Test und rechtliche/Kontaktseiten reduziert; belegte technische Fehler werden ohne Live-Zugriff korrigiert.

## SCQ
Situation: Release-Automation und Live-Stand funktionieren. Complication: Alte Ankündigungen und CSP-/HTML-/Navigationsfehler bleiben bestehen. Question: Was ist der schlanke veröffentlichbare Stand? Answer: Dieses getestete Shadow-Paket ohne Ausbau.

## Bestätigter Umfang
Thomas hat am 03.12.2026 um 09:15 Uhr (Europe/Berlin) ausdrücklich bestätigt: Wortmeldung inklusive aller vier Seiten, Wortwechsel und Zeichenatelier werden entfernt. Klarschiff bleibt privat ohne „Coming soon“. Wortlaut bleibt mit Downloads, Automation und Ratgebern. Merge und Live-Veröffentlichung bleiben offen.

## Ziel / Nicht-Ziel
Ziel: Inhalte und belegte Fehler bereinigen, Offline-Tests und Doku ergänzen. Nicht-Ziel: kein Redesign, CMS, Tracking, .NET-/App-Umbau, Release-Repo, Merge oder Deployment.

## Abnahmekriterien
1. Drei Ankündigungen und vier Wortmeldung-Seiten sind entfernt; keine internen Restlinks.
2. Klarschiff und Wortlaut haben neue Wartungs-/Datenflusstexte; Downloads und Release-Marker bleiben.
3. Sitemap, interne Links und Assets sind konsistent.
4. CSP enthält `object-src 'none'` und korrekte JSON-LD-Hashes, nie `unsafe-inline`.
5. Mobile Navigation, `noscript`, Kontaktfragmente und 404-Metadaten sind korrigiert.
6. Offline-Tests sind grün; Release-Automation ist importierbar und erneuert JSON-LD-Hashes idempotent.
7. Spec, Betrieb, Shadow-Run, Selbstprüfung und CHANGELOG liegen bei.

## Schnittstellen / Daten
Öffentlicher Website-Code und Projekttexte, Datenklasse A für diesen technischen Umfang; keine Secrets oder neuen APIs. Geändert: HTML/CSS/JS, Sitemap, README und `tools/neuigkeiten.py`. Neu: lokale Tests und Doku; optionaler CI-Workflow ist in der einfachen manuellen Variante nicht enthalten. Gelöscht: vier Dateien unter `wortmeldung/`.

## Plan und Risiken
Inhalte → Technik → Automation → Tests/Doku. Bestätigter Umfang; verbleibende Risiken sind alte externe Links und Browserverhalten (M). Merge nur mit separater Freigabe.

## Rollback / Kosten
Vor Merge kein Eingriff; danach vorherigen Pages-Commit erneut veröffentlichen. Keine neuen Laufzeitkosten oder Pakete; Modellkosten nicht gemessen.
