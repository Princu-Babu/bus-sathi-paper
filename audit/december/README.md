# Evidence review • 18 December 2026

Use the [revised manuscript](../../paper/reference_draft/manuscript.md) with this review. Where the older [claim ledger](../../paper/CLAIM_LEDGER.md), original sections or earlier PDFs differ, reconcile the values below before quoting them. The earlier work remains intact. This is a working record for authors. A successful calculation does not establish that the inputs represent real service.

## How to challenge a sentence

1. Filter [line_index.csv](line_index.csv) by Version and Lines, or search Text for the phrase. Revised covers 669 fragments, 721fb07 covers 632 and Original covers 1,560 across nine Markdown files. Lines refer to Markdown, not PDF pagination. A row may be a sentence, heading, table row, equation or part of a paragraph.
2. Read **Revised source notes** first. [locators.txt](locators.txt) links revised line ranges to fields, formulas and limits. Resolve codes such as a09 in [derived results](../../data/derived/). For original §§1, 3 and 7 see [original.md](original.md). For §2 see [literature.md](literature.md). Check other original sections against the revised topic and the underlying files. Prior drafts can contain superseded results.
3. Ledger pointers and file candidates are inferred from section context unless the paragraph specifies a claim ID. Citation keys can apply to the whole paragraph. Challenges are keyword prompts, including some false positives on corrected wording. Numeric strings include section numbers and years and may miss words, signs or mathematical notation. An empty flag is not a pass.
4. Trace the row back to the file and field, check units and inclusion criteria, then record the source page, table or calculation and reviewer before signing off. Assertions about institutions, people and deployment require primary records. Conditional recommendations are author judgements.
5. [checks.csv](checks.csv) lists 32 direct tests including seven survey subtotal checks. Run `python audit/december/check.py` from the paper repository with dependencies installed and history through 721fb07 or the packaged snapshot. The source digest stops stale line assignments. Recheck ranges after editing. These tests reuse saved analyses and do not rerun routing, simulations or fieldwork.

## Corrections to carry into every author draft

| Topic | Defensible reading | Evidence |
|---|---|---|
| Service inventory | 644 model rows include the backbone. 186 active plus 458 absorbed. Fleet 187 + 754 + 70 = 1,011. The 794 sum of route ceilings precedes reserves and operational floors. | Raw rationalised CSV, checks, see locators.txt |
| Access | Median reduction with Euclidean denominator 37.4%. Median excess with walking denominator 59.7%. Network union reductions use a different calculation. Modelled exposure of 3,822–13,087 residents cannot measure riders displaced. | a02, a12, see locators.txt and 284–288 |
| Priorities | All 20 high-priority routes assigned the lowest analytical tier are protected backbone routes. | a04 joined to raw routes, see locators.txt |
| Simulation | Replace 97.8% and 179 with 97.3% median agreement and 178 routes strictly above 80% stability. 5,000 draws and 14,336 Sobol evaluations refer to different experiments. Fleet 5th–95th percentiles A 989–1,058, B 1,130–1,266, moving variant 1,093–1,342. Reserve total effects 0.95 and 0.58. | a09 draws, stability and indices, see locators.txt |
| Validation | Initial OSM grid correlation 0.312 failed. Microsoft was exploratory. Trip definitions reverse the operator benchmark direction. Signed GPS bias of +1.4% can coexist with 28.4% mean absolute percentage error. Five retimed routes cannot validate all routes. | v01, v02, v04, q01, see locators.txt |
| Service and costs | Avoid a common 31.4-minute threshold. Gross cost ranges are conditional on operating day and vehicle assumptions. The 303-bus budget funds 299 buses across 63 routes. | a13, a14, a15, see locators.txt and 403–405 |
| Passenger forms | 143 fronts, 142 pairs, 126 apparent yes marks and 125 paired forms with both apparent marks. Only 20 exact OCR pairs on the two checked fields. No approval or participation inference. | survey_scan_check, see locators.txt |

## Evidence still needed

- Ask the field lead about dates, sites, sampling, which routes were operating, the intervention assessed, missing sides, consent procedure, ethics oversight and permission for analyses and sharing. Resolve handwriting independently before reporting respondent outcomes.
- Verify WorldPop release and OSM extraction dates with acquisition logs. A [WorldPop catalogue](https://hub.worldpop.org/geodata/listing?id=135) cannot identify the exact input by itself. Preserve the raster and its checksum.
- In data/raw/existing-routes.csv the first 445 records have 347 MPV, 94 LPV and 4 HPV entries. The next 169 have 76 Regular, 49 City, 43 MPS and one MTS bus. These labels alone cannot prove operators. Check the three Goods Service entries. In data/raw/chalo_ridership.csv the passenger count share 7,504,621 / 11,632,326 rounds to 64.5%. This counts passenger events, not distinct women.
- Confirm operating cost sources, observed trip definition, original route paths, the limits of the GPS sample and the pre-analysis chronology. Engine line references use the companion [engine](https://github.com/Princu-Babu/kashmir-transit-rationalisation/tree/c8cab92). Check local changes against the archived copy.

## Citation status

[bibliography.csv](bibliography.csv) covers 77 citation keys. 51 matched the fields checked, five years differed, one author differed and 20 remained unresolved in that run. Cached records can lack authors. Compare online and issue dates before changing years and check OECD corporate authorship. Metadata does not establish claim support. [Verification script](verify_bibliography_crossref.py) requires network access for uncached entries.

Follow-up to the literature notes and CSV for Ergun and Kesten. The [journal PDF](https://journal-backups.lon1.digitaloceanspaces.com/uploads/main/article/article1380785567_Ergun%20and%20Kesten.pdf) confirms the authors, 2011 publication, DOI and assignment discussion on pp. 5865 and 5868. The CSV preserves the automated lookup outcome. For all abstract-only checks, locate full passages before relying on detailed methods. Neither older text nor the private Google export has received independent source verification for every sentence.
