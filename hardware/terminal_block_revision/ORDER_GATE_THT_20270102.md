# Fertigungsprüfung 02.01.2027 – THT-Revision
Vorheriger C3-SMD-Stand ist für diesen Aufbau überholt, nicht bestellen. Der Sensor-Träger bleibt unverändert. Keine SMD-Bestückung auf den Trägerplatinen.

| Prüfpunkt | Sensor | C3 THT |
|---|---|---|
| Außenmaß nominal | 179 × 115 mm | 160 × 116 mm |
| Footprints | 31 (19 elektrisch, 12 Montage) | 79 (71 elektrisch, 8 Montage) |
| SMD-Pads | 0 | 0 |
| DRC KiCad 10.0.8 | 0 | 0 |
| Unverbundene Netze | 0 | 0 |
| Pad-Netz-Vertrag | 19/19 elektrisch | 71/71 elektrisch |
| CAM-Gerber/Bohrdaten | vorhanden | neu exportiert |
| Montage pH/EC | 35×25 / 36×25,4 mm, Nutzer bestätigt | n/a |
| Vollständiger synchroner Schaltplan/ERC | nicht belegt | nicht belegt |
| Prototyp mit realen Lasten erprobt | nein | nein |

## Sensor
Die bestätigten Lochbilder liegen bereits exakt im Layout. ADS1115 mit 3,3 V, pH 10k oben / 20k unten, EC/TDS A1 direkt, A0 pH über Teiler; 4 V ergeben 2,667 V am ADS1115. Hersteller CQRobot CQRSENTDS01 spezifiziert 0–2,3 V Ausgang, somit im normalen 3,3-V-ADC-Eingangsbereich. ADS1115 absolutes Maximum VDD+0,3 V ist KEIN Arbeitsbereich. OLED extern an gemeinsamem I2C-Bus K3.5–8, parallel zu ADS1115, BH getrennt an K3.1–4. Die bisherige Bestückungsliste enthält 4 I2C-Pullups als DNP. Keine Änderung der Sensor-Kalibrierung.

## C3
8 Schaltstufen, THT-MOSFETs, 4 duale PDIP-5-V-Gatetreiber, axiale Schutzdioden, Verpolschutz, Sicherung und 5-V-Stepdown. Fertiges PCA9685-Modul statt SMD-IC. 3,3-V-PCA-Steuerung, 5-V-TC4427A, Gate- und Eingangspulldowns. Kein Ausgang durch diesen Layout-Commit aktiviert. Neue Bauteilauswahl gegenüber SMD-Entwurf ausdrücklich dokumentiert.
Alle 12V_RAW, 12V_FUSED, +12V_IN und GND-Leiterbahnen sind mindestens 1,6 mm breit und enthalten keine Vias. Das ist kein Temperatur-/Anlaufnachweis. SW-Leiterbahnen 0,8 mm. Empfohlener prüfbarer Bestellaufbau nach Freigabe: zwei Lagen, 1,6 mm FR4, 70 µm Kupfer (C3), keine Bestückung. Sensor unveränderter zweilagiger Träger. 
Die Netzaudit-CSV und F.Fab-SVG unterstützen die Handbestückung (viele Referenzen auf F.Fab statt Silkscreen).

## Status
Die CAM-Prüfung ist bestanden, aber die **vollständige Bestellfreigabe ist nicht erteilt**: unabhängiger, revisionsgleicher Schaltplan/ERC fehlt. Bei C3 zusätzlich realer Lüfteranschlusstyp und Anlaufspitzen/Auslösekurve, Modul-Passprobe sowie Boot-OE-Verhalten noch nicht verifiziert. Die Dateien bleiben explizit NOT_FOR_ORDER. Keine Serien- oder elektrische Inbetriebnahmefreigabe behauptet. Kein Rückgriff auf alte SMD-Gerber. Sensor-Hole-Pattern nicht erneut offen.
