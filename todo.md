# AP-000 – Repository-Bereinigung und Konsolidierung

## AP-000.1 – Grow-Controller-Bereinigung

Status: geprüft (AP-000.1); in Arbeit (AP-000.2)

- [x] Lokalen Ausgangsstand auf Base erfassen.
- [x] Lokalen Arbeitsstand und Git-Historien beider Repositorys sichern und verifizieren.
- [x] Vor Branchlöschungen Inhalte vollständig sichern, Wiederherstellung und Remote-Archivtags verifizieren.
- [x] Veröffentlichte Grow-Controller-Stände und vier projektfremde Homepage-Branches vergleichen.
- [x] Downloads abgleichen und maßgeblichen lokalen Stand einschließlich vorhandener Fertigungsbefunde identifizieren und sichern.
- [x] KiCad, Gerber/Bohrdaten, Stücklisten, Pinbelegungen, Archive, Prüfsummen, CI und Verweise abgleichen.
- [x] Fehlendes historisches Sensor-CAM-Archiv gezielt sichern; keine ältere Revision als aktuellen Stand übernehmen.
- [x] Bereinigung über Arbeitsbranches und Pull Requests prüfen; Homepage-PR #128 integriert.
- [x] Vier benannte Hardware-Branches nach Sicherung/Verifikation entfernen; Inhalte als gleichnamige Archivtags erhalten.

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

## Abschluss AP-000.1 und Fortsetzung

Repository-Bereinigung abgeschlossen: Homepage-PR #128, Merge 342b4513a9ae93f463e16465f939e53c0960cebc.
Workflow aus main entfernt; Homepage-Dateibaum unverändert; kein Deployment für den Bereinigungsmerge.
Archivtags und bisherige Fertigungsdownload-URLs nach Branchentfernung verifiziert.
CAD-Fertigstellung bleibt außerhalb AP-000; dokumentierte Fertigungsbefunde unverändert.

AP-000.2: in Arbeit. Historische Branchentscheidungen umsetzen; tools/detail_pages vollständig archivieren.
AP-000.3: offen; erst nach AP-000.2 nativer Merge in den bereinigten Integrationsbranch.
