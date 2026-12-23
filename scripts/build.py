"""Build data/ from archive/: the index by month, with each month's first reading since December 2021, and yearly averages.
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

# first readings: the first release that has a figure for the month. The release of January 2022 was the first of all.
table = list(csv.reader(open(ROOT / "archive" / "readings.csv", encoding="utf-8-sig")))
releases = [datetime.datetime.strptime(x, "%m/%d/%Y").date() for x in table[0][1:]]
if releases != sorted(set(releases)):
    stop("the releases are out of order")
latest, first = dict(rows), {}
for r in table[1:]:
    d = datetime.datetime.strptime(r[0], "%d-%b-%y").date()
    if d not in latest:
        continue  # September to December 1997, which the Fed's main file leaves out
    got = [(p, v) for p, v in zip(releases, r[1:]) if v not in ("", "#N/A")]
    if abs(float(got[-1][1]) - float(latest[d])) > 1e-6:
        stop(f"{d}: the Fed's two files disagree")
    if d >= datetime.date(2021, 12, 31):
        first[d] = got[0]
if [d for d in latest if d >= datetime.date(2021, 12, 31)] != sorted(first):
    stop("a month has no first reading")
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


write("monthly.csv", ["month", "index", "first_reading", "first_published"],
      [[d.replace(day=1), v, *(first[d][::-1] if d in first else ("", ""))] for d, v in rows])
write("yearly.csv", ["year", "months", "average_index", "highest_index", "highest_month", "lowest_index", "lowest_month"],
      [[y, len(v), f"{sum(x for x, _ in v) / len(v):.2f}", f"{max(v)[0]:.2f}", max(v)[1].replace(day=1), f"{min(v)[0]:.2f}", min(v)[1].replace(day=1)] for y, v in sorted(years.items())])
