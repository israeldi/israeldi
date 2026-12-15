"""Write the five fiscal-year Citi Bike totals, in thousands, as CSV."""

from argparse import ArgumentParser
from csv import writer
from json import load, loads
from subprocess import PIPE, run
from sys import stdout


SOURCE = "https://data.cityofnewyork.us/resource/rbed-zzin.json"
SERIES = {
    "10639": "total_trips_thousands",
    "14939": "classic_trips_thousands",
    "14940": "pedal_assist_trips_thousands",
}
YEARS = range(2022, 2027)
QUERY = {
    "$select": "id,indicator,frequency,reporting_period,measurement_type,multiplication_factor,fiscalyear,valuedate,acceptedvalue,acceptedvalueytd",
    "$where": "id in (10639,14939,14940) AND fiscalyear >= 2022 AND fiscalyear <= 2026",
    "$order": "id,fiscalyear,valuedate",
    "$limit": "250",
}


def annual_totals(records):
    totals = {}
    for row in records:
        fiscal_year = int(row["fiscalyear"])
        indicator = row["id"]
        if indicator not in SERIES or fiscal_year not in YEARS:
            continue
        if row["valuedate"][:10] != f"{fiscal_year}-06-01":
            continue
        key = fiscal_year, indicator
        if key in totals:
            raise ValueError(f"Multiple June rows for fiscal {fiscal_year}, indicator {indicator}.")
        if row["reporting_period"] != "Fiscal Year" or row["multiplication_factor"] != "1":
            raise ValueError(f"Unexpected reporting period or multiplier for {key}.")
        totals[key] = int(row["acceptedvalueytd"])
    expected = {(year, indicator) for year in YEARS for indicator in SERIES}
    missing = expected - totals.keys()
    if missing:
        raise ValueError(f"Missing June totals: {sorted(missing)}")
    return totals


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", help="Read a previously downloaded NYC Open Data JSON response.")
    args = parser.parse_args()
    if args.snapshot:
        with open(args.snapshot, encoding="utf-8") as source:
            records = load(source)
    else:
        cmd = ["curl", "--fail", "--silent", "--show-error", "--max-time", "25", "--get", SOURCE]
        for key, value in QUERY.items():
            cmd.extend(["--data-urlencode", f"{key}={value}"])
        records = loads(run(cmd, check=True, stdout=PIPE).stdout)

    totals = annual_totals(records)
    csv = writer(stdout, lineterminator="\n")
    csv.writerow(["fiscal_year", *SERIES.values()])
    for year in YEARS:
        csv.writerow([year, *(totals[year, indicator] for indicator in SERIES)])


if __name__ == "__main__":
    main()
