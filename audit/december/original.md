# Original sections 1, 3 and 7: quantitative-claim / citation audit

Audit scope: original manuscript files `paper/sections/01_introduction.md`,
`03_study_area.md`, and `07_discussion.md`. “Internal” means reproducible from the
paper repository/companion pipeline; “external” means a published or administrative
source is needed in the manuscript. Line numbers refer to the files as inspected on
2026-12-17.

## Section 1 — Introduction

| Location | Quantitative claim | Evidence/source locator | Status / citation problem |
|---|---|---|---|
| §1.1, lines 15–17 | Urban population 490m (2026) → 763m (2047), >270m increase | CSE & CITIES Forum (2026) is named in text; no local page/table or source file | **External citation incomplete.** Supply exact report, page/table, projection definition and base year. |
| §1.1, lines 19–21 | 0.13–0.14 buses/1,000; MoHUA benchmark 0.44; “nearly 70% below” | CSE & CITIES Forum (2026), MoHUA (2014), Pucher et al. named; `references_UNVERIFIED.md:116–124` says the cited Pucher Transport Policy article is 2005, not 2007 | **Needs page-level evidence and arithmetic/denominator check.** Correct Pucher year before submission; do not let Pucher support a MoHUA benchmark unless it actually does. |
| §1.1, lines 22–24 | >400 Class-I cities lack organised municipal bus network; <15 Indian agencies publish GTFS | CSE & CITIES Forum (2026) named; no local supporting dataset/page | **Two external claims lack locators.** Cite separate source pages/tables (and define Class-I and what counts as “publish”). |
| §1.2, lines 48–53 | Metro >US$40m/km, BRT US$2.5m/km, rationalisation <US$0.05m/km | Badami & Haider (2007) named; `references_UNVERIFIED.md:127+` flags title/scope issue | **Citation/transfer problem.** Verify each figure appears in the source; state 2007-dollar base or inflation-adjust. The source may discuss BRT/metro policy but not the claimed rationalisation unit cost. |
| §1.3, lines 73–110 | Transit-network-design literature and implied frequency equation | Ceder (2007), Guihaire & Hao (2008), Ibarra-Rojas et al. (2015); `references.bib` entries exist | **Qualitative support mostly present, but equation is missing** (`<formula>` placeholder, lines 87–90/105–110). Add/verify the exact equation and cite the operational source; do not infer it editorially. |
| §1.4, lines 132–140 | 10 districts; 15,948 km²; 6.58m; nine Jhelum bridges; 640+ legacy routes; 38–42 Soura/Lal Ded permits; 64.5% female CHALO ridership; 2.5m tourists/year | Internal numbers align with `MASTER_CONTEXT.md:15–30` / `paper/CLAIM_LEDGER.md` for current plan, but female ridership and tourists have no claim IDs or module | **Mixed.** Add administrative/geospatial locators for area/bridges/routes/corridor count. Female 64.5% requires CHALO source + new ledger ID or deletion. Tourist 2.5m requires dated JKTDC/J&K Economic Survey source. |
| §1.5, lines 186–191 | Restructures 644 legacy permits into 186 corridors across 10 districts | `paper/CLAIM_LEDGER.md:35–38` (CL-05/06); `data/MANIFEST.md:64–67` | **Internally supported.** Cite ledger/module or primary output in final paper; call 644 “engine input rows” (614 permits + 30 synthetic SSCL), not 644 legacy permits. |
| §1.5, lines 204–208 | 1.3× tourist multiplier on eight routes; 285,914 synthetic headcount | `paper/CLAIM_LEDGER.md:60` (CL-30), source `a02b_faithfulness` | **Internally supported but not external validation.** Label explicitly as modelled/synthetic and sensitivity-tested; do not call it observed seasonal demand. |

Additional section-1 issue: citation formatting varies (“CSE & CITIES Forum 2026” vs
“CSE-CITIES Forum, 2026”; lines 17 and 23). Standardise author–date parentheses.

## Section 3 — Study area and data

