# Sensorplatine – Stückliste Schraubklemmen-Revision (Entwurf)
Stand: 02.01.2027. Quelle: sensor_terminal_routing_CANDIDATE_NOT_FOR_ORDER.kicad_pcb, Blob 837bfb6cb4164109826921bda4fb99a3bb27dcaf; Werte aus SENSOR_PCB_BOM_REV_A.md. Alle 31 Footprints abgeglichen. Keine Fertigungsfreigabe.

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
| H5–H12 | 8 | NPTH Ø3,2 mm | bestätigte Modulbefestigungen |
| Messmodul pH | 1 | PH4502C mit BNC | Lochbild vom Nutzer bestätigt, vorhandenes Modul |
| Messmodul TDS | 1 | CQRobot CQRSENTDS01 | Lochbild vom Nutzer bestätigt, vorhandenes Modul |
| Modul-Abstandshalter | 8 | M3 | Höhe und Gewindeart noch offen |
| Platinen-Abstandshalter | 4 | M3 | Höhe und Gewindeart noch offen |
| Modulbefestigung | 8 | M3-Schrauben | Länge abhängig von Abstandshalter |
| Platinenbefestigung | 4 | M3-Schrauben | Länge abhängig von Gehäuse |

19 elektrische Footprints, 12 Montagebohrungen; keine Phoenix-Stecker, keine SMD-Bestückung auf der Trägerplatine. KiCad 10.0.8 DRC: 0 Verstöße, 0 offene Verbindungen für den unveränderten aktuellen PCB-Blob; 19/19 elektrische Footprints gegen Pad-Netz-Vertrag geprüft. Lochbilder: CQRSENTDS01 36×25,4 mm und PH4502C 35×25 mm vom Nutzer bestätigt und im Board nachgemessen. Keine Preise/Verfügbarkeit geprüft; vollständiger Schaltplan/ERC nicht belegt. Fertigungsprüfstand siehe ORDER_GATE_THT_20270102.md.
