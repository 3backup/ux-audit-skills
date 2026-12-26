"""Obliczenia zagregowanego lejka zamkniętego. Bez połączeń i zapisów."""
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
        raise ValueError("Oczekiwano nagłówka segment,unit,step,count.")
    groups = defaultdict(list)
    units = set()
    for line, row in enumerate(reader, 2):
        if any(not item.isprintable() for item in row):
            raise ValueError(f"Wiersz {line}. Niedozwolony znak sterujący w polu.")
        if len(row) != 4 or any(not item.strip() for item in row):
            raise ValueError(f"Wiersz {line}. Podaj cztery wartości. Brak danych nie jest zerem.")
        segment, unit, step, count = [item.strip() for item in row]
        units.add(unit)
        if unit not in ("users", "sessions") or len(units) > 1:
            raise ValueError(f"Wiersz {line}. Użyj jednej jednostki users albo sessions.")
        if not count.isascii() or not count.isdigit():
            raise ValueError(f"Wiersz {line}. Potrzebna nieujemna liczba całkowita.")
        n = int(count)
        steps = groups[segment]
        if any(s == step for s, _ in steps) or (steps and n > steps[-1][1]):
            raise ValueError(f"Wiersz {line}. Powtórzony krok lub wzrost w lejku zamkniętym.")
        steps.append((step, n))
    if not groups:
        raise ValueError("Brak obserwacji.")
    expected = [s for s, _ in next(iter(groups.values()))]
    if len(expected) < 2:
        raise ValueError("Potrzebne są co najmniej dwa kroki.")
    lines = []
    for group, steps in groups.items():
        if [s for s, _ in steps] != expected:
            raise ValueError("Niezgodna kolejność lub różne kroki segmentów.")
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
    print("Segment", "Krok", unit, "Z poprzedniego", "Bez przejścia do kroku", "Od wejścia", sep="\t")
    for record in data:
        print(*record, sep="\t")
