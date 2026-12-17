"""Audit extraction quality locally. Never export answers or respondent identifiers."""
import json
import sys
from collections import Counter
from pathlib import Path

import openpyxl
import pypdfium2


def audit(folder):
    rows, batches = [], {}
    for path in sorted(folder.glob("city_bus_survey_part_*.xlsx")):
        part = path.stem.split("_")[-1]
        pdf, = folder.glob(path.stem + "*.pdf")
        with pypdfium2.PdfDocument(pdf) as doc:
            pages = len(doc)
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        header, *records = book["Surveys"].values
        book.close()
        if header[7] != "Consent (Yes/No)" or header[83] != "Aged 16 or over" or header[85] != "Fields to review":
            raise ValueError("Check survey schema")
        sides = Counter(r[4] for r in records)
        if pages != 2*sides["complete"] + sides["page1_only"] + sides["page2_only"]:
            raise ValueError("Reconcile pages in part " + part)
        batches[part] = dict(pages=pages, rows=len(records), **sides)
        rows.extend(records)
    if not rows:
        raise ValueError("No workbooks")
    pairs = {}
    for item in range(1, 7):
        i = 15 + 4*(item-1)
        if header[i:i+4][2:] != (f"B{item} BEFORE confidence", f"B{item} AFTER confidence"):
            raise ValueError("Check B columns")
        pairs[f"B{item}"] = sum(r[i+2] == r[i+3] == "ok" and
                              all(isinstance(v, (float, int)) for v in r[i:i+2]) for r in rows)
    return dict(parts=batches, pages=sum(b["pages"] for b in batches.values()),
                rows=len(rows), complete=sum(r[4]=="complete" for r in rows),
                review_flags=sum(bool(r[85]) for r in rows),
                consent_cells=Counter(r[7] or "blank" for r in rows),
                consent_and_age_yes=sum(r[7]==r[83]=="Yes" for r in rows),
                numeric_pairs_both_ok=pairs)


if __name__ == "__main__":
    result = audit(Path(sys.argv[1]))
    print(json.dumps(result, indent=2, sort_keys=True))
