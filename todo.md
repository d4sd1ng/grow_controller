# AP-000 – Repository-Bereinigung und Konsolidierung

## AP-000.1 – Grow-Controller-Bereinigung

Status: blockiert

- [x] Lokalen Ausgangsstand auf Base erfassen.
- [x] Lokalen Arbeitsstand und Git-Historien beider Repositorys sichern und verifizieren.
- [ ] Vor Branchlöschungen Sicherungsumfang einschließlich benötigter GitHub-Artefakte abschließend prüfen.
- [x] Veröffentlichte Grow-Controller-Stände und vier projektfremde Homepage-Branches vergleichen.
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
Lokaler Ausgangsstand: 100 fehlende versionierte Dateien, 2 Änderungen, 2 unversionierte Dateien.
Auf Nutzeranweisung alle 100 Dateien aus lokalem HEAD wiederhergestellt und bytegenau geprüft.
Die zwei Änderungen und zwei unversionierten Dateien blieben per SHA256 nachweislich unverändert.
Keine lokalen Änderungen automatisch übernehmen oder rückgängig machen.

## Änderungen und Prüfung

Fehlende todo.md nach ausdrücklicher Nutzerfreigabe im separaten AP-000-Arbeitsbranch angelegt.
Fehlende Originaldateien auf ausdrückliche Nutzeranweisung wiederhergestellt; vorhandene lokale Änderungen unverändert.
KiCad-9.0.2-Prüfungen an Kopien der lokalen Quellen ausgeführt; Ladefehler und DRC-Befunde im Prüfbericht dokumentiert. Keine CAD-Reparatur.
Commits: siehe Branch `ap-000/grow-controller-audit`. Entwurfs-PR: https://github.com/d4sd1ng/grow_controller/pull/20 .

## Reihenfolge und Abnahme

AP-000.2 und AP-000.3 erst nach vollständigem Abschluss von AP-000.1.
Keine Design- oder Inhaltsänderungen. Keine Integration in main ohne erfolgreiche Tests.
Keine pauschale Konfliktauflösung mittels ours/theirs. Keine Löschung ohne vollständige, verifizierte Sicherung.

## Offene Prüfpunkte

C3-Download entspricht veröffentlichtem Grow-Controller-Featurebranch; gemeinsamer Inhalt des Homepage-Archivs nur in Exportzeitstempeln abweichend.
Sensor-CAM-ZIP unverändert übertragen; 9 CAM-Prüfsummen und Quellhash gegen main geprüft.
Maßgeblicher Stand durch Nutzer geklärt: lokaler Arbeitsstand auf Base. PCB/CAM-Dateien sind wiederhergestellt. Technischer Blocker bleibt: lokale C3-Quelle kann nicht geladen werden. Historische Archive ersetzen den lokalen Stand nicht.
Prüfbericht: [AP-000.1](docs/AP-000.1-audit.md).

CI blockiert: GitHub startet Job wegen einer Abrechnungsblockade des Kontos nicht (Lauf 47689796180). Kein Merge.

## Fortsetzung nach Wiederherstellung

- [x] Maßgebliche lokale C3-Änderungen zusätzlich unverändert in separatem Branch sichern: PR #21, Commit 3533464.
- [x] Lokalen C3-Inhalt prüfen: keine Pads/Leiterbahnen in Haupt-PCB, leere CAM-Nutzdaten; Nachweise im Prüfbericht.
- [ ] Umfang klären: reine unveränderte Bestandssicherung/Bereinigung oder zusätzlich ausdrücklich beauftragte CAD-Fertigstellung.

Keine CAD-Inhalte, Anschlüsse oder Layouts eigenständig ergänzt. Vier Homepage-Branches und fremder Workflow bleiben bis zur Klärung bestehen.
