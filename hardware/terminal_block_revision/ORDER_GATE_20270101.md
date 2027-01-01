# Fertigungsprüfung 01.01.2027 — aktuelle Schraubklemmen-Revision

Basis develop 55b96c1caec677a2e25847b56bb916c5711521cd. KiCad CLI 10.0.8, zugehörige Footprint-Bibliotheken aus develop.

| Board | Git-Blob | DRC-Verstöße | Offene Verbindungen | Status |
| --- | --- | ---: | ---: | --- |
| Sensor | 837bfb6cb4164109826921bda4fb99a3bb27dcaf | 0 | 0 | CAM-Test bestanden |
| C3 vorherige Platzierung | b4f6af976476a2d1df0b7304568227e70fd5b33b | 0 | 99 | Überholt als Layout-Kandidat; bleibt unverändert |
| C3 neuer gerouteter 2-Fan-Kandidat | 2295190b134a2a09a8fc22f1d48ae87373960ee8 | 0 | 0 | CAM-Test bestanden |

Die neuen CAM-Archive und DRC-Berichte liegen in manufacturing_review/. Sie enthalten je 7 Gerber-Lagen, separate PTH-/NPTH-Excellon-Dateien, Gerber-Job und Warnhinweis. **Keine Bestellfreigabe.**

## Sensor

179 x 115 mm, unveränderter aktueller Sensor-Entwurf. Acht Modul-Befestigungsbohrungen sind laut BOM vorläufig; Lochabstände und mechanischer Freiraum der realen PH4502C- und CQRSENTDS01-Module müssen bestätigt werden. Der pH-10k/20k-Teiler ist im PCB enthalten; Kalibrierung/Schaltplan müssen dem tatsächlichen Aufbau entsprechen.

## C3

160 x 116 mm, 2 Lagen, 49 Footprints, 919 Tracks, 70 Vias. Geroutet aus der aktuellen Terminal-Platzierung unter Wiederverwendung kompatibler interner Leiterbahnen des vorangegangenen Entwurfs, mit neuem Anschlussrouting. Zwei Lüftergruppen passend zur Firmware PCA9685 OUT6/OUT7: gleicher vorhandener MOSFET-Treiberschaltkreis für zweite Gruppe. Die bisherigen K1/K2/K3-Netze bleiben unverändert bis auf die vorher unbeschalteten K1.11/K1.12 und PCA Pin 13. K1.9=FAN1_SW, K1.10=+12V, K1.11=FAN2_SW, K1.12=+12V. K2 Paare 1/2 bis 11/12: +12V/M1_SW bis +12V/M6_SW.

Netzprüfung: alle ursprünglichen Pad-Netze mit dem Platzierungs-Blob verglichen, exakt drei bewusste Änderungen; sechs Pumpenausgänge und zweite Lüfterstufe separat gegen PCA/Gate/MOSFET/Diode/Klemmen geprüft. KiCad 10 DRC 0/0 mit echter Footprintbibliothek; kein ERC-Schematic-Parity-Test, da kein vollständiger passender Schaltplan für diese Revision belegt. Kupferbreiten, Strombelastbarkeit und gemeinsame Versorgung/Fan-Lasten sind keine durch DRC geprüften elektrischen Freigaben. Der aktuelle C3-Nachbau verwendet weiterhin die bestehenden SMD-Bauteile; eine THT-Umkonstruktion ist nicht enthalten. Die vorher als Reserve vorgesehenen beiden K1-Kontakte werden für zweite Lüfterstufe belegt. Keine Hardwareausgänge aktiviert.

## Offene Freigabepunkte

- Mechanische reale Modul-/Klemmenmaße, Passung und Anschlussorientierung bestätigen.
- Vollständigen, mit dieser Revision synchronen Schaltplan mit ERC/Netzparität prüfen; C3 12-V-Versorgung, Strompfade, Bauteilwerte/Bestückungsart und die beiden Lüfterlasten bestätigen.
- CAM-Prüfarchive erst nach den belegten Freigabepunkten als Bestelldaten kennzeichnen. Keine älteren Phoenix-Gerber als aktuelle Schraubklemmenrevision ausgeben.
