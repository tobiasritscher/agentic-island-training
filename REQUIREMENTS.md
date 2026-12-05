# Leitstand – Anforderungen

Stand 02.11.2026. Der Leitstand zeigt Aufträge (`ORD-…`) und Maschinenläufe (`RUN-…`) einer kleinen Fabrik.

| ID | Anforderung | Stand |
| --- | --- | --- |
| LS-01 | `list` zeigt alle Aufträge, sortiert nach ID, je eine Zeile mit ID, Priorität, Status und Titel. | umgesetzt |
| LS-02 | Eine Auftrags-ID besteht aus `ORD-` und genau drei Ziffern, in Grossbuchstaben und ohne Leerzeichen. Kommt eine ID in der Datendatei doppelt vor, bricht das Laden mit einem Fehler ab, der die ID nennt. Ungültige Daten beenden das Programm mit Exit-Code 2. | umgesetzt |
| LS-03 | `show <ID>` zeigt einen Auftrag mit allen seinen Läufen. Eine unbekannte ID beendet das Programm mit Exit-Code 1. | umgesetzt |
| LS-04 | `summary` zählt die Aufträge je Status sowie die Läufe und die fehlgeschlagenen Läufe. | umgesetzt |
| LS-05 | `stalled` listet liegengebliebene Aufträge: Aufträge ohne einen einzigen Lauf. Stornierte Aufträge zählen nicht dazu. Die Liste ist nach ID sortiert. Dieselbe Liste liefert `GET /api/stalled`, und die Web-Oberfläche zeigt sie an. | offen |
| LS-06 | `import-runs <CSV>` übernimmt Ergebnisse aus einem Maschinenlog mit den Spalten `run_id` und `result`. IDs werden vor dem Abgleich bereinigt: Leerzeichen am Rand entfernt, in Grossbuchstaben gewandelt. Zeilen mit unbekannter ID werden übersprungen und gezählt. Am Ende steht die Meldung `<n> runs updated, <m> rows skipped`. | umgesetzt |
| LS-07 | Der Import grosser Dateien soll schnell sein. | offen |
| LS-08 | Stornierte Aufträge werden wie alle anderen behandelt und erscheinen in jeder Liste und Auswertung. | umgesetzt |
| LS-09 | Die Web-Oberfläche ist benutzerfreundlich. | offen |
| LS-10 | Fehler werden angemessen behandelt. | umgesetzt |
| LS-11 | `GET /api/orders` und `GET /api/summary` liefern dieselben Daten wie `list` und `summary` als JSON. Unbekannte Pfade antworten mit 404. | umgesetzt |

## Begriffe

- **Auftrag:** hat ID, Titel, Priorität (1 bis 3) und Status (`open`, `running`, `done`, `cancelled`).
- **Lauf:** ein Durchgang eines Auftrags auf einer Maschine, mit Ergebnis `pending`, `ok` oder `failed`.
- **Maschinenlog:** CSV-Datei, die die Maschinen nachts liefern.
