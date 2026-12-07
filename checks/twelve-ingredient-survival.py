"""Compare the two deposited Brookes et al. survival workbooks."""

import argparse
from collections import Counter
from fractions import Fraction
from math import erfc, sqrt
from posixpath import normpath
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def read_rows(path, sheet_name):
    with ZipFile(path) as workbook:
        names = ET.fromstring(workbook.read("xl/workbook.xml"))
        relations = ET.fromstring(workbook.read("xl/_rels/workbook.xml.rels"))
        targets = {relation.get("Id"): relation.get("Target") for relation in relations}
        reference = next(
            sheet for sheet in names.findall(".//{*}sheet") if sheet.get("name") == sheet_name
        )
        relationship = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        target = normpath("xl/" + targets[reference.get(relationship)])
        sheet = ET.fromstring(workbook.read(target))
        strings = [
            "".join(entry.itertext())
            for entry in ET.fromstring(workbook.read("xl/sharedStrings.xml"))
        ]

    animals = {}
    for row in sheet.findall(".//{*}sheetData/{*}row")[1:]:
        values = {}
        for cell in row.findall("{*}c"):
            value = cell.findtext("{*}v")
            if value is not None:
                column = cell.get("r").rstrip("0123456789")
                values[column] = strings[int(value)] if cell.get("t") == "s" else int(value)
        groups = [group for group in "CDE" if group in values]
        if not values:
            continue
        animal = values.get("A")
        age = values.get("B")
        if len(groups) != 1 or not animal or animal in animals or not isinstance(age, int):
            raise ValueError(f"Unexpected animal row in {sheet_name}: {row.get('r')}")
        group, = groups
        event = values[group]
        if not isinstance(event, int) or event not in (0, 1):
            raise ValueError(f"Unexpected event code in {sheet_name}: {event}")
        animals[animal] = (group, age, event)
    return animals


def medians(rows):
    remaining = len(rows)
    survival = Fraction(1)
    first_at_half = None
    for day in sorted({day for day, _ in rows}):
        counts = Counter(event for age, event in rows if age == day)
        survival *= Fraction(remaining - counts[1], remaining)
        remaining -= sum(counts.values())
        if first_at_half is None and survival <= Fraction(1, 2):
            first_at_half = day
        if survival < Fraction(1, 2):
            return first_at_half, (first_at_half + day) / 2
    return first_at_half, None


def log_rank(left, right):
    difference = variance = 0.0
    for day in sorted({day for day, event in left + right if event}):
        risk_left = sum(age >= day for age, _ in left)
        risk_right = sum(age >= day for age, _ in right)
        observed = sum(age == day and event for age, event in left)
        deaths = observed + sum(age == day and event for age, event in right)
        risk = risk_left + risk_right
        if risk > 1:
            difference += observed - deaths * risk_left / risk
            variance += risk_left * risk_right * deaths * (risk - deaths) / (risk**2 * (risk - 1))
    return erfc(abs(difference) / sqrt(2 * variance))


def reproduce(later_path, earlier_path):
    editions = (
        ("Main", "Survival curevs Fig 1 (b)", "Fig 1 (b)"),
        ("Procedure-censored", "Survival with censor Sup fig S2", "Sup fig 4"),
    )
    comparisons = []
    for analysis, later_sheet, earlier_sheet in editions:
        animals = read_rows(later_path, later_sheet)
        if animals != read_rows(earlier_path, earlier_sheet):
            raise ValueError(f"Deposits differ in the {analysis} survival rows")
        comparisons.append(animals)
        groups = {
            column: [(age, event) for group, age, event in animals.values() if group == column]
            for column in "CDE"
        }
        print(f"{analysis}: {len(animals)} matching animal records")
        for key, label in zip("CDE", ("Control", "Mixture", "Senolytic")):
            rows = groups[key]
            events = sum(event for _, event in rows)
            first, midpoint = medians(rows)
            print(f"  {label}: n={len(rows)}, events={events}, censored={len(rows) - events}, "
                  f"first at/below half={first}, midpoint={midpoint}")
        for key, label in zip("DE", ("Mixture", "Senolytic")):
            print(f"  {label} vs control log-rank P={log_rank(groups[key], groups['C']):.6f}")
    main, sensitivity = comparisons
    if main.keys() != sensitivity.keys() or any(
        values[:2] != sensitivity[animal][:2] for animal, values in main.items()
    ):
        raise ValueError("The sensitivity analysis changes animal IDs, arms or ages")
    changes = Counter(
        group for animal, (group, _, event) in main.items() if event != sensitivity[animal][2]
    )
    print(f"Changed event codes by arm (control, mixture, senolytic): {[changes[g] for g in 'CDE']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("later", help="Figshare 33942307 workbook")
    parser.add_argument("earlier", help="Figshare 30987265 workbook")
    args = parser.parse_args()
    reproduce(args.later, args.earlier)
