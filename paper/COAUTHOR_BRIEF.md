# Kashmir bus network | Coauthor review, 17 December 2026

Start with the [working PDF](Kashmir_Manuscript_Working_Draft.pdf) or [editable Word draft](word/Kashmir_Manuscript_Working_Draft.docx). The [section files](sections/) are the source for revisions. The survey method is on PDF pages 22–23 and the record audit on page 28. Earlier standalone methodology files predate this addition.

**The main finding is that route priorities hold up better than the fleet estimate.** Passenger experience raises a separate question. Can someone who lives near a proposed route reach the stop, catch a bus and complete the trip with a reasonable wait? The available survey files document what was asked. They do not yet establish what changed.

## How to use the shared draft

The Google document was consulted read-only on 17 December. Its opening abstract outline and highlights still use the earlier Srinagar plan. Later material describes the Division, includes the corrected GPS sample and gives the updated fleet range. Use the table below when rewriting the opening. The local October methodology incorporates reviewer decisions. The local branch also includes the literature review merged on GitHub.

The **planning area** is Kashmir Division. The **passenger questionnaire** concerns Srinagar. The **August observations** describe selected services and need independent documentation. Do not join these sources on the basis of a place name. The GPS evidence comprises 2,526 service runs (CL-18). It can test journey times but cannot identify passenger numbers.

Prashant and Misti can complete results first. Avny, Krishnan and Prashant can then reconcile validation with the field team. Ankit, Avny and Misti can interpret the policy trade-offs in §7. Misti and Avny can align the introduction with the claims, Sharvesh can check the review, and Krishna can document the two geographic scales. Prashant, Ankit and Sharvesh can finalise the abstract last.

## Figures to use consistently

| Question | Evidence from the [claim ledger](CLAIM_LEDGER.md) | Interpretation |
|---|---|---|
| What was consolidated? | 614 records describe 157 distinct corridors. The plan retains 156 (CL-01, CL-02, CL-08). | A change in counting units explains most of the apparent reduction. |
| Who can walk to service? | Of 6,584,762 residents across ten districts, 35.5% fall inside straight-line buffers and 24.2% within walking-network reach. Only 10.4% have access at a headway of 15 minutes or less (CL-11, CL-28, CL-42). | This comparison changes the measurement method. It measures no change over time. |
| What can procurement rely on? | Published fleet 1,011. The middle 90% of simulations span 989–1,058 under specified assumptions and 1,130–1,266 with observed urban and peri-urban pace. Tier agreement is 97.8% (CL-55–57). | Report the speed assumption with each range. GPS measures supply. |
| What does phasing cost? | 303 buses reach 22.4% of residents, about 92% of full-plan reach (CL-61). Consolidation leaves 13,087 residents outside the modelled catchment who previously had access (CL-45). | Coverage-first sequencing does not guarantee equitable service or enough capacity. |
| Is demand established? | The CHALO comparison reuses calibration information and fails its benchmark (CL-54). Expert elicitation and corridor boarding counts remain open. | Keep the circularity disclosure before the benchmark. |

## Survey evidence and release checks

The [intake audit](../data/derived/survey_intake.json) counts files and transcription quality (CL-67–68). Parts 04 and 05 each contain 36 paired forms. Parts 09 and 10 each contain 35 pairs plus one loose side. Verify the boundary against the original forms before joining them. Check duplicate forms independently of the handwritten numbers. Neither 142 paired forms nor 144 spreadsheet rows establishes the number of eligible people.

The [direct PDF review](../data/derived/survey_scan_check.json) supersedes the workbook for legibility (CL-69). B1 asks about walking to the stop, B2 about waiting there. The printed age check says 18 or over. The workbook mislabels both B1 and the age threshold. Of 143 front pages, 126 show a Yes mark and 17 have no clear selection. Among paired forms, 125 show both participation and adult-age marks. Do not interpret a mark as ethics approval or permission to publish.

| PDF part | Fronts with readable B2 pairs | Both values match workbook | Paired forms with both marks |
|---|---:|---:|---:|
| 04 | 36 | 4 | 28 |
| 05 | 36 | 5 | 32 |
| 09 | 36 | 6 | 33 |
| 10 | 35 | 5 | 32 |

We read the page images before comparing the workbook values. We inspected enlarged crops for disagreements and rotated inverted reverse pages. These were AI-assisted readings, pending human verification. Other trip measures have only a preliminary transcription. Satisfaction ratings and free text have not been verified. A visible mark near a box can be ambiguous. Check the original sheets before defining the sample.

1. **Field team** — Confirm all batches, dates, stops, recruitment, eligibility, consent procedure, ethics determination and permission to publish aggregates. Identify the affected service, start date and meaning of each column. Ask whether part 10 covers a different location, survey round or service before pooling the batches. Keep the August observations in decision A2 separate unless provenance links them.
2. **Data team** — Independently transcribe eligible forms twice, reconcile differences against the scans and retain a restricted correction log. Distinguish missing, cannot recall and zero. Separate baseline-only forms from confirmed comparisons. Keep raw scans, free text and trip endpoints out of Git.
3. **Results team** — For each measure show the eligible denominator, missing pairs and complete pairs. For times and fares report the median within-person difference and interquartile range. For ordered ratings show how many improved, stayed the same or worsened. Check scale direction and omit inapplicable responses. Label retrospective reports explicitly. No extrapolation to the Division or causal attribution to the plan.

## Where each author can contribute

| Section | Revision requested |
|---|---|
| §1 | Explain why a city questionnaire cannot supply corridor demand for a division-wide design. Update the roadmap to include §4.12 and §5.14. |
| §2 | Keep the merged literature review. Relate passenger-reported access to the walking-network measure and distinguish stated experience from observed boardings. |
| §3 | Describe the Srinagar sample separately from the ten-district planning area once field details are verified. |
| §§4–6 | Replace the intake-only text with verified methods and paired summaries when available. Keep the boarding-count proposal separate. |
| §7 | Discuss how walking and waiting can move in opposite directions. Check the implications for people who lose access. Avoid attributing survey answers to an unverified intervention. |
| Abstract and §8 | Add a passenger finding only after the eligibility, timing and transcription checks. Keep fleet uncertainty visible. |

The draft remains over the journal word budget. Resolve [author decisions](PENDING_DECISIONS.md), including ethics, contributions and anonymisation, before submission. For the original OCR audit run `.venv/Scripts/python.exe tools/survey_intake.py E:/survey`. To reproduce the comparison run `.venv/Scripts/python.exe tools/survey_scan_check.py E:/survey` with openpyxl and pypdfium2 installed. This requires the restricted scan_review.csv transcription alongside the original files. The script compares readings and does not perform handwriting recognition. Both commands print aggregate diagnostics only.
