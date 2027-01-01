# Fertigungsprüfung 01.01.2027 — aktuelle Schraubklemmen-Revision

Basis develop 55b96c1caec677a2e25847b56bb916c5711521cd. KiCad CLI 10.0.8, zugehörige Footprint-Bibliotheken aus develop.

| Board | Git-Blob | DRC-Verstöße | Offene Verbindungen | Status |
| --- | --- | ---: | ---: | --- |
| Sensor | 837bfb6cb4164109826921bda4fb99a3bb27dcaf | 0 | 0 | CAM-Test bestanden, keine Bestellfreigabe |
| C3 | b4f6af976476a2d1df0b7304568227e70fd5b33b | 0 | 99 | Nicht geroutet, keine Bestellfreigabe |

Sensor: sieben Gerber-Lagen und separate PTH-/NPTH-Excellon-Dateien erfolgreich mit KiCad exportiert. Diese sind ein CAM-Test, keine Bestellfreigabe. Die acht Modul-Befestigungsbohrungen sind laut BOM vorläufig; Lochabstände und mechanischer Freiraum der realen PH4502C- und CQRSENTDS01-Module müssen bestätigt werden. Der pH-10k/20k-Teiler ist im PCB enthalten; Kalibrierung/Schaltplan müssen dem tatsächlichen Aufbau entsprechen.

C3: aktuelle Platzierung besitzt sechs Pumpenkanäle, aber eine einzige Lüfterleistungsstufe; die aktuelle Firmware sieht zwei getrennte Lüftergruppen vor. Der aktuelle Schaltplan/Footprint-Stand muss mit bestätigter Bestückungsart und beiden Lüftergruppen abgeglichen, geroutet und erneut geprüft werden. Keine ältere Gerberdatei als aktuelle Revision ausgeben.

Keine physischen Bauteile vermessen; keine PCB-Datei als freigegeben umbenannt; keine Hardwareausgänge aktiviert.
