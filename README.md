# oesterle.cloud

Statische Seite ohne Build, CMS oder Tracking auf GitHub Pages.

## Umfang
- Veröffentlicht: Wortlaut, Downloads, Release-Historie und drei Ratgeber.
- Privat: Klarschiff, ohne Download oder Veröffentlichungszusage.
- Entfernt: nicht mehr weitergeführte Ankündigungen einschließlich Seiten, Sitemap und projektspezifischem CSS/JS.

## Leitlinien
Nur prüfbare Angaben, keine langfristigen Roadmaps und keine Rechtsgarantien. oneAI und Mistral nur so lange priorisiert nennen, wie Wortlaut sie unterstützt. Kontakt: feedback@oesterle.cloud. Ko-fi-Hinweis: Karten-/Bankdaten werden nicht empfangen; Name, Nachricht und Betrag können sichtbar sein.

## Technik
Jede Seite nutzt `object-src 'none'`. Inline-JSON-LD wird per SHA-256-Hash in `script-src` erlaubt, nie durch `unsafe-inline`. Interne Links, Assets und Sitemap werden getestet. Mobile Navigation wird nicht ausgeblendet. Python-Dateien beginnen ohne Code-Graph-Vorspann direkt mit dem Shebang.

## Wortlaut-Releases
`.github/workflows/neuigkeiten.yml` läuft täglich, manuell und per `repository_dispatch`. `tools/neuigkeiten.py` aktualisiert nur markierte Blöcke, `softwareVersion`, CSP-Hash und Sitemap-Daten; der Workflow hat `contents: write`.

## Prüfung und Betrieb
```sh
python3 -m unittest discover -s tests -v
```
Betrieb: `docs/betrieb/oesterle-cloud.md`. Änderungen: `CHANGELOG.md`. Die manuelle Variante enthält keinen zusätzlichen CI-Workflow; Tests werden lokal ausgeführt.

- [x] Impressum und lokale Schriften mit OFL
- [x] Domain in `CNAME` geprüft: `oesterle.cloud`
