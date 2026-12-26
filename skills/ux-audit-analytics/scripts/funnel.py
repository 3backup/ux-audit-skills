"""Calculate an aggregate closed funnel offline without writing files."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP


def rate(n, denominator):
    if not denominator:
        return "n/d"
    value = (Decimal(n) * 100 / denominator).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{value:.2f}%"


def calculate(handle):
    reader = csv.reader(handle, strict=True)
    if next(reader, None) != ["segment", "unit", "step", "count"]:
        raise ValueError("Expected header segment,unit,step,count.")
    groups = defaultdict(list)
    units = set()
    for line, row in enumerate(reader, 2):
        if any(not item.isprintable() for item in row):
            raise ValueError(f"Row {line}. Control characters are not allowed in fields.")
        if len(row) != 4 or any(not item.strip() for item in row):
            raise ValueError(f"Row {line}. Provide four values. A missing count differs from zero.")
        segment, unit, step, count = [item.strip() for item in row]
        units.add(unit)
        if unit not in ("users", "sessions") or len(units) > 1:
            raise ValueError(f"Row {line}. Use one unit throughout, either users or sessions.")
        if not count.isascii() or not count.isdigit():
            raise ValueError(f"Row {line}. Expected a nonnegative integer.")
        n = int(count)
        steps = groups[segment]
        if any(s == step for s, _ in steps) or (steps and n > steps[-1][1]):
            raise ValueError(f"Row {line}. Repeated step or increasing count in a closed funnel.")
        steps.append((step, n))
    if not groups:
        raise ValueError("No observations.")
    expected = [s for s, _ in next(iter(groups.values()))]
    if len(expected) < 2:
        raise ValueError("At least two steps are required.")
    lines = []
    for group, steps in groups.items():
        if [s for s, _ in steps] != expected:
            raise ValueError("All segments must use the same steps in the same order.")
        total = steps[0][1]
        previous = None
        for label, n in steps:
            delta = str(previous - n) if previous is not None else "n/d"
            lines.append((group, label, str(n), rate(n, previous), delta, rate(n, total)))
            previous = n
    return next(iter(units)), lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    try:
        with open(args.csv, encoding="utf-8-sig", newline="") as src:
            unit, data = calculate(src)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print("Segment", "Step", unit, "From previous step", "Did not reach step", "From entry", sep="\t")
    for record in data:
        print(*record, sep="\t")
