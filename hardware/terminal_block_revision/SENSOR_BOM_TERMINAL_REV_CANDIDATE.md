# Sensorplatine – Stückliste Schraubklemmen-Revision (Entwurf)
Stand: 30.11.2026. Quelle: sensor_terminal_routing_CANDIDATE_NOT_FOR_ORDER.kicad_pcb, Blob 837bfb6cb4164109826921bda4fb99a3bb27dcaf; Werte aus SENSOR_PCB_BOM_REV_A.md. Alle 31 Footprints abgeglichen. Keine Fertigungsfreigabe.

| Position | Menge | Ausführung | Status |
|---|---:|---|---|
| K1–K3 | 3 | Same Sky TB004-508-12BE, 12-polig, 5,08 mm | Kandidat, reale Passung offen |
| K4 | 1 | Same Sky TB004-508-02BE, 2-polig, 5,08 mm | Kandidat, reale Passung offen |
| U_ESP32 | 1 | Vorhandenes ESP32 DevKit, 30 Pins | Steckmodul |
| U_ESP32-Aufnahme | 2 | Buchsenleiste 1×15, 2,54 mm, THT | Steckhöhe prüfen |
| U_ADS1115 | 1 | Vorhandenes ADS1115-Modul, 10 Pins | Steckmodul |
| U_ADS1115-Aufnahme | 1 | Buchsenleiste 1×10, 2,54 mm, THT | Artikel offen |
| R_PH_TOP | 1 | 10 kΩ, axial THT, 7,62 mm | Wert laut bisheriger BOM |
| R_PH_BOTTOM | 1 | 20 kΩ, axial THT, 7,62 mm | Wert laut bisheriger BOM |
| R_DHT1–3 | 3 | 4,7 kΩ, axial THT, 7,62 mm | bedingt, Modul prüfen |
| R_DS18 | 1 | 4,7 kΩ, axial THT, 7,62 mm | Wert laut bisheriger BOM |
| R_RGB_R/G/B | 3 | 220 Ω, axial THT, 7,62 mm | LED-Daten prüfen |
| R_I2C0/1_SDA/SCL | 0 | 4 unbestückte Widerstandspositionen (DNP) | nicht bestellen |
| H1–H4 | 4 | NPTH Ø3,2 mm | Trägerplatinenbefestigung |
| H5–H12 | 8 | NPTH Ø3,2 mm | vorläufige Modulbefestigungen |
| Messmodul pH | 1 | PH4502C mit BNC | mechanisch vorgesehen, vorhandenes Modul |
| Messmodul TDS | 1 | CQRobot CQRSENTDS01 | mechanisch vorgesehen, vorhandenes Modul |
| Modul-Abstandshalter | 8 | M3 | Höhe und Gewindeart noch offen |
| Platinen-Abstandshalter | 4 | M3 | Höhe und Gewindeart noch offen |
| Modulbefestigung | 8 | M3-Schrauben | Länge abhängig von Abstandshalter |
| Platinenbefestigung | 4 | M3-Schrauben | Länge abhängig von Gehäuse |

19 elektrische Footprints, 12 Montagebohrungen; keine Phoenix-Stecker, keine SMD-Bestückung auf der Trägerplatine. DRC 0 für den vorherigen Blob 03335db74a6e7ae5dd0795b0d805454e8f35c016 (https://github.com/d4sd1ng/homepage/actions/runs/46160979728); der neue Blob mit Modulbohrungen ist noch nicht abschließend geprüft. Modul-Lochbilder und Anschlussfreiräume vorläufig, reale Passung und elektrische Verifikation offen. Keine Preise oder Verfügbarkeit verifiziert. Keine Fertigungsfreigabe.
