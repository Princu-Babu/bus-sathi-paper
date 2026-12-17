# Section 2 citation evidence audit

**Scope.** `paper/reference_draft/manuscript.md`, §2.1–§2.8.  Locators marked
“OpenAlex abstract” are the abstract returned for the DOI in the OpenAlex
works API (17 December 2026); the DOI is included so the record is
reproducible.  “Local full text” refers to `paper/literature_review/04_fulltext_verification.md`,
which records page/section-level checks for the two papers available locally.

**Ratings:** Supported = the cited source's stated object/result supports the
sentence; Partial = the source supports the general idea but not every detail
or the sentence is broader than the abstract; Weak = bibliographic/abstract
evidence is insufficient and the sentence should be narrowed or checked in the
full paper.  This is an evidence audit, not a claim that the cited studies are
methodologically comparable to Kashmir.

## §2.2 Network design and service revision

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Ibarra-Rojas et al. 2015 (`ibarrarojas2015planning`) | DOI 10.1016/j.trb.2015.03.002, OpenAlex abstract; review of planning, operation and control of bus systems. The abstract record is bibliographic-only, so it does not expose the route/frequency distinction asserted here. | Weak—verify in full text or soften to “reviews distinguish…” |
| Durán-Micco & Vansteenwegen 2022 (`duranmicco2022survey`) | DOI 10.1007/s12469-021-00284-y, OpenAlex abstract; survey explicitly concerns transit network design and frequency setting. | Supported for the broad design/frequency framing; not necessarily the claim that each changes the other’s attractiveness. |
| Cipriani et al. 2012 (`cipriani2012transit`) | DOI 10.1016/j.trc.2010.09.003, OpenAlex abstract; title/record identifies a transit-network-design procedure and large-urban-area application. | Partial—check that passenger-flow/user/operator costs are explicit. |
| Szeto & Wu 2011 (`szeto2011simultaneous`) | DOI 10.1016/j.ejor.2010.08.020, OpenAlex abstract record; title identifies simultaneous bus route design and frequency setting in Tin Shui Wai. | Partial—supports simultaneous route/frequency design; user/operator-cost wording needs full-text check. |
| Ergun & Kesten 2011 (`ergun2011alteration`) | DOI 10.5897/SRE11.814, Crossref-verified bibliography in `references.bib`; no local abstract/full text located. | Weak—do not retain the specific “passenger assignment informed revision” wording without checking the paper. |
| Hoonsiri et al. 2020 (`hoonsiri2020energy`) | OpenAlex abstract, DOI 10.3390/en13225963; states that overlapping Bangkok routes were reduced and evaluates waiting time, fuel and CO₂ effects. | Supported for overlap/reduction and onboard/passenger consequences; “onboard counts” is not visible in the abstract—verify. |

## §2.3 Inferring passenger movements

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Barry et al. 2009 (`barry2009use`) | OpenAlex abstract, DOI 10.3141/2112-07; entry-only AFC is mined to estimate linked trips, including inferred alighting and estimated bus boarding locations. | Supported. |
| Wang et al. 2011 (`wang2011bus`) | OpenAlex abstract, DOI 10.5038/2375-0901.14.4.7; trip-chaining smart-card and AVL data infers bus OD and is compared with manual survey data. | Supported. |
| Alsger et al. 2015 (`alsger2015use`) | OpenAlex abstract, DOI 10.3141/2535-10; smart-card transactions generate OD matrices and sensitivity to walking/transfer assumptions is assessed. | Supported. |
| Pinelli et al. 2016 (`pinelli2016data`) | OpenAlex abstract, DOI 10.1109/TITS.2015.2496783; mobile-phone trajectories infer movements, generate candidate routes, and support frequency setting. | Supported. |
| Chen et al. 2014 (`chen2014bplanner`) | OpenAlex abstract, DOI 10.1109/TITS.2014.2298892; taxi GPS identifies hot pickup/drop-off areas and is used to construct night-bus routes. | Supported. |
| Luo et al. 2020 (`luo2020can`) | OpenAlex abstract, DOI 10.1007/s11116-019-09990-w; network centrality indicators are regressed against passively measured passenger flows, with correlation—not causality—emphasised. | Supported for “require observations for estimation/evaluation”; qualify “predict link flows” as approximate/correlative. |

