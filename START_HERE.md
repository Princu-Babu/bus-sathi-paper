# Bus Sathi | Coauthor guide

**18 December 2026 · Author review**

[Read the manuscript](paper/reference_draft/manuscript.pdf) · [Download Word](paper/reference_draft/manuscript.docx) · [Review the evidence](audit/december/README.md) · [Continue in Codex](CONTINUE_IN_CODEX.md) · [Project links](LINKS.md)

## Which version should I use?

Start with [Planning What You Cannot Count](paper/reference_draft/manuscript.md). The reference draft follows the shared outline through all eight sections and 54 original subsections. Section 5.14 adds the survey. The [original sections](paper/sections/) and earlier working drafts preserve the authors’ contributions. Confirm final language and attribution with the team. Use the shared Google document for reference only.

1. Choose your section. Review the [author map](paper/reference_draft/README.md) and [pending decisions](paper/PENDING_DECISIONS.md).
2. Find the passage in [line_index.csv](audit/december/line_index.csv) under Revised. Check the field or calculation in [locators.txt](audit/december/locators.txt) and the [verification results](audit/december/checks.csv). A source candidate still needs checking.
3. For published evidence, inspect [citation status](audit/december/bibliography.csv) and [literature notes](audit/december/literature.md). Confirm the actual page or table before retaining a claim. Record unresolved items for the lead author.
4. Make edits on a personal branch. Submit a draft pull request against `codex/srinagar-survey-review` with changed claims, supporting evidence and remaining questions.

## Get a working copy

Install Git LFS before cloning. You can read the manuscript without running Python.

```sh
git lfs install
git clone --single-branch --branch codex/srinagar-survey-review https://github.com/Princu-Babu/bus-sathi-paper.git
cd bus-sathi-paper
git lfs pull
git switch -c codex/your-name-section
```

For numerical checks use Python 3.14 in a fresh environment with pandas and NumPy. Run `python audit/december/check.py` on the unmodified draft. The script checks a source digest and retrieves the earlier rewrite from Git. Update the locators before refreshing that digest. For the analysis see [reproduction instructions](REPRODUCIBILITY.md) and [requirements](requirements.txt). The [build guide](paper/reference_draft/README.md) covers Word export.

## Restricted material

Keep the encrypted author supplement outside the checkout. Obtain access through the project lead. The repository contains aggregate scan checks. Human review of handwriting, recruitment, ethics, consent and service exposure is pending. Avoid passenger outcome claims until these questions are resolved.

The public driver table contains independently sorted distributions. Values on the same row are unrelated. Use the accompanying metadata for counts. Historical snapshots and earlier repository versions may contain restricted records. Do not redistribute them.

For AI assistance, open the local checkout, paste [the handoff](CONTINUE_IN_CODEX.md) and name your section. A chat link is optional. Never send private files or credentials to an external service without appropriate permission.
