"""Build data/ from archive/: the index by month, and yearly averages.
    python3 scripts/build.py        (standard library only)
"""
import calendar, csv, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def stop(msg):
    raise SystemExit("build: " + msg)


rows = [(datetime.date.fromisoformat(r["month_end"]), r["gscpi"]) for r in csv.DictReader(open(ROOT / "archive" / "gscpi.csv"))]
if rows[0][0] != datetime.date(1998, 1, 31) or len(rows) < 347:
    stop(f"expected months from January 1998, got {len(rows)} from {rows[0][0]}")
for i, (d, v) in enumerate(rows):
    if (d.year - 1998) * 12 + d.month - 1 != i or d.day != calendar.monthrange(d.year, d.month)[1]:
        stop(f"a month is missing or out of order at {d}")
    if not -4 < float(v) < 8:
        stop(f"odd value in {d}: {v}")
years = {}
for d, v in rows:
    years.setdefault(d.year, []).append((float(v), d))


def write(name, head, out):
    path = ROOT / "data" / name
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(out)
    print(f"{name}: {len(out)} rows, {path.stat().st_size:,} bytes")


write("monthly.csv", ["month", "index"], [[d.replace(day=1), v] for d, v in rows])
write("yearly.csv", ["year", "months", "average_index", "highest_index", "highest_month", "lowest_index", "lowest_month"],
      [[y, len(v), f"{round(sum(x for x, _ in v) / len(v), 2) + 0:.2f}", f"{round(max(v)[0], 2) + 0:.2f}", max(v)[1].replace(day=1), f"{round(min(v)[0], 2) + 0:.2f}", min(v)[1].replace(day=1)] for y, v in sorted(years.items())])
