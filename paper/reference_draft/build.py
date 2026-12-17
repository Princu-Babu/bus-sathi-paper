"""Build ``manuscript.md`` as an editable Word document and a Word-exported PDF."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPER = ROOT.parent
sys.path.insert(0, str(PAPER / "word_build"))
sys.path.insert(0, str(PAPER))

import build_manuscript_docx as WB  # noqa: E402
import citations as CI  # noqa: E402

TITLE = "Planning What You Cannot Count: An Open-Data Framework for Bus Route Rationalisation and Fleet Sizing under Demand-Data Scarcity"
FIGURE_MARKER = re.compile(r"^\s*\[FIGURE\s+([0-9]+[A-Za-z]?)\]\s*$", re.I)
FIGURE_KEYS = {"1": "2", "2": "3", "3": "6", "4": "7", "5": "8", "6": "9"}


def _normalise_figure_markers(md: str) -> str:
    out = []
    for line in md.replace("\r\n", "\n").split("\n"):
        m = FIGURE_MARKER.match(line)
        if m:
            key = FIGURE_KEYS.get(m.group(1))
            if key:
                out.append(f"> [FIGURE {key} HERE]")
                continue
        out.append(line)
    return "\n".join(out)


def _renumber_caption(key: str, caption: str) -> str:
    if key == "2":
        return "**Figure 1.** Data intensity and planning output in the 56 studies coded on both dimensions. All six full plans were coded at level 4."
    if key == "6":
        return "**Figure 3.** Route catchments under straight-line and walking access. The median reduction is 37.4% of the straight-line count. Relative to the walking count, the median excess is 59.7%."
    # The source figure captions are keyed to the full paper; this compact
    # reference draft presents only six figures, numbered in marker order.
    number = {value: name for name, value in FIGURE_KEYS.items()}[key]
    caption = re.sub(r"\*\*Figure\s+[^.]+\.\*\*", f"**Figure {number}.**", caption, count=1)
    caption = re.sub(r"\s*\[CL-[^\]]+\]", "", caption)
    return caption


def _add_header(doc) -> None:
    for section in doc.sections:
        p = section.header.paragraphs[0]
        p.alignment = WB.WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_after = WB.Pt(0)
        r = p.add_run("Author reference draft")
        r.font.name = WB.FONT; r.font.size = WB.Pt(8); r.font.italic = True
        r.font.color.rgb = WB.RGBColor(0x66, 0x66, 0x66)


def _build_docx(source: Path, output: Path) -> tuple[Path, list[str]]:
    bib = CI.load_bib()
    cited: list[str] = []
    missing: set[str] = set()
    doc = WB.new_doc(TITLE)
    _add_header(doc)
    p = doc.add_paragraph(); p.alignment = WB.WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = WB.Pt(4)
    r = p.add_run(TITLE); r.bold = True; r.font.name = WB.FONT; r.font.size = WB.Pt(16)
    p = doc.add_paragraph(); p.alignment = WB.WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = WB.Pt(12)
    r = p.add_run("Author reference draft"); r.italic = True; r.font.name = WB.FONT; r.font.size = WB.Pt(9.5)
    r.font.color.rgb = WB.RGBColor(0x66, 0x66, 0x66)

    text = source.read_text(encoding="utf-8")
    text = text.removeprefix("# " + TITLE + "\n\n")
    markers = [m.group(1) for line in text.splitlines() if (m := FIGURE_MARKER.match(line))]
    if markers != list(FIGURE_KEYS):
        raise ValueError(f"Check figure numbering: {markers}")
    rendered = CI.render(text, bib, cited, missing)
    if missing:
        raise ValueError(f"Unresolved citations: {sorted(missing)}")
    # Restrict figures to the six explicit markers and renumber their captions.
    old_caps = dict(WB.FIG_ID)
    old_mentions = WB.FIG_MENTION
    WB.FIG_ID = {key: (stem, _renumber_caption(key, cap)) for key, (stem, cap) in old_caps.items() if key in FIGURE_KEYS.values()}
    WB.FIG_MENTION = re.compile(r"(?!x)x")
    try:
        WB.render(doc, _normalise_figure_markers(rendered), clean=True, placed=set(), fig_home=None)
    finally:
        WB.FIG_ID = old_caps
        WB.FIG_MENTION = old_mentions
    if cited:
        WB.references(doc, cited, bib)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return output, sorted(missing)


def _word_com_pdf(docx: Path, pdf: Path) -> Path:
    try:
        import win32com.client  # type: ignore
    except ImportError:  # pragma: no cover - fallback for the lean project venv
        def quote(path: Path) -> str:
            return str(path.resolve()).replace("'", "''")
        command = (
            "$ErrorActionPreference='Stop'; "
            "$w=New-Object -ComObject Word.Application; $d=$null; "
            "try {$d=$w.Documents.Open('" + quote(docx) + "',$false,$true); "
            "$d.ExportAsFixedFormat('" + quote(pdf) + "',17,$false); } "
            "finally {if ($d) {$d.Close($false)}; $w.Quit()}"
        )
        subprocess.run(["powershell.exe", "-NoProfile", "-STA", "-Command", command], check=True)
        return pdf
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    document = None
    try:
        document = word.Documents.Open(str(docx.resolve()), ReadOnly=True, AddToRecentFiles=False)
        document.ExportAsFixedFormat(OutputFileName=str(pdf.resolve()), ExportFormat=17,
                                     OpenAfterExport=False, OptimizeFor=0, CreateBookmarks=1)
    finally:
        if document is not None: document.Close(False)
        word.Quit()
    return pdf


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", type=Path, default=ROOT / "manuscript.md")
    ap.add_argument("--docx", type=Path, default=ROOT / "manuscript.docx")
    ap.add_argument("--pdf", type=Path, default=ROOT / "manuscript.pdf")
    args = ap.parse_args()
    source = args.source.resolve()
    if not source.exists(): ap.error(f"source not found: {source}")
    docx, _ = _build_docx(source, args.docx.resolve())
    _word_com_pdf(docx, args.pdf.resolve())
    print(f"wrote {docx}\nwrote {args.pdf.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
