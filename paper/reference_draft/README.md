# Kashmir bus service planning | Reference manuscript

**18 December 2026** · [Check manuscript corrections, source locations and open questions](../../audit/december/README.md) before using older figures.

[Read the PDF](manuscript.pdf) · [Edit the Word copy](manuscript.docx) · [Read the source](manuscript.md) · [Original coauthor sections](../sections/) · [Claim ledger](../CLAIM_LEDGER.md)

This independent AI-assisted rewrite is a reference for the authors. The shared Google document was read only. The 18 December export supplies the title, eight sections and 54 numbered subsections. Section 5.14 adds the questionnaire. The outline determines the sequence, including a separate study area, a separate validation section and a combined discussion and policy section. The two published examples informed the presentation of the survey, the distinction between findings and interpretation, and the move from operational evidence to recommendations. See the [2023 passenger satisfaction study](https://doi.org/10.1016/j.tranpol.2023.07.009) and [2025 shared mobility study](https://doi.org/10.1016/j.tranpol.2025.02.013). The editable layout is single-column. It does not reproduce the journal masthead or publisher typesetting.

## Author review map

The identifiers below refer to the [ledger](../CLAIM_LEDGER.md). Figures are renumbered for the shorter manuscript. The [earlier working draft](../Kashmir_Manuscript_Working_Draft.pdf) retains its own numbering and editorial history.

| Section | Evidence | Author check |
|---|---|---|
| Abstract, 1 and 8 | CL-01–09, 28, 45, 56–57 | Keep the division-wide scope. Distinguish the stability of the analytical tiers from agreement with administrative priorities. |
| 2 | CL-62–66, [review files](../literature_review/) | Confirm screening and coding with the review authors. The review sample supports a bounded gap claim. |
| 3 | CL-01, 11–14, 18, 20–25, 54, 67–69 | Confirm administrative dates and data permissions. The coverage calculation uses the active denominator from CL-11. |
| 4 | CL-24–25, 29–34, 37–39, 55–59, [technical source](../sections/04_methodology.md) | Verify route matching, exceptions, assumed operating constants and the regional load rule before adopting the equations. |
| 5.1–5.6 | CL-01–09, 37–39, 70, 26–28, 36, 40, 42–43, 55, 59 | Confirm terminal aliases and intermediate stops. There is no complete historical geometry for road-length change. |
| 5.7–5.13 | CL-37–39, 41, 44–52, 56, 60 | Confirm the deployment unit and service day. Check provisional cost and emissions assumptions. |
| 5.14 | CL-67–69, [scan comparison](../../data/derived/survey_scan_check.json) | Obtain field protocol and human transcription checks before releasing outcomes. |
| 6 | CL-15–19, 31–35, 53–58 | Confirm matched samples and distinguish the calibration overlap from independent tests. |
| 7 | CL-08–09, 39, 45, 54, 58, 61 | Review feasibility with operators. The sequencing example measures additional coverage only. |

## Before circulation as a submission

Resolve the bracketed prompts in §§3.6 and 5.14. Keep the August observations separate until the authors establish provenance. Confirm the author list, contributions, ethics, competing interests, funding, acknowledgements and AI disclosure. Verify the references against the original works, resolve the [open decisions](../PENDING_DECISIONS.md) and trim to the final journal word allowance. To verify the heading sequence after rebuilding, run python paper/reference_draft/check_outline.py with the 18 December Google Doc text export as its argument.

## Rebuild

From the repository root on Windows with the paper environment and Microsoft Word available, run `.venv/Scripts/python.exe paper/reference_draft/build.py`. Edit manuscript.md first. The renderer uses the existing bibliography and generated figure files. Equations and plots are embedded as images in Word. The build replaces only this directory's Word and PDF outputs.
