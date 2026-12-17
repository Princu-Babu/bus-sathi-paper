"""Compare source, Word and PDF with the 18 December Google Docs text export."""
from pathlib import Path
import sys
from docx import Document
from pypdf import PdfReader

root = Path(__file__).resolve().parent
lines = Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines()
expected = [lines[i].strip() for i in (
    *range(45, 51), *range(124, 132), 139, 145, 150, 155, 222, 226, *range(232, 242)
)]
for i in (261, 281, 401):
    expected.extend(lines[i].strip().removeprefix("Subsections. ").split(" · "))
source = (root / "manuscript.md").read_text(encoding="utf8").splitlines()
headings = [x.lstrip("# ") for x in source if x.startswith("#")]
assert headings[0] == lines[0].strip()
assert len(expected) == 54
assert [x[3:] for x in source if x.startswith("## ") and not x.startswith("## 5.14 ")] == expected
assert [x[2:] for x in source if x.startswith("# ")][1:] == [
    "Abstract", "1. Introduction", "2. Literature review and research gap",
    "3. Study area and data", "4. Methodology", "5. Results and analysis",
    "6. Validation", "7. Discussion and policy implications", "8. Conclusions",
]
word = iter(p.text for p in Document(root / "manuscript.docx").paragraphs)
def compact(s):
    return "".join(c for c in s.lower() if c.isalnum())
pdf = compact(" ".join(p.extract_text() for p in PdfReader(root / "manuscript.pdf").pages))
for heading in headings:
    assert heading in word, heading
    start = pdf.find(compact(heading))
    assert start >= 0, heading
    pdf = pdf[start + len(compact(heading)):]
print("Verified title, abstract, eight sections, 54 original subsections and survey supplement.")