## §2.4 Accessibility

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Yao 2007 (`yao2007where`) | DOI 10.1016/j.compenvurbsys.2007.08.005, OpenAlex abstract unavailable; title concerns locating potential transit demand for commuting. | Partial/weak—check full text before using as a general accessibility-measure citation. |
| Karner 2018 (`karner2018assessing`) | DOI 10.1016/j.jtrangeo.2018.01.005, OpenAlex abstract unavailable; title directly concerns route-level accessibility and public data. | Partial—supports the broad framing; verify the exact “opportunities available from a location” wording. |
| Gutiérrez & García-Palomares 2008 (`gutierrez2008distance`) | OpenAlex abstract, DOI 10.1068/b33043; compares Euclidean buffers with street-network distances and reports that straight-line distance overestimates coverage, depending on barriers/network/population. | Supported. |
| Biba et al. 2010 (`biba2010new`) | OpenAlex abstract, DOI 10.1080/13658810802646679; parcel-network walking access avoids unrealistic buffer assumptions and reduces overestimation. | Supported. |
| El-Geneidy et al. 2014 (`elgeneidy2014new`) | DOI 10.1007/s11116-013-9508-z, OpenAlex abstract unavailable; title concerns variable service areas and walking-distance gaps/redundancies. | Partial—verify the specific street-network/barrier claim. |
| Yenisetty & Bahadure 2020 (`yenisetty2020measuring`) | OpenAlex abstract, DOI 10.3390/ijgi9070446; Indian-city study compares Euclidean and OSM road-network distances to amenities from transit. | Supported. |
| Walker 2008 (`walker2008purpose`) | DOI 10.1016/j.jtrangeo.2008.06.005, OpenAlex abstract unavailable; title concerns purpose-driven public-transport goals. | Partial—likely supports explicit service-goal trade-offs, but check that it supports headway-conditioned coverage. |

## §2.5 Open geographic data

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Tatem 2017 (`tatem2017worldpop`) | OpenAlex abstract, DOI 10.1038/sdata.2017.4; WorldPop provides detailed, open-access spatial-demographic datasets using transparent methods. | Supported. |
| Barrington-Leigh & Millard-Ball 2017 (`barringtonleigh2017world`) | DOI 10.1371/journal.pone.0180698, OpenAlex record; title states global user-generated road-map completeness. | Partial—supports OSM completeness/variation only if the paper is checked for feature-class/geographic caveat. |
| Williams et al. 2015 (`williams2015digital`) | OpenAlex abstract, DOI 10.1016/j.jtrangeo.2015.10.005; Digital Matatus used mobile phones to map semi-formal transit and publish modified GTFS. | Supported. |
| Klopp & Cavoli 2019 (`klopp2019mapping`) | OpenAlex abstract, DOI 10.1080/01441647.2019.1598513; compares collaborative minibus mapping in Nairobi/Maputo and argues it makes paratransit visible for more inclusive planning. | Supported. |

## §2.6 Performance and equity

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Delbosc & Currie 2011 (`delbosc2011using`) | DOI 10.1016/j.jtrangeo.2011.02.008, OpenAlex abstract unavailable; title directly identifies Lorenz curves for public-transport equity. | Supported for the Lorenz/Gini citation; verify “departure supply” specifically. |
| Ferguson et al. 2012 (`ferguson2012incorporating`) | DOI 10.1016/j.tra.2011.06.002, OpenAlex abstract unavailable; title directly concerns incorporating equity into transit frequency setting. | Supported for broad claim; verify whether it is route design or frequency-only. |
| Camporeale et al. 2017 (`camporeale2017quantifying`) | OpenAlex abstract, DOI 10.1080/03081060.2016.1238569; proposes horizontal and vertical equity goals in transit network design and quantifies cost/equity trade-offs. | Supported. |

## §2.7 India and comparable networks

| Citation | Locator and short paraphrase | Support |
|---|---|---|
| Adhvaryu et al. 2019 (`adhvaryu2019mapping`) | DOI 10.1016/j.cstp.2019.03.004, OpenAlex abstract unavailable; title identifies PT accessibility mapping in Surat, India. | Partial—supports the application category, not necessarily “observations at railway stations”; verify. |
| Shrivastav & Dhingra 2001 (`shrivastava2001development`) | OpenAlex abstract, DOI 10.1061/(ASCE)0733-947X(2001)127:4(334); heuristic develops feeder routes to suburban railway stations using station data and potential demand. | Supported. |
| Dumedah et al. 2023 (`dumedah2023inefficient`) | Local full-text verification, `04_fulltext_verification.md` §4, pp. 2–4, 7, 9–11: field GPS/OSM routes and ~100 m population; road-network service areas; illustrative reduction from 15 internal routes to 7; no frequencies/fleet. | Supported for GPS + gridded population and inefficiency/route-allocation description; “identified inefficiencies” should not imply a quantified fleet plan. |
| Sánchez-Atondo et al. 2026 (`sanchezatondo2026reorganization`) | Local full-text verification, `04_fulltext_verification.md` §1, pp. 7–10 and 15: route overlap groups, inherited/minimum frequencies, and OD survey reserved for optional evaluation; 23-route candidate plan. OpenAlex abstract also describes the four-phase restructuring workflow. | Supported, with important qualification: the study uses demand data in optional evaluation, not design. |

## Overall disposition

The strongest locally verified support is for the walking-network critique
(Gutiérrez & García-Palomares; Biba), open-data mapping (Williams; Klopp),
passenger-movement inference (Barry; Wang; Alsger; Pinelli; Chen), and the two
full-text precedents (Dumedah; Sánchez-Atondo). Before submission, obtain or
inspect full text for the rows rated Weak/Partial—especially Ibarra-Rojas,
Ergun, Yao, Walker, Barrington-Leigh, El-Geneidy and Adhvaryu—because their
abstract-only records do not prove the manuscript's more specific wording.
