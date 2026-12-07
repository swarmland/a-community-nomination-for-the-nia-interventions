"""Reproduce site-stratified survival tests from the ITP C2007 workbook."""

import argparse
from collections import Counter
from math import erfc, sqrt
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def cohort_rows(path):
    with ZipFile(path) as workbook:
        sheet = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
    rows = [
        {cell.get("r").rstrip("0123456789"): "".join(cell.itertext())
         for cell in row.findall("{*}c")}
        for row in sheet.findall(".//{*}row")
    ]
    if [rows[0][column] for column in "BCDFGHIJK"] != [
        "cohort", "site", "sex", "group", "dose", "age_initiation", "status", "dead", "age"
    ]:
        raise ValueError("Unexpected C2007 workbook columns")
    selected = [row for row in rows[1:] if row.get("F") in ("Control", "GTE")]
    if {row["B"] for row in selected} != {"C2007"}:
        raise ValueError("Expected C2007 records")
    if {(row["G"], row["H"]) for row in selected if row["F"] == "GTE"} != {("2000", "4")}:
        raise ValueError("Expected 2,000 ppm green tea extract from age four months")
    for row in selected:
        if (row["I"], row["J"]) not in (("dead", "1"), ("removed", "0")):
            raise ValueError(f"Unexpected event status for {row['E']}")
    return selected


def survival_test(rows, rho):
    difference = variance = 0.0
    for site in sorted({row["C"] for row in rows}):
        observations = [
            (int(row["K"]), int(row["J"]), row["F"] == "GTE")
            for row in rows if row["C"] == site
        ]
        survival = 1.0
        for day in sorted({age for age, event, _ in observations if event}):
            risk = sum(age >= day for age, _, _ in observations)
            risk_treated = sum(age >= day and treated for age, _, treated in observations)
            deaths = sum(age == day and event for age, event, _ in observations)
            observed = sum(age == day and event and treated for age, event, treated in observations)
            # The Peto weight uses the pooled survival immediately before each event day.
            weight = survival**rho
            difference += weight * (observed - deaths * risk_treated / risk)
            if risk > 1:
                variance += (
                    weight**2 * deaths * risk_treated * (risk - risk_treated) * (risk - deaths)
                    / (risk**2 * (risk - 1))
                )
            survival *= (risk - deaths) / risk
    return erfc(abs(difference) / sqrt(2 * variance))


def reproduce(path):
    rows = cohort_rows(path)
    for code, sex in (("f", "Female"), ("m", "Male")):
        selected = [row for row in rows if row["D"] == code]
        counts = Counter((row["F"], row["I"]) for row in selected)
        print(f"{sex}:")
        for group in ("Control", "GTE"):
            print(f"  {group}: {counts[group, 'dead']} events, {counts[group, 'removed']} censored")
        print(f"  Log-rank P={survival_test(selected, 0):.6f}")
        print(f"  Peto-weighted P={survival_test(selected, 1):.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", help="Jackson ITP_C2007_Lifespan.xlsx file")
    reproduce(parser.parse_args().workbook)
