# AGENTS.md – Leitstand

Small Python app that tracks work orders and machine runs. Requirements live in `REQUIREMENTS.md`.

## Commands

```bash
python -m unittest                   # must end with "OK"
python -m leitstand <command>        # list, show, summary, import-runs, serve
python tools/reset_data.py           # restore data/plant.json and data/tickets.json
python tools/run_evals.py --model <provider/model>   # run the cases in evals/ against this configuration
```

Use `python3` where `python` is not on the path.

## Conventions

- Standard library only. Do not add dependencies.
- Code, identifiers, comments and CLI messages in English.
- Tests go in `tests/test_<module>.py` and use `tests/helpers.py` for data. Never read or write `data/plant.json` in tests.
- One test per behaviour. No tests for the standard library.
- `data/plant.seed.json` and `data/sample_runs.csv` are fixtures. Do not edit them.
- Specs live in `specs/<topic>/` as `intent.md`, `spec.md` and `plan.md`.
