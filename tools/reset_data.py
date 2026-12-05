"""Restore data/plant.json and data/tickets.json from the seed files. Run from the repository root."""
import shutil

for name in ("plant", "tickets"):
    shutil.copyfile(f"data/{name}.seed.json", f"data/{name}.json")
    print(f"data/{name}.json restored from seed")
