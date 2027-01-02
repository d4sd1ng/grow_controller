# C3 Schraubklemmen-Kandidat mit zwei Lüftergruppen – Stückliste

Aus dem CAD-Blob 2295190b134a2a09a8fc22f1d48ae87373960ee8. Keine Bauteil- oder Bestellfreigabe, keine Bestandsprüfung.

| Bauteil | Pumpen 6 Kanäle | Lüfter 2 Kanäle | Summe |
| --- | ---: | ---: | ---: |
| AO3400A SOT23 | 6 | 2 | 8 |
| SS34 SMA | 6 | 2 | 8 |
| 100 Ω 0805 | 6 | 2 | 8 |
| 100 kΩ 0805 | 6 | 2 | 8 |

Gemeinsam: 1 PCA9685PW TSSOP28, 1 RECOM R-78E5.0-1.0 SIP3, 1 1N5819 DO41, 1 PJ-037AH, 2 4,7 kΩ, 1 10 kΩ, 1 100 nF, 1 Power-Link 1x2 2,54 mm, 2 Buchsenleisten 1x8 für vorhandenes ESP32-C3 SuperMini, 2 Same Sky TB004-508-12BE, 1 TB004-508-02BE, 4 M3-Trägerbefestigungen. Bestehende C3-SMD-Footprints bleiben erhalten; THT-Neukonstruktion nicht enthalten.

## Kabelseitige lösbare Steckverbindungen

Fest verlötete Schraubklemmen bleiben; JST-Pigtails mit zwei losen Kabelenden sind optionale Steckpaare in der Leitung. Je Paar ein passender Stecker und Gegenstecker. Bei allen Anschlüssen lösbar, Sensor inklusive externem OLED:

| Polzahl | Sensor | C3 sechs Pumpenanschlüsse | Summe |
| --- | ---: | ---: | ---: |
| 2 | 2 Taster | 6 Pumpen + 5 SSR-Steuersignale + 2 Lüfter | 15 Paare |
| 3 | 6 | 0 | 6 Paare |
| 4 | 5 | 0 | 5 Paare |

26 Paare, 52 einzelne Stecker/Gegenstecker. Bei fünf angeschlossenen Pumpen 25 Paare (14/6/5). Serienbezeichnung, Drahtquerschnitt und Belastbarkeit mit tatsächlich gewählten Steckern prüfen; 3-polige Lüfter mit Tachosignal benötigen ggf. eine andere kabelseitige Konfektion. Der C3-Kandidat schaltet je Lüfter nur zwei Leistungskontakte; kein Tachosignal.
