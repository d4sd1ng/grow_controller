# C3 THT – Bestückungsstückliste für 1 Platine (Prüfstand)
Stand: 02.01.2027. Alle 58 elektrischen Footprints des neuen THT-Layouts abgedeckt, plus acht Montagebohrungen. Nur fertige Steckmodule dürfen intern SMD enthalten. Mengen ohne Reserve; Preise/Verfügbarkeit nicht geprüft.

| Position | Menge | Bauteil / Spezifikation |
|---|---:|---|
| Q M1–M6 | 6 | Infineon IRLZ44NPBF, TO-220, G-D-S |
| QREV | 1 | IRF4905PbF, P-Kanal TO-220 |
| U_DRV1–3 | 3 | Microchip TC4427A-E/P, PDIP-8 |
| DIP-Sockel optional | 3 | 8-polig, 7,62 mm |
| D M1–M6 | 6 | 1N5822, axial DO-201AD, 15,24 mm Raster |
| D1 | 1 | 1N5819, axial DO-41, 10,16 mm |
| DZ1 | 1 | BZX55C15, axial DO-35, 7,62 mm |
| RG | 6 | 100 Ω, axial 1/4 W, 7,62 mm |
| RPD, RREV | 7 | 100 kΩ, axial 1/4 W, 7,62 mm |
| RIN | 6 | 47 kΩ, axial 1/4 W, 7,62 mm |
| R_OE | 1 | 1 kΩ, axial 1/4 W, 7,62 mm |
| CBIN | 1 | 100 nF, radial 2,50 mm, ≥50 V |
| CBOUT, C_PCA, CD1–3 | 5 | 100 nF, radial 2,50 mm, ≥16 V |
| CDX1–3 | 3 | 1 µF, radial 2,50 mm, ≥16 V, Körper ≤5×2,5 mm |
| CIN | 1 | 470 µF, 25 V, Ø10 mm, RM 5 mm |
| F1 | 1 | 5×20 mm träge 4 A, DC-geeignete Sicherung; Auslösekurve noch gegen Anlauf prüfen |
| F1 Clips | 2 | Littelfuse Serie 100, zum Footprint passend; 5×20 mm, Kontaktabstand 20,5 mm, doppelte Lötpins 4,6 mm |
| U_BUCK | 1 | RECOM R-78E5.0-1.0, SIP3, 5 V/1 A |
| J1 | 1 | Same Sky PJ-037AH, THT, 2 mm Mittelstift, 5 A |
| JP1 | 1 + 1 | 2-polige Stiftleiste 2,54 mm + Jumper |
| U_C3 | 1 | ESP32-C3 SuperMini, vorhanden falls exakt passend |
| U_C3 Steckleisten | 2 | Buchsenleiste 1×8, 2,54 mm, THT |
| K1/K2 | 2 | Same Sky TB004-508-12BE, 12-polig, 5,08 mm |
| K3 | 1 | Same Sky TB004-508-02BE, 2-polig, 5,08 mm |
| J_PCA_CTRL | 1 | Stiftleiste 1×6, 2,54 mm, THT |
| J_PCA_PWM | 1 | Stiftleiste 1×8, 2,54 mm, THT |
| PCA9685 | 1 | Fertig bestücktes Adafruit #815 Modul 62,5×25,4 mm, 0x40 |
| PCA Verbindung | 1 Satz | 5 Steuerleitungen + 6 Pumpen-Signalleitungen, 2,54 mm passend zum Modul; V+ nicht verbinden |
| PCA Halter | 4 | M2,5-Abstandshalter und passende Schrauben |
| Träger H1–4 | 4 | M3-Abstandshalter und passende Schrauben |
| Pumpen | 6 vorbereitet / 5 zuerst | 12 V DC, 3 W; 0,25 A Nennstrom pro Pumpe |
| Lüfter | 4 | 120 mm, 12 V DC, 0,3 A je Lüfter, zwei Gruppen à 2, externes Netzteil und gemeinsames Relais; nicht über C3 |
| Pumpenkabel | 6 | Zweipolige Kabelpaare, z. B. JST-Pigtails, wenn am Pumpenanschluss passend |
| Lüfterkabel | 4 | Zum tatsächlichen PC-Lüfterstecker passende Adapter mit offenen Versorgungsenden; nicht blind JST kaufen |

## Anschluss
K2: sechs Paare +12V / geschaltete Masse (M1–M6). K1.1–8 und K3 unverändert: fünf vorhandene Relais-Steuersignale. K1.9–12 sind elektrisch unbeschaltet (Reserve). PCA OUT0–5 = M1–M6; OUT6/7 nicht angeschlossen. J_PCA_PWM bleibt mechanisch 8-polig, Pin 7/8 sind NC; nur sechs Signalleitungen anschließen. PCA VCC an 3,3 V; V+ offen; OE auf GPIO20 mit 1 kΩ Pullup. JP1 bei USB-Service öffnen. Ausschließlich Schaltung der Pumpenversorgung, keine Umpolung.

C3 12-V-Last: 6×0,25 A = 1,5 A nominal (18 W) ohne Logik/Anlauf. Fünf initial: 1,25 A (15 W). LED-Kühlung: vier 120-mm-Lüfter je 12 V/0,3 A an einem separaten Netzteil mit zwei Ausgängen, gemeinsam über vorhandenes Relais ein/aus bei voller Leistung (14,4 W insgesamt, nicht im C3-Strombudget). Kein neuer Lüfteranschluss bzw. keine PCA-Lüfterleistungsstufe. 12-V- und GND-Kupfer 1,6 mm ohne Vias; SW 0,8 mm. Prüfung von Pumpenanlauf und Sicherungscharakteristik erforderlich. Die bestehende 4-A-Sicherungsauswahl bleibt vorläufig unverändert, nicht als abschließend dimensioniert behauptet. Nur PCB-Prüfkandidat, nicht als vollständige Bestellfreigabe ausgeben.
