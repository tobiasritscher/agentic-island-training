"""Write a large machine log for timing the import. Usage: python3 tools/make_log.py <rows> <csv_path>"""
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: make_log.py <rows> <csv_path>", file=sys.stderr)
        return 2
    rows = int(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8", newline="") as handle:
        handle.write("run_id,result\n")
        for index in range(rows):
            run_id = f"RUN-{index % 12 + 1:03d}" if index % 10 else f"RUN-9{index % 90:02d}"
            handle.write(f"{run_id},{'failed' if index % 7 == 0 else 'ok'}\n")
    print(f"{rows} rows written to {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
