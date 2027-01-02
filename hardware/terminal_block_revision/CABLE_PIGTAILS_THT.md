# Kabelplanung für beide Trägerplatinen – Stand 02.01.2027
Die PCB-Anschlüsse bleiben die bestätigten Same Sky Schraubklemmen (gesamt fünf 12-polige und zwei 2-polige). Kabel mit offenem Ende zum Einschrauben, passendem Gegenstecker am Gerät. JST ist keine universelle Steckerfamilie: PH (2,0 mm), XH (2,5 mm), SM usw. und PC-FAN-Stecker sind nicht austauschbar. Die folgenden Mengen sind Anschlüsse, nicht automatisch zusätzlich zu bereits vorhandenen Kabeln zu kaufen.

| Ziel | Kabelzahl | Adern | Bemerkung |
|---|---:|---:|---|
| Pumpen 1–6 | 6 | 2 | 5 zunächst bestückt; passende Stecker nach Pumpenanschluss |
| Lüfter 1–4 | 4 | 2 Versorgungsadern | tatsächliche 2/3/4-polige PC-FAN-Stecker wählen; zweierweise an externes 12-V-Netzteil mit zwei Ausgängen; NICHT an K1/C3 |
| DHT 1–3 | 3 | 3 | K1 Sensor, Versorgung/Daten/Masse |
| DS18B20 | 1 | 3 | K1 Sensor |
| Füllstand | 1 | 3 | K2 Sensor, 3V3/Signal/GND |
| EC/TDS-Modul CQRSENTDS01 | 1 | 3 | JST 2,0 mm, Hersteller spezifiziert Modulanschluss; nicht doppelt bestellen, falls Kabel vorhanden |
| pH-Modul | 1 | 3–4 | Originalstecker des Moduls verwenden (VCC/GND/PO; zweite Masse auf K2 verfügbar) |
| BH-I2C und OLED | 2 | 4 | je ein Kabel für BH und OLED, getrennte I2C-Busse |
| RGB | 1 | 4 | K3 Sensor |
| Phase/Service | 2 | 2 | Tasten, K2/K4 |
| C3 PCA Steuersignale | 1 Satz | 5+6 | 2,54-mm-Modul-Stiftleistenkabel, keine JST-Pflicht |

Damit 6 Pumpenkabel (2-polig), 4 Lüfteradapter, sechs 3-adrige Sensorleitungen (3 DHT, DS18, Füllstand, EC), je eine pH-Leitung, drei 4-adrige Leitungen (BH, OLED, RGB), zwei 2-adrige Tasterleitungen. Tatsächlicher Zusatzkauf nur nach Abzug vorhandener Kabel. Bei unklarer Gegensteckerfamilie keine falsche JST-Artikelnummer festlegen. 
