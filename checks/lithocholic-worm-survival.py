"""Reproduce the batch 6 pooled log-rank test from Sirakawin et al.'s workbook."""

import argparse
import math
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def worksheet_values(path):
    with ZipFile(path) as workbook:
        strings = [
            "".join(element.itertext())
            for element in ET.fromstring(workbook.read("xl/sharedStrings.xml"))
        ]
        sheet = ET.fromstring(workbook.read("xl/worksheets/sheet6.xml"))
    values = {}
    for cell in sheet.findall(".//{*}c"):
        value = cell.findtext("{*}v")
        if value is not None:
            values[cell.attrib["r"]] = (
                strings[int(value)] if cell.get("t") == "s" else value
            )
    return values


def reproduce(path):
    values = worksheet_values(path)
    if "Lithocholic acid" not in values["A137"] or values["A152"] != "Control":
        raise ValueError("Unexpected worksheet layout or treatment labels")
    groups = (range(137, 140), range(152, 156))

    def totals(column):
        return [sum(int(values.get(f"{column}{row}", 0)) for row in group) for group in groups]

    risk = totals("C")
    difference = variance = 0.0
    print("day  at risk (LCA, control)  deaths  censored")
    columns = "D G J M P S V Y AB AE AH".split()
    deaths = "E H K N Q T W Z AC AF AI".split()
    censored = "F I L O R U X AA AD AG AJ".split()
    for alive_col, death_col, censor_col in zip(columns, deaths, censored):
        day = int(re.fullmatch(r"DAY\s+(\d+)", values[alive_col + "115"].strip()).group(1))
        died, lost = totals(death_col), totals(censor_col)
        n, d = sum(risk), sum(died)
        print(day, risk, died, lost)
        if n > 1:
            difference += died[0] - d * risk[0] / n
            variance += risk[0] * risk[1] * d * (n - d) / (n * n * (n - 1))
        risk = [n_i - d_i - c_i for n_i, d_i, c_i in zip(risk, died, lost)]
        if risk != totals(alive_col) or min(risk) < 0:
            raise ValueError(f"Counts do not reconcile at day {day}")
    print(f"Two-sided log-rank P = {math.erfc(abs(difference) / math.sqrt(2 * variance)):.8f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", help="Original ACEL-23-e14064-s001.xlsx file")
    reproduce(parser.parse_args().workbook)
