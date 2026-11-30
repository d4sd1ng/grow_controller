# Sensorplatine – Montage der Messmodule

## Verbindliche Änderung
Die Schraubklemmenversion der Sensorplatine soll zusätzlich die beiden vorhandenen Messmodule mechanisch aufnehmen:

- PH4502C (pH, BNC-Anschluss)
- CQRobot CQRSENTDS01 (TDS/EC)

Die Sensorplatine bleibt eine eigenständige Messplatine. Vorhandene Schraubklemmen, Bauteile und Kupferverbindungen bleiben unverändert. Keine Änderung an C3 oder Aktorlogik.

## Mechanische Abnahme
| Merkmal | PH4502C | CQRSENTDS01 |
|---|---|---|
| Reale PCB-Länge/Breite | Messwert nicht wiedergefunden | Messwert nicht wiedergefunden |
| Befestigungsbohrungen: Durchmesser und XY-Koordinaten | offen | offen |
| Maximalhöhe inkl. Abstandshalter | offen | offen |
| Anschlussüberstand und Kabelzugang | offen, insbesondere BNC | offen |

Erst nach Vorliegen der realen Maße können die Montageflächen und Bohrungen verbindlich in KiCad angelegt und auf Kollisionen sowie Kupferabstände geprüft werden. Keine geratenen Bohrungen. Der bisherige Sensor-DRC gilt nur für den unveränderten Stand, nicht für eine spätere mechanische Revision. Keine Fertigungsfreigabe für die neue Revision.
