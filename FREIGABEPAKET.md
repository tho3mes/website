## Freigabepaket WEB-CLEANUP-01
**Empfehlung:** FREIGABE DES BESTÄTIGTEN UMFANGS IM PR. 7 Offline-Tests sind grün; die manuelle Anwendung auf einen Shadow-Branch und der Merge sind noch offen.

### Argumente
1. Funktion: Ankündigungen entfernt, Wartungstexte und technische Befunde korrigiert; Release-Skript wieder importierbar. Nachweis: Shadow-Run.
2. Qualität: 11 ✅ / 1 ⚠️ / 0 ❌ in der Macher-Selbstprüfung; keine neuen Pakete oder Secrets; kein CI-Workflow in der einfachen Variante.
3. Risiko: falsche Projektannahme (H) und alte externe Links (M); deshalb kein Merge ohne Bestätigung. Rollback über vorherigen Pages-Commit.
4. Kosten: keine neue Laufzeitkomponente; Modellkosten nicht gemessen.

### Bestätigter Umfang
Am 03.12.2026 um 09:15 Uhr (Europe/Berlin) durch Thomas bestätigt: Wortmeldung (vier Seiten komplett), Wortwechsel und Zeichenatelier entfernen; Klarschiff privat behalten; Wortlaut mit Downloads/Automation behalten und alte Roadmap streichen.

### Shadow-Branch anwenden
ZIP dient der Sichtprüfung. Für einen Klon den Patch verwenden, damit Löschungen übernommen werden:
```sh
git switch -c shadow/WEB-CLEANUP-01-manuell
git apply --check WEB-CLEANUP-01-EINFACH.patch
git apply WEB-CLEANUP-01-EINFACH.patch
python3 -m unittest discover -s tests -v
git diff --check
git add -A
git commit -m "fix: website-Inhalte und technische Pflege bereinigen"
git push -u origin shadow/WEB-CLEANUP-01-manuell
```

### Nach Freigabe / offen
Merge auf `main` löst GitHub-Pages-Veröffentlichung aus; keine weiteren Echtsysteme. Offen: Weiterleitungen für alte Wortmeldung-URLs, Browser-/W3C-/HTTP-Test, unabhängiges Review. Separat nicht enthalten: .NET-Migration und `wortlaut-releases/README.md`.
