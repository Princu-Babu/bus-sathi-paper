"""Compare a private scan transcription to the original OCR. Print only quality counts."""
import csv
import json
import sys
from pathlib import Path

import openpyxl
import pypdfium2


def check(folder):
    with (folder / "scan_review.csv").open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    index = {(r["part"], int(r["page"])): r for r in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate front page")
    result = {}
    for part in ("04", "05", "09", "10"):
        stem = "city_bus_survey_part_" + part
        pdf, = folder.glob(stem + "_*.pdf")
        with pypdfium2.PdfDocument(pdf) as doc:
            pages = len(doc)
        fronts = set(range(2 if part == "10" else 1, pages + 1, 2))
        book = openpyxl.load_workbook(folder / (stem + ".xlsx"), read_only=True, data_only=True)
        header, *data = book["Surveys"].values
        book.close()
        if not header[19].startswith("B2 ") or not header[20].startswith("B2 "):
            raise ValueError("Unexpected OCR columns")
        ocr = {r[2]: r for r in data if r[2] is not None}
        if set(ocr) != fronts or {p for k, p in index if k == part} != fronts:
            raise ValueError("Unreconciled page sequence " + part)
        counts = dict(fronts=len(fronts), paired=0, yes_marks=0, blank=0,
                      paired_both_marks=0, b2_numeric=0, ocr_exact_pairs=0)
        for page in fronts:
            r = index[part, page]
            paired = page < pages
            if int(r["paired"]) != paired or r["consent"] not in ("Y", "?", "N"):
                raise ValueError("Check side linkage or mark")
            yes = r["consent"] == "Y"
            counts["paired"] += paired
            counts["yes_marks"] += yes
            counts["blank"] += r["consent"] == "?"
            counts["paired_both_marks"] += paired and yes and r["age18"] == "Y"
            if r["b2"].isdigit() and r["a2"].isdigit():
                counts["b2_numeric"] += 1
                counts["ocr_exact_pairs"] += ocr[page][19:21] == (int(r["b2"]), int(r["a2"]))
        result[part] = counts
    totals = {k: sum(row[k] for row in result.values()) for k in counts}
    if totals["fronts"] != len(rows):
        raise ValueError("Unexpected batch")
    return {"parts": result, "total": totals}


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), indent=2))
