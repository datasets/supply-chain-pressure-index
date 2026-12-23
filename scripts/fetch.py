"""Download the Global Supply Chain Pressure Index from the Federal Reserve Bank of New York.
    pip install xlrd && python3 scripts/fetch.py        (the file is an old-format Excel workbook, whatever its name says)

Writes archive/gscpi.csv (month end and value, as published), archive/readings.csv (what each month's figure was at every
release since January 2022, from the file behind the chart on the Fed's page) and archive/sources.json.
"""
import csv, datetime, hashlib, json, pathlib, time, urllib.request
import xlrd

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
URL = "https://www.newyorkfed.org/medialibrary/research/interactives/gscpi/downloads/gscpi_data.xlsx"
READINGS = "https://www.newyorkfed.org/medialibrary/research/interactives/data/gscpi/gscpi_interactive_data.csv"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


raw = get(URL)
sheet = xlrd.open_workbook(file_contents=raw).sheet_by_name("GSCPI Monthly Data")
if [str(v).strip() for v in sheet.row_values(0)[:2]] != ["Date", "GSCPI"]:
    raise SystemExit(f"fetch: the columns changed: {sheet.row_values(0)}")
rows = [(datetime.datetime.strptime(a, "%d-%b-%Y").date().isoformat(), b) for a, b in (sheet.row_values(i)[:2] for i in range(1, sheet.nrows)) if a]
readings = get(READINGS)
if not readings.decode("utf-8-sig").startswith("Date,1/1/2022,"):
    raise SystemExit("fetch: the file of past readings changed")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "readings.csv").write_bytes(readings)
with open(ARCHIVE / "gscpi.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month_end", "gscpi"])
    w.writerows(rows)
(ARCHIVE / "sources.json").write_text(json.dumps({
    "retrieved": datetime.date.today().isoformat(), "files": [
        {"name": "gscpi.csv", "url": URL, "sha256_of_download": hashlib.sha256(raw).hexdigest()},
        {"name": "readings.csv", "url": READINGS, "sha256_of_download": hashlib.sha256(readings).hexdigest()}]}, indent=2) + "\n")
print(len(rows), "months to", rows[-1][0])
