"""Reconcile fictional monthly cash changes and reserved money from a CSV."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re


FIELDS = ["month", "kind", "item", "planned", "actual"]
KINDS = ("income", "spending", "set_aside", "pay_from_reserve")
ZERO = Decimal("0.00")


def parse_month(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}", value):
        raise ValueError("month must use YYYY-MM")
    date.fromisoformat(f"{value}-01")
    return value


def parse_amount(value):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", value):
        raise ValueError("amounts must be nonnegative numbers with up to two decimal places")
    return Decimal(value)


def read_months(path):
    months = {}
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = csv.reader(source)
        if next(rows, None) != FIELDS:
            raise ValueError(f"CSV header must be {','.join(FIELDS)}")
        for row in rows:
            try:
                month, kind, item, planned, actual = row
                month = parse_month(month)
                if kind not in KINDS or not item.strip():
                    raise ValueError("each row needs a known kind and an item description")
                planned, actual = map(parse_amount, (planned, actual))
            except (ValueError, InvalidOperation) as exc:
                raise ValueError(f"line {rows.line_num}: {exc}") from exc
            totals = months.setdefault(month, {k: (ZERO, ZERO) for k in KINDS})
            total_planned, total_actual = totals[kind]
            totals[kind] = (total_planned + planned, total_actual + actual)
    if not months:
        raise ValueError("CSV must contain at least one budget row")
    return months


def reconcile(months):
    reserves = (ZERO, ZERO)
    for month, totals in sorted(months.items()):
        values = []
        for opening, income, spending, saved, paid in zip(
            reserves, *(totals[kind] for kind in KINDS), strict=True
        ):
            closing = opening + saved - paid
            if closing < ZERO:
                raise ValueError(f"{month}: payment exceeds the money reserved for the bill")
            cash_change = income - spending - paid
            unassigned = cash_change - (closing - opening)
            values.append((cash_change, unassigned, closing))
        planned, actual = values
        reserves = (planned[2], actual[2])
        yield month, planned, actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", type=Path, default=Path(__file__).with_name("sample.csv"))
    args = parser.parse_args()
    try:
        rows = list(reconcile(read_months(args.csv_path)))
    except (OSError, UnicodeError, ValueError, InvalidOperation) as exc:
        parser.error(str(exc))
    print("Month    Version   Cash change   Unassigned change   Closing reserve")
    for month, planned, actual in rows:
        for label, (cash, unassigned, reserve) in zip(("Plan", "Actual"), (planned, actual), strict=True):
            print(f"{month}  {label:<7}  {cash:>11.2f}   {unassigned:>17.2f}   {reserve:>15.2f}")


if __name__ == "__main__":
    main()
