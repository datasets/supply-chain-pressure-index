"""Print the figures quoted in README.md, the charts and the promotion pack.
    python3 scripts/facts.py
"""
import csv, pathlib, statistics

D = pathlib.Path(__file__).resolve().parent.parent / "data"
M = [(r["month"][:7], float(r["index"])) for r in csv.DictReader(open(D / "monthly.csv"))]
Y = list(csv.DictReader(open(D / "yearly.csv")))
v = [x for _, x in M]
print(len(M), "months", M[0][0], "to", M[-1][0], "| mean", round(statistics.mean(v), 3), "| standard deviation", round(statistics.pstdev(v), 3))
print("highest", sorted(M, key=lambda x: -x[1])[:6], "| lowest", sorted(M, key=lambda x: x[1])[:4])
print("since 2025", M[-23:])
for m, x in M[-12:]:
    earlier = [a for a, b in M if a < m and b >= x]
    print(m, round(x, 2), "last as high in", earlier[-1] if earlier else None)
run = 0
for _, x in reversed(M):
    if x <= 0: break
    run += 1
print("months above zero in a row to the latest:", run, "| months of 1 or more, by year", {y: sum(b >= 1 for a, b in M if a[:4] == str(y)) for y in range(1998, 2027) if any(b >= 1 for a, b in M if a[:4] == str(y))})
print("months of 1 or more before 2020:", [(a, round(b, 2)) for a, b in M if b >= 1 and a < "2020"], "| share of all months", round(sum(b >= 1 for b in v) / len(v), 3))
print("yearly averages", {r["year"]: r["average_index"] for r in Y})
F = [(r["month"][:7], float(r["index"]), float(r["first_reading"]), r["first_published"][:7]) for r in csv.DictReader(open(D / "monthly.csv")) if r["first_reading"]]
d = sorted((round(a - b, 2), m, round(b, 2), round(a, 2), p) for m, a, b, p in F)
print(len(F), "months with a first reading | median change, up or down", round(statistics.median(abs(x[0]) for x in d), 2), "| most down", d[:3], "| most up", d[-3:], "| changed by 0.3 or more", sum(abs(x[0]) >= 0.3 for x in d))
A = list(csv.reader(open(D.parent / "archive" / "readings.csv", encoding="utf-8-sig")))
c = A[0].index("11/1/2023")
print("lowest readings in the release of November 2023", sorted((float(r[c]), r[0]) for r in A[1:] if r[c] not in ("", "#N/A"))[:3])
o = next(r for r in A if r[0] == "31-Oct-23")
print("October 2023 by release", [(A[0][i], round(float(v), 2)) for i, v in enumerate(o) if i and v not in ("", "#N/A")][:6])
