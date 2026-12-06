# AP-000 – Repository-Bereinigung und Konsolidierung

## AP-000.1 – Grow-Controller-Bereinigung

Status: in Arbeit

- [x] Lokalen Ausgangsstand auf Base erfassen.
- [ ] Arbeitsstand, Git-Historie und betroffene Homepage-Branches vollständig sichern und verifizieren.
- [ ] Veröffentlichte Grow-Controller-Stände und vier projektfremde Homepage-Branches vergleichen.
- [ ] Heruntergeladene Fertigungsunterlagen lokalisieren und endgültige Revision belegen.
- [ ] KiCad, Gerber/Bohrdaten, Stücklisten, Pinbelegungen, Archive, Prüfsummen, CI und Verweise abgleichen.
- [ ] Ausschließlich fehlende relevante Dateien gezielt übertragen.
- [ ] Bereinigung über Arbeitsbranches und Pull Requests vorbereiten und prüfen.
- [ ] Nach Sicherung und Verifikation vier benannte Homepage-Branches entfernen.

## Ausgangsstand

Host: Base. Original: `/media/d4sd1ng/AI-Data/Projects/grow_controller`.
Branch: `fix/restore-serial-sensor-readings-20261114`.
Commit: `dce3f3e0a2fe72f55c5bf6a64487eee5ea2f5e50`.
Remote: `https://github.com/d4sd1ng/grow_controller.git`.
Lokaler Arbeitsstand: 100 Löschungen, 2 Änderungen, 2 unversionierte Dateien.
Keine lokalen Änderungen automatisch übernehmen oder rückgängig machen.

## Änderungen und Prüfung

Fehlende todo.md nach ausdrücklicher Nutzerfreigabe im separaten AP-000-Arbeitsbranch angelegt.
Firmware, Fertigungsdaten und Originalarbeitsstand unverändert.
Technische Funktionstests: noch nicht ausgeführt; bisher ausschließlich Dokumentation.
Commits und Pull Requests: noch offen.

## Reihenfolge und Abnahme

AP-000.2 und AP-000.3 erst nach vollständigem Abschluss von AP-000.1.
Keine Design- oder Inhaltsänderungen. Keine Integration in main ohne erfolgreiche Tests.
Keine pauschale Konfliktauflösung mittels ours/theirs. Keine Löschung ohne vollständige, verifizierte Sicherung.

## Offene Prüfpunkte

Endgültige Fertigungsrevision und heruntergeladene Archive noch nicht verifiziert.
Veröffentlichter Stand und Sensorarchive noch nicht abschließend abgeglichen.
