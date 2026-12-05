# Leitstand

Übungsrepo der Agentic Island. Eine kleine Python-App, die Aufträge und Maschinenläufe einer Fabrik zeigt. Alle Daten sind erfunden. Die Aufgaben stehen auf der Insel.

## Voraussetzungen

Python 3.10 oder neuer. Keine weiteren Pakete, nur die Standardbibliothek.

## Befehle

```bash
python -m unittest                                  # alle Tests
python -m leitstand list                            # Aufträge
python -m leitstand show ORD-001                    # ein Auftrag mit Läufen
python -m leitstand summary                         # Übersicht
python -m leitstand import-runs data/sample_runs.csv
python -m leitstand serve                           # Web-Oberfläche auf http://127.0.0.1:8080
python tools/reset_data.py                          # Daten auf den Anfangsstand
```

Auf macOS und Linux heisst der Befehl meist `python3`, unter Windows je nach Installation `py`.

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| `leitstand/models.py` | Auftrag und Lauf, Prüfung der Felder |
| `leitstand/storage.py` | Laden und Speichern der Datendatei |
| `leitstand/report.py` | Auswertungen |
| `leitstand/importer.py` | Import aus dem Maschinenlog |
| `leitstand/cli.py` | Kommandozeile |
| `leitstand/server.py` | Web-Oberfläche und API |
| `data/` | `plant.json` (Arbeitsstand), `plant.seed.json` (Anfangsstand), `sample_runs.csv` |
| `logs/` | Log des nächtlichen Imports |
| `REQUIREMENTS.md` | Anforderungen LS-01 bis LS-11 |
| `AGENTS.md`, `opencode.jsonc` | Regeln und Berechtigungen für den Agent |