| Location | Quantitative claim | Evidence/source locator | Status / citation problem |
|---|---|---|---|
| §3.1, lines 29–38 | Ten districts; 15,948 km²; WorldPop denominator 6,584,762; 10 districts/39 tehsils | `paper/CLAIM_LEDGER.md:41–44` (CL-11–14); `DATA_AVAILABILITY.md:18–20,42` | **Internally supported.** Resolve 6,584,762 vs raster 6,584,763 explicitly (active engine denominator vs zonal sum). OSM boundary source/licence still needs a citable data citation. |
| §3.2, lines 47–53 | WorldPop 2026 at 100m; 2,431 POIs/63 categories; 1,588/2,431 = 65.3% in Srinagar | `paper/CLAIM_LEDGER.md:50–51` (CL-20/21); `DATA_AVAILABILITY.md:18–19,34` | **Internally supported.** Cite the processed POI file/table and WorldPop accession/version; “all POIs” is dataset-universe language, not a census of opportunities. |
| §3.3, lines 72–79 | 614 route records = 445 private permits + 169 corporation services; +30 electric-bus routes = 644 rows | `paper/CLAIM_LEDGER.md:31,35` and `data/MANIFEST.md:64–67` | **Partly supported.** 614/30/644 are ledger-backed; 445+169 split needs a source locator in the register/timetable (not found in the ledger summary). Clarify 644 as engine rows, not all legacy permits. |
| §3.4, lines 84–94 | OSM graph 961,927 nodes, 973,569 edges, 23,323km; GPS 2,526 runs/2,426 matched/157 accounts, 6 Feb–29 Jun 2026 | `paper/CLAIM_LEDGER.md:48,52` (CL-18/22); `DATA_AVAILABILITY.md:18,22` | **Internally supported but denominators need definition.** 23,323km is padded bbox; ledger also reports 18,533.2km inside districts. Explain which is inventory vs analysis graph. GPS is human-trace data: retain ethics/consent statement (FLAG 3-D). |
| §3.5, lines 106–113 | 614→157 corridors; mean 3.91; max 42; 71.0 pp unit change +0.2 pp genuine consolidation; 156/157 = 99.4% | `paper/CLAIM_LEDGER.md:31–40` (CL-01–10); `data/MANIFEST.md:64–67` | **Internally supported.** “0.2 pp” should match ledger’s exact 0.16 pp; state clustering resolution (11m) and avoid “route reduction” shorthand. |
| §3.5, lines 115–119 | WorldPop 6,584,763 vs Census 6,888,475; ratio 0.956; implied −0.30%/yr | `paper/CLAIM_LEDGER.md:41–44`; `DATA_AVAILABILITY.md:19,23,76` | **Internally supported, external primary sources need citations.** Cite WorldPop product/version and Census PCA table; call the implied CAGR a calculation, not a measured demographic rate. |
| §3.5, lines 122–128 | ρ=0.915; 142/186 routes consistent, median error 0.245%, r=0.995; 44 substituted | `paper/CLAIM_LEDGER.md:53–55` (CL-23–25); derived tables `table02c_osm_completeness`, `a02b_faithfulness` | **Internally supported.** “licenses”/“warrant” is too strong for n=10 district correlation; report p=0.0002 and limitations if making completeness inference. |
| §3.5, lines 130–138 | Runtime MAPE 65.1%; plan/observed one-way MAPE 47.6%; median ratio 0.51; 66/186 recurring GPS routes; 183/186 roads used | `paper/CLAIM_LEDGER.md:45–49,65` (CL-15–19, CL-35); `data/derived/v04_gps_validation.json` | **Internally supported with important scope caveat.** Ledger denominators are 14 corridors for 65.1%, 5 matched corridors for 47.6%/0.513; 66 observed is a lower bound, not dormancy. Cite data product and ethics statement. |
| §3.6, lines 142–166 | Fixed seed 20260823; GPL-3.0; all code/data released; 6/22 modules executed | `CLAIM_LEDGER.md` and `IMPLEMENTATION_AND_QA_PLAN.md:119`; FLAG 3-E | **Reproducibility wording is scoped correctly only if retained.** “All analysis code released” ≠ fully reproducible; cite exact repository commit/version and preserve the 6/22 disclosure. |

## Section 7 — Discussion and policy implications

| Location | Quantitative claim | Evidence/source locator | Status / citation problem |
|---|---|---|---|
| §7.2, lines 54–56 | Headway standards 15/20/35 urban/peri-urban; hard 50-minute rural ceiling | Engine constants/output; `paper/CLAIM_LEDGER.md:66` (fleet baseline) and plan CSV | **Internal policy/model parameter, not external fact.** Cite the plan version and label as policy choice; do not present as a validated maximum-wait standard without authority adoption. |
| §7.2, FLAG 7-A lines 63–69 | 458 permit rows merged | `paper/CLAIM_LEDGER.md:35–38`; `data/MANIFEST.md:66` | **Internally supported.** “135 permits” in attachment is legacy/prohibited framing; keep 458 and explain row-vs-corridor unit. International resistance evidence is missing and must be added before retaining the paragraph. |
| §7.4, lines 83–87 | E-bus backbone has 15-min headway and published ridership aggregates | `CLAIM_LEDGER.md:80,84` (CL-50/54), CHALO-derived tables | **Internal/secondary operator evidence.** Cite the actual CHALO publication/data release and identify circularity; 15-minute headway is plan/operator metadata, not independent validation. |
| §7.5, lines 106–121 | Sobol indices: spare ratio 55%/94%; pace 45%/32%; population weight 93%; tier stability 97.8%; coverage 97%; 20.3% at 300m and 34.5% at 800m | `paper/CLAIM_LEDGER.md:88` (CL-58), `table07b_mc_intervals.md` and a09 outputs | **Internally supported, but “variance” needs regime labels.** The text compresses Fleet A/B indices and should cite table/figure plus Saltelli N=1,024; 20.3/34.5 are sensitivity outputs, not external benchmarks. |
| §7.6, lines 126–137 | OSM ρ=0.915; >400 Class-I cities | `CLAIM_LEDGER.md:53`; §1.1 claim | **ρ internally supported but inference limited (10 districts).** >400 remains externally uncited; cross-reference §1.1 only after adding the exact CSE/CITIES page and definition. |
| §7.7, lines 146–153 | 303 buses/63 routes = 30% fleet; 22.4% residents = 92% of full 1,011-bus coverage; half reach 54 buses, 90% reach 264 | `CLAIM_LEDGER.md:91` (CL-61); `paper/tables/table08b_funding_sequence.md:1` | **Internal, but table conflict:** table header says 299 allocated to 63 routes, while prose says 303 buses. Reconcile before submission; state greedy/order-dependent and coverage-only (not ridership). |
| §7.8, lines 177–185 | WorldPop 4.4% below Census; MAPE 65.1%; ratio 0.51; 1.3× on 8 routes adds 285,914 synthetic persons | `CLAIM_LEDGER.md:13,15–17,30` (CL-13,15–17,30) | **Internally supported, with scope caveats.** 4.4% is rounded from 0.956 ratio; runtime statistics have small matched-corridor denominators; tourist figure is synthetic, not arrivals. |

## High-priority fixes before submission

1. Add exact page/table/URL locators for every §1 external statistic (CSE/CITIES, MoHUA,
   GTFS count, Badami–Haider costs, CHALO female share, tourist arrivals). Correct the
   Pucher year (the local verification note says 2005, not 2007).
2. Reconcile §7.7’s 303-bus prose with `table08b_funding_sequence.md`’s 299 allocated
   buses; retain the 303/30% value only if the table is regenerated to the same rule.
3. Standardise internal denominators and labels: 614 permits + 30 synthetic routes =
   644 engine rows; 6,584,762 active denominator vs 6,584,763 raster sum; 23,323km
   padded bbox vs 18,533.2km within the district union.
4. Preserve ethics/consent language for the 2,526-run driver GPS corpus and cite the
   companion data release/commit. Do not describe 66/186 app-observed routes as a
   dormancy rate.
