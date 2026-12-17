# Planning What You Cannot Count: An Open-Data Framework for Bus Route Rationalisation and Fleet Sizing under Demand-Data Scarcity

# Abstract

The consolidation of bus permits serving common terminals may affect passengers who depend on intermediate stops. This study examines the extent to which permit records and open spatial data can inform route rationalisation and fleet sizing in the absence of a passenger origin–destination matrix. The proposed network for Kashmir Division, India, was assessed in terms of corridor retention, pedestrian accessibility and vehicle requirements. Of the 157 existing terminal pairs, 156 were retained, although the assessment of omitted intermediate stops identified 3,822–13,087 residents outside the proposed walking catchment, depending on the location and catchment assumptions. The absence of information on previous access precludes an estimate of the number of passengers who would lose service. Accounting for pedestrian connections reduced estimated population coverage from 35.5% to 24.2%. Across simulations, median agreement with the baseline route classification was 97.3%, whereas the central 90% of fleet estimates ranged from 989 to 1,058 buses under the specified operating rules and from 1,130 to 1,266 when urban and peri-urban cycle times incorporated observed operating speeds. The findings suggest that authorities can use permit records to identify corridors for review, provided they verify intermediate stops before consolidation and measure round-trip times before procurement.

**Keywords** Bus network planning, route rationalisation, pedestrian accessibility, fleet requirements, public transport policy, Kashmir

# 1. Introduction

## 1.1 Urban bus transport under stress in Indian cities

For passengers travelling to a hospital, the location of the nearest boarding point and the availability of a return service can determine whether a bus route is useful. Two services connecting the same terminals may differ on both counts. This distinction has implications for the way transport authorities identify duplication when reviewing existing bus permits.

The institutional conditions under which Indian cities provide bus services complicate this assessment. Public undertakings and private operators can serve the same market under different reporting arrangements. Previous assessments of urban transport in India have identified persistent difficulties in sustaining bus provision alongside the growth of private motorised travel [@pucher2005urban; @badami2007analysis]. Where operators report permits, timetables and vehicle deployments separately, the planning authority must first establish what service these records collectively describe.

## 1.2 Route rationalisation as a low-cost, high-leverage intervention

Revising existing services allows an authority to consider changes to stopping patterns, frequencies and vehicle allocation before investing in new infrastructure. The financial implications depend on the service promised. Coordinating departures along a common road may improve regularity with the existing fleet. Extending those departures across the operating day can require additional buses and crews. A proposal to reduce the number of authorisations consequently needs a separate estimate of the resources required to operate the resulting timetable.

## 1.3 The demand-data precondition and why it binds

Network design models commonly assign passenger trips to competing services, calculate waiting and interchange costs and revise the network in response [@guihaire2008transit; @kepaptsoglou2009transit]. These procedures require information about the distribution of journeys. An authority that knows where vehicles may operate can still lack evidence about where passengers board, where they alight and which alternatives they would use after a change.

A more limited question remains answerable. Given an inherited set of corridors, which residential areas could reach the proposed services on foot, and how many vehicles would be needed to provide specified departure intervals? The distinction matters because a route can have a substantial residential catchment even when few current journeys are made by bus.

## 1.4 Data scarcity in Tier-II, permit-based networks

Kashmir Division illustrates the problem at two geographic scales. Services converge on common approaches to Srinagar, where the river and lakes constrain pedestrian access. Elsewhere, relatively long routes connect dispersed settlements to district centres. A uniform rule for removing overlaps risks treating a shared approach to a terminal in the same way as a duplicated service along an entire route. A uniform frequency can also commit a disproportionate share of the fleet to long cycles.

## 1.5 Research gap, objectives and contributions

We examine three questions. How much of the apparent reduction in routes reflects the way services are counted? Which residents retain access when walking distance and intermediate stops are considered? How sensitive are route priorities and fleet requirements to assumptions about operating conditions?

The contribution lies in examining these decisions together while preserving their different units of measurement. We compare administrative records with terminal pairs, estimate access for residents, and reconstruct the vehicle requirement for individual services. Driver traces provide a separate check on operating time. A passenger questionnaire from Srinagar provides a basis for examining journey experience once its comparison periods have been established.

## 1.6 Organisation of the paper.

Section 2 reviews the evidence on route planning under limited data availability. Sections 3 and 4 describe the study area, data and methods. Section 5 reports the network and operating results. Section 6 examines the evidence supporting each decision. Sections 7 and 8 discuss implementation and draw conclusions.

# 2. Literature review and research gap

## 2.1 Review protocol

We searched Scopus and OpenAlex for English-language articles, reviews and conference papers published from 2000 to 2026. The searches combined terms for network design, frequency and fleet planning with terms describing passenger data, accessibility and the institutional setting. Additional queries examined studies that combined several planning decisions. Following deduplication, 5,488 records remained. A keyword screen retained 2,518 for title and abstract assessment. An initial AI-assisted screen was checked against the review criteria.

Of 873 eligible records, 57 were selected to represent the main themes. Citation tracing added three foundational studies. We coded 46 studies from full texts and 14 from abstracts. Coding covered the most demanding data input, treatment of passenger demand, equity, evaluation and the operational decisions produced. The purposive selection supports comparison of methods. It cannot establish the prevalence of a method across the full literature.

## 2.2 Transit network design and route rationalisation

Reviews of transit planning cover both the design of bus networks and the organisation of operations [@ibarrarojas2015planning; @duranmicco2022survey]. Applications include route design and the joint selection of routes and frequencies [@cipriani2012transit; @szeto2011simultaneous]. An inherited register presents a prior question. Which records represent distinct travel opportunities?

One approach to overlapping services in Bangkok used onboard counts to inform route consolidation [@hoonsiri2020energy]. Without comparable counts an authority can identify overlapping road segments but cannot calculate how many passengers would be affected by withdrawing a service.

## 2.3 Demand estimation and its data requirements

Electronic fare records can be combined with vehicle locations to infer destinations when only boarding events are recorded [@barry2009use; @wang2011bus; @alsger2015use]. Other studies use mobile phone or taxi movements to represent travel markets [@pinelli2016data; @chen2014bplanner]. The inference depends on the observed population and the relationship between that population and potential bus users. Even models that predict link flows from network characteristics require observations for estimation or evaluation [@luo2020can]. In Kashmir, extrapolating from the electronic records of the urban electric fleet would impose its travel pattern on services operating under different conditions.

## 2.4 Demand-independent and accessibility-based approaches

Accessibility measures provide an alternative starting point by asking what opportunities are available from a location [@yao2007where; @karner2018assessing]. The definition of access then becomes a substantive choice. A straight-line buffer treats a residence across a river as equivalent to one on the same bank. Comparisons with street-network distances show how barriers and indirect paths alter the population assigned to transit [@gutierrez2008distance; @biba2010new; @elgeneidy2014new]. Evidence from India also supports examining the sensitivity of catchments to the distance measure [@yenisetty2020measuring].

Frequency introduces a second distinction. A resident living near an infrequent regional service and another near a frequent urban line both count towards geographic coverage. The range of departure times available to them differs considerably. Reporting coverage at successive headways helps make the trade-off between broad reach and frequent service explicit [@walker2008purpose].

## 2.5 Open data and planning under scarcity

Gridded population estimates permit analysis at scales smaller than administrative units [@tatem2017worldpop]. OpenStreetMap supplies roads, paths and destinations, with documented geographic differences in road mapping [@barringtonleigh2017world]. Experience in Nairobi and other informally organised networks shows how field mapping can make services visible to planners [@williams2015digital; @klopp2019mapping]. A mapped alignment still leaves two operational quantities unresolved. A timetable requires a departure interval and a credible estimate of how long a vehicle takes to return.

## 2.6 Network indicators and equity assessment

Concentration measures have been used to assess the distribution of public transport supply [@delbosc2011using]. Other approaches include equity directly in route design [@ferguson2012incorporating; @camporeale2017quantifying]. In our review, 42 of 60 studies reported no equity treatment. A particular difficulty in service consolidation is that even a well-defined regional equity indicator may conceal a concentrated loss around a discontinued stop. We therefore examine the distribution of departures and separately identify places affected by the removal of intermediate routings.

## 2.7 Indian and Global South evidence

Indian applications include accessibility mapping and feeder design using observations at railway stations [@adhvaryu2019mapping; @shrivastava2001development]. In Kumasi, GPS traces and gridded population helped identify inefficiencies in paratransit provision [@dumedah2023inefficient]. The restructuring of concessions in Mexicali is particularly relevant. That study grouped routes by overlap and used existing frequencies and minimum service requirements, reserving survey evidence for evaluation [@sanchezatondo2026reorganization]. Our application extends this line of enquiry to the interpretation of permit records and the translation of service standards into fleet requirements.

## 2.8 Synthesis: the gap, quantified.

Figure 1 compares the 56 studies for which both the input requirements and the planning output could be classified. All six applications producing a complete real-world route plan with frequencies or fleet requirements were coded at data intensity level 4. Four of these entries leave the precise source of the demand input unclear. Among the 30 studies in the two intermediate data categories, eight produced partial plans. The gap in this sample concerns the connection between decisions. Authorities need to know how a change in the definition of a corridor affects coverage, service priority and ultimately the number of vehicles to be financed.

[FIGURE 1]

# 3. Study area and data

## 3.1 Study area

The planning area comprises the ten districts of Kashmir Division (Fig. 2). Its boundary follows the union of the district polygons. This choice retains regional services whose outer terminals lie beyond the built-up area of Srinagar. Throughout the analysis the population of the Division is the denominator for regional coverage. The driver observations are concentrated around Srinagar, and the passenger questionnaire concerns city buses. We distinguish the geographic reach of each source when interpreting the results.

[FIGURE 2]

## 3.2 Population and opportunities

We used the archived WorldPop surface at nominal 100 m resolution. Its release and constraint variant require confirmation from the download record. Cells within the study boundary contain an estimated 6,584,762 residents. This total falls 4.4% below the 2011 Census count for the same districts. District discrepancies reach 29%. We retained the published surface to make the spatial allocation reproducible. The estimates should therefore be interpreted as the population represented by that surface, particularly when comparing districts.

The destination inventory contains 2,431 mapped points. Srinagar district accounts for 65% of these. Concentration in the urban centre can reflect both the distribution of facilities and differences in mapping effort. We assess the implications by varying the relative weight assigned to destinations.

## 3.3 Existing supply and institutional structure

The Regional Transport Office register identifies privately authorised services. The Jammu and Kashmir Road Transport Corporation timetable describes scheduled services, while the Srinagar Smart City electric network supplies a separate set of routes with operator records. These sources differ in the meaning of an entry. A permit indicates authority to operate. A timetable describes an intended service. Neither establishes the number of departures completed on a given day.

## 3.4 Data

**Table 1. Data used to construct and assess the service plan**

| Source | Coverage | Function |
|---|---|---|
| Regional Transport Office | 445 private records | Terminals and intermediate places |
| State undertaking | 169 timetable records | Scheduled corridors |
| Electric bus operator, CHALO | 30 routes and 98 buses, May 2025 to April 2026 | Protected services, operating benchmark and calibration |
| WorldPop and OpenStreetMap | Population grid and archived map extract | Residents, destinations, paths and roads |
| Driver application | 157 accounts, 6 February to 29 June 2026 | Observed routes and travel time |
| City bus passenger questionnaire | Srinagar, field dates pending confirmation | Reported journey attributes and perceptions |

Driver locations were recorded at approximately five-second intervals. Separating operating sessions into individual runs yielded 2,526 service runs, of which 2,426 remained after matching observations to the road network. The application records vehicle movements. It does not record the number of people travelling in a vehicle.

## 3.5 Data quality

We resolved place names within the recorded district using Nominatim and supplemented the results with a local gazetteer. For some villages the available information located the settlement only to its district. Using a district centre in such cases can shorten a route artificially or make separate termini appear identical. These endpoints require local verification before a permit decision. We also distinguish the length used for scheduling from the mapped line because a desk correction to road distance need not change the geometry used to calculate access.

## 3.6 Ethics, reproducibility and data availability

The analysis uses public geographic layers alongside restricted administrative and operator records. The accompanying repository documents the calculation procedures, aggregate checks and parameter settings. Access to the underlying driver positions and passenger forms remains restricted. The analysis does not require publication of individual journeys.

[Author confirmation required before submission. Record the authority for secondary use of driver data, the passenger study review or exemption, recruitment sites and dates, eligibility and consent procedures, and permitted uses of aggregate findings. Identify the services and implementation dates to which the questionnaire refers.]

# 4. Methodology

## 4.1 Framework overview

We distinguish the service proposal from the analysis used to assess it. The proposal was developed from the licensed and scheduled network, initially using straight-line catchments. We reconstructed the operating calculations, replaced straight-line access with pedestrian-network access and examined the sensitivity of the decisions. This separation permits a direct comparison between the priorities assigned in the proposal and those obtained when the retained routes are classified again.

The unit of analysis changes at each stage. Records describe operating rights or timetable entries. Terminal pairs identify corridors for the duplication analysis. Mapped routes determine walking access and cycle time. Residents enter regional coverage once, irrespective of the number of routes available to them.

## 4.2 Data conditioning and network construction

We treated two records as serving the same corridor when their corresponding endpoints coincided within approximately 11 m under the coordinate-matching rule. We allowed the direction of travel to reverse because the fleet calculation already provides for a return journey. We preserved intermediate place names separately to identify services that would disappear under endpoint matching. Unresolved villages share a small number of district coordinates. Consequently, the observed number of distinct terminal pairs may understate the number of corridors that a fully geocoded register would reveal.

We used the Open Source Routing Machine to obtain road paths and free-flow travel times. A subsequent desk review compared route distances with published road distances. Where the place names could be reconciled and the discrepancy exceeded 15%, the review used the midpoint of the available distance range. These replacements remain desk estimates. Five services with repeated GPS observations were also retimed using measured moving speeds. Where observations contributed to a correction, a comparison with the earlier estimate is diagnostic and cannot serve as an independent test of the correction.

## 4.3 Route catchment delineation

In the absence of a complete stop inventory, we placed potential boarding points at 250 m intervals along the mapped lines. We attached each point to the nearest pedestrian-network node. The median displacement was 11 m. A multi-source shortest-path search gave the minimum distance from a boarding point on route r to each node v. We allowed a final connection from the node to a population cell, subject to both the remaining walk budget and a maximum off-network distance.

$$A_r=\bigcup_{v:d_r(v)\leq W} B\left(x_v,\min\{W-d_r(v),\tau\}\right) \tag{1}$$

Here B denotes a disc around node location x, W is the walking budget of 400 m and the final connection is limited to 100 m. A resident approaching the limit of the walking budget therefore has little distance left for the final connection. The procedure accommodates the resolution of the population grid, although an unmapped barrier can still interrupt this last segment.

For a maximum acceptable headway h, we formed the union of catchments belonging to services that meet the threshold. Coverage is the share of the study population whose cell centres fall within this union.

$$C(h)=\frac{\sum_c P_c\,\mathbf{1}\{x_c\in\bigcup_{r:h_r\leq h} A_r\}}{\sum_c P_c} \tag{2}$$

The population of cell c is denoted by P and its centre by x. Removing the headway restriction gives coverage by any service. This calculation does not assume that departures on overlapping lines are coordinated. For the distributional analysis we instead summed the scheduled departures per hour available at each cell and calculated a population-weighted Gini coefficient [@delbosc2011using].

## 4.4 Weighted opportunity accessibility

We counted destinations within 250 m of a boarding point and assigned each a weight according to its function. Major destinations received a weight of 1.0, seasonal destinations 0.6 and other destinations 0.4. We used walking distance in the reassessment, retaining the original straight-line calculation as a comparison. This cumulative measure [@geurs2004accessibility] describes the concentration of mapped opportunities along a route. It does not establish which destinations are visited by residents of its catchment.

## 4.5 The composite demand index

The proposal uses the term composite demand index for its route priority score. We retain the terminology to facilitate comparison with the planning records. The two components are catchment population and weighted destinations per kilometre of route. We cap the population density at its 95th percentile before scaling. Each component is then rescaled to the unit interval using its minimum and maximum across the comparison set.

$$I_r=\beta\,z(\min\{P_r^*/L_r,q_{95}\})+(1-\beta)\,z(O_r/L_r) \tag{3}$$

Here q denotes the population-density cap, L denotes route length, O the weighted opportunity count and z the rescaling function. The baseline assigns equal weight to the two components. The proposal applies a factor of 1.30 to population on eight tourist routes. We keep this adjustment separate from the count of residents. Its effect on the score represents an assumption about seasonal activity.

A different calculation estimates whether the initial service standard should be relaxed on regional routes. Its use of CHALO boardings for calibration makes a subsequent comparison with CHALO circular. We specify that dependence here because the service hierarchy and the regional operating rule use different information.

$$\widetilde D_r=\kappa\,g\,m_r\,P_r\,\min\left(1,\frac{f_r}{c_r}\right) \tag{4}$$

The assumed trip rate g is 1.6 per person per day. The urban bus share is 0.09, with peri-urban and regional shares set to 0.8 and 0.6 of the urban value, respectively. Relative frequency f is measured against the candidate-route mean and c is the product of the competitor count and the overlap measure, with a minimum of one. A capture factor of 0.33 scales the calculation to operator totals. Aggregate boardings cannot separately identify each multiplier. Moreover, the allocation increases with the frequency being assessed. We therefore use the calculation to reproduce the regional rule and avoid interpreting it as independent evidence of patronage.

## 4.6 Permit consolidation

For each route we constructed an 80 m buffer around the road alignment. Overlap was measured relative to the smaller buffered area, allowing a short service contained within a longer alignment to be recognised even if it represents only a small part of the longer route.

$$\phi_{ij}=\frac{|S_i\cap S_j|}{\min(|S_i|,|S_j|)} \tag{5}$$

Within each overlap group the highest scoring route could serve as the trunk if it was at least 5 km long and its score exceeded the 30th percentile. The proposal absorbed a member only when its overlap with the trunk reached 0.65 and the starting points were within 2.5 km. Each comparison was made directly against the trunk to prevent a chain of partial overlaps from joining unrelated services. The electric routes were protected. A final pass consolidated duplicate corridors in either direction.

For 31 of the 32 omitted alternatives we could geocode an intermediate place. We compared a 400 m straight-line disc around each selected point with the union of proposed walking catchments. We counted residents in the combined discs only once. Alternative point screens and walking geometries test sensitivity. This procedure identifies potential gaps near omitted places. Without earlier paths or operating records it cannot measure a change in individual access.

## 4.7 Hierarchy and service standards

We applied natural breaks classification to the priority scores, minimising variation within classes [@fisher1958grouping; @jenks1967data]. We compared solutions with two to seven classes and assessed the share of total variation explained. We then compared the resulting groups with the service designations in the proposal. The latter incorporate the protected electric network, proximity to selected hospitals and migrant townships, and adjustments for road function near class boundaries.

**Table 2. Service intervals used for fleet estimation**

| Service | Scheduled interval | Basis |
|---|---|---|
| Electric backbone | 15 min | Fixed service commitment |
| Other high-priority urban and peri-urban services | 20 min | Priority classification |
| Remaining urban and peri-urban services | 35 min | Common minimum frequency |
| Regional services outside the backbone | 35, 40, 45 or 50 min | Initial 35 min interval adjusted for estimated load |

For the regional group, the interval increases in proportion to the shortfall when the initial load falls below the 55% target, subject to the discrete intervals in Table 2. The longest scheduled interval is 50 minutes. A passenger can wait longer following a missed departure or irregular operation. Throughout the analysis we use headway to denote the scheduled separation between buses.

## 4.8 Cycle time and fleet sizing

Vehicle requirements depend on the time between a bus leaving a terminal and becoming available there for its next departure [@vuchic2005urban; @ceder2016public]. The scheduled one-way time combines a congestion adjustment to road travel with an allowance for stopping.

$$t_r=\chi_r t_r^0+\delta\max\{1,\lfloor L_r/\Delta\rfloor\}+J_r \tag{6}$$

The multiplier is 2.2 in the designated city core and 1.4 elsewhere. The stored routing duration already includes an eight-minute allowance where an endpoint-longitude rule indicates a possible Jhelum crossing. The model allows half a minute per completed 500 m of route, with at least one stop, and adds the junction penalty J after applying congestion. The 250 m boarding-point spacing used to estimate access serves a separate purpose.

$$T_r=\min\{2\lambda t_r,\;2L_r\omega_r\} \tag{7}$$

The round trip includes a layover factor of 1.10. The five directly retimed routes bypass this cap. For other services the second term limits the one-way equivalent to 4.0, 2.5 or 1.5 minutes per kilometre for urban, peri-urban and regional routes. Whenever the second term is smaller, extra congestion in Eq. (6) no longer increases the cycle. We record how often this occurs.

$$n_r=\lceil T_r/h_r\rceil,\qquad N_r=\max\{\lceil1.15n_r\rceil,N_r^{min},N_r^{emp}\} \tag{8}$$

The first rounding gives buses in simultaneous operation. The second allows for spares. The minimum is two buses on urban and peri-urban services and one on regional services. Observed deployment supplies an additional lower bound on electric services only. The reconstruction infers the binding electric fleet floors from published allocations. Reproduction on those routes is partly mechanical. We sum the resulting integer allocations and compare them with an illustrative pooled reserve.

## 4.9 Quality assurance gates

We reconciled every candidate with a retained or absorbed record and independently reconstructed the cycle and fleet calculations. We distinguished roads used by any observed bus from recurring runs consistent with a particular planned service. We also compared the population surface with building footprints and examined the operator benchmark after scaling for departure frequency.

The Srinagar questionnaire separates walking to the stop, waiting there, transfers, total journey time, fare and weekly use. It also records perceived service attributes. We reviewed the scanned forms by file and page, leaving unmatched sides unlinked across files. Two AI-assisted readings of the waiting-time entries were reconciled against enlarged images. We recorded an exact spreadsheet match only where both entries agreed. The form permits a baseline response before service changes begin. Paired fields alone cannot establish exposure to a new service. No responses entered route selection or fleet sizing.

## 4.10 Sensitivity and uncertainty design.

We varied the walking budget from 300 to 800 m and nominal boarding-point spacing from 150 to 400 m. We also varied the population weight from 0.2 to 0.8 and examined alternative classifications. For operating decisions we compared two regimes. Regime A retains the specified cycle limits. Regime B uses evidence from 16 observed corridors to estimate pace on non-electric urban and peri-urban services. Five routes retain their measured corrections. The remaining 84 receive class-specific pace assumptions. The effective-pace case includes observed stationary time and also allows terminal recovery. A second case uses moving speed with modelled stops and junctions to examine possible overlap in these allowances. Regional and electric services retain their modelled cycles. Consequently, the second regime still contains substantial unmeasured operating time.

We evaluated joint uncertainty using 5,000 simulations and estimated total-order sensitivity indices using a separate Saltelli design [@sobol2001global; @saltelli2010variance]. We report the median and the 5th and 95th percentiles. These ranges describe the consequences of the specified input distributions conditional on the retained route set. They do not quantify the probability that a particular procurement decision will succeed.

# 5. Results and analysis

## 5.1 Existing network characteristics

The Hazratbal–Lal Ded corridor alone accounts for 42 entries. Across the Division the 614 private and scheduled records resolve to 157 terminal pairs. Counting records as routes would give corridors with many authorisations much more weight in the description of the network.

## 5.2 Route overlap and redundancy

The proposed services cover 5,567.7 route-km on 1,524.5 km of distinct road. Each kilometre of road therefore carries an average of 3.65 km of route alignment under exact link matching. Allowing coordinate snapping at up to 10 m raises the ratio to as much as 4.02. This average conceals a substantial spatial difference. A single route serves 46.6% of the road network, whereas 53 routes share a short link at Lal Chowk. Removing a route on the basis of its contribution to central overlap could consequently affect a road on which it is the only service.

## 5.3 Baseline coverage and accessibility

In the absence of complete alignments for the earlier services, the proposed network provides the reference case for the coverage analysis. Figure 3 compares the population estimates obtained using the same route alignments under two definitions of access. Replacing straight-line buffers with walking catchments reduced the median route estimate by 37.4%. The interquartile range was 30.5–41.7%. A reduction exceeding 25% occurred on 184 of 186 routes. The discrepancy therefore extends beyond a small number of routes near conspicuous physical barriers.

[FIGURE 3]

The union of straight-line buffers contains 2,339,394 residents. The pedestrian-network calculation places 1,592,847 residents within reach. Relative to the straight-line estimate, the reduction is 31.9%. The regional figure differs from the median route result because a resident excluded from one catchment may still reach another line. Both estimates describe the same proposed network. The difference arises from the method of measuring access and does not represent a withdrawal of service.

## 5.4 Demand-proxy estimation and index behaviour

The population and opportunity measures were closely associated across routes. For the pedestrian network, the Spearman rank correlation was 0.891. Routes serving more residents therefore tended to serve more destinations as well. The agreement between the two measures limits the additional information obtained by combining them. Whether the resulting priority score reflects passenger volumes remains an empirical question.

## 5.5 The rationalised network

Combining the 614 records with 30 electric services gives 644 candidate entries. The procedure retains 186 and absorbs 458.

The proposal contains 32 trunks and 154 feeders. By operating environment, 68 services are urban, 47 peri-urban and 71 regional. The regional headway adjustment applies to the 67 regional services outside the protected network. Of these, 62 reach the 50-minute ceiling and five retain the 35-minute interval. The concentration at the ceiling indicates that the choice of a minimum frequency bears directly on the rural allocation.

## 5.6 Service hierarchy and headway standards

Three classes account for 90.2% of the variation in the recalculated score and contain 37, 41 and 108 routes. One-dimensional k-means reproduces this partition. Agreement with equal-interval classification is higher than with equal-count classification, with respective kappa values of 0.748 and 0.427. Figure 4 shows the separation between classes.

[FIGURE 4]

The proposal agrees with the recalculated classification on 68.3% of routes. Of the 55 services designated high priority, 20 fall into the lowest recalculated class. All 20 belong to the protected electric backbone. Outside that network agreement reaches 79.5%. Two changes contribute to the overall discrepancy. The original thresholds were estimated on the candidate records using straight-line catchments. The final designations also reflect explicit service commitments. A low score on the retained network may therefore coexist with a deliberate obligation to provide frequent service. The distinction becomes important when the authority reviews individual exceptions.

**Table 3. Cumulative coverage of Kashmir Division by scheduled service interval**

| Longest qualifying headway | Population within a 400 m walk |
|---|---|
| 15 minutes | 10.4% |
| 20 minutes | 12.2% |
| 35 minutes | 19.2% |
| Any scheduled service | 24.2% |

The 15-minute service is confined to the electric backbone. Extending the criterion to 20 minutes includes the other high-priority services but increases the population share only modestly. The largest change between the specified frequency thresholds occurs when services at 35 minutes are included. Thus, the frequency available to a substantial share of residents depends on the standard adopted for the middle and lower tiers.

## 5.7 Fleet requirement and vehicle allocation

The reconstructed requirement of 1,011 buses comprises 187 high-capacity, 754 medium-capacity and 70 low-capacity vehicles. Of the total, 283 are allocated to the electric backbone. Vehicle class is a planning allocation. Road width, bridge restrictions and turning space require verification before a particular vehicle can be assigned to a rural alignment.

The proposal requires 794 vehicles in simultaneous service. Applying minimum allocations and rounding the reserve separately on each route raises the total to 1,011. A single reserve calculated at 15% of the operating requirement would yield 914 vehicles before any separate deployment constraints. This arithmetic comparison assumes that vehicles can substitute across routes. The difference cannot be counted as a saving without information on depot locations, maintenance arrangements and compatibility between vehicles and routes.

The comparison with 36 Indian city fleets [@asrtu2024fleet] is sensitive to the population denominator. The proposal provides 0.154 buses per 1,000 residents of the Division, placing it at the 61st percentile. Restricting the denominator to people within walking reach gives 0.635 buses per 1,000 and the 97th percentile. Both estimates fall within the prediction interval of the log specification using population and density. The second exceeds the interval from a model in levels. Furthermore, the comparator data describe public fleets while the Kashmir plan includes multiple operator types. We use the comparison to illustrate the sensitivity of relative fleet size to the service boundary.

## 5.8 Network structure before and after

Of the 157 conventional terminal pairs, 156 remain, with Parimpora–Pantha Chowk accounting for the difference. The intermediate routing comparison identifies 32 alternatives removed across 20 corridors. The distinct length of the proposed network can be measured from its mapped alignments. The earlier register lacks complete independent geometries for the absorbed records. An estimate of the change in distinct road length would therefore require assumptions about the very deviations under review. We report the proposed extent and the identified changes in intermediate places separately.

## 5.9 Accessibility change

In the straight-line disc comparison, 114,879 residents live near the geocoded intermediate places and 13,087 lie outside all proposed walking catchments. Across eight combinations of point screening and geometry, the latter count ranges from 3,822 to 13,087. This sensitivity range is descriptive. It identifies areas for field inspection without establishing how many people lost a previously available bus.

## 5.10 Spatial equity

We aggregated the number of residents outside all walking catchments to a regular grid and tested spatial autocorrelation using Moran’s I [@moran1950notes]. At a cell width of 2 km, the statistic was 0.664. At 5 km it was 0.729, with p = 0.001 in each case. Neighbouring cells tend to contain similar concentrations of uncovered residents. A review of feeder opportunities should therefore examine contiguous settlements as well as individual gaps along existing routes. High values can also arise where the population itself is concentrated, so these statistics alone do not establish the commercial viability of a feeder.

The Gini coefficient for reachable departures is 0.903 across the Division and 0.599 among residents who can reach a service. The regional measure includes the 75.8% with no service inside the specified walk. Figure 5 locates the accessible network relative to the distribution of population.

[FIGURE 5]

## 5.11 Travel time, directness and transfers

On the proposed network, 12.5% of stop pairs have a direct connection, 72.3% require one interchange and 13.8% require at least two. The remaining 1.4% are disconnected on the mapped network. Each pair has equal weight. An estimate of the proportion of passengers transferring would require information about trip volumes between stops.

Of 68 consolidated terminal pairs, 66 retain a direct service and two require an interchange. Modelled waiting depends on the duty factor and the arrival process [@welding1957instability; @osuna1972control]. Across 16 combinations, the median difference ranges from 199.2 minutes shorter to 16.4 minutes longer. The observed duty proxy comes from app drivers on electric buses. It cannot establish how often private permit holders operated. The illustrative transfer penalties at break-even are 71.31 and −8.54 minutes for the two affected pairs. The latter pair fares worse even with no interchange penalty.

## 5.12 Operational efficiency, cost and emissions

Electric bus boardings in April 2026 peaked at 09:00, with a peak-to-base ratio of 1.37. Treating the proposed intervals as peak standards and reducing off-peak departures lowers calculated bus-hours by 9.4% without changing the peak fleet. If the intervals represent daily averages instead, provision for the peak requires an additional 215–496 buses under the alternative scaling assumptions. The wording of a service contract therefore affects the resources required even when the same headway appears in the plan.

Holding recorded ridership constant while increasing departures to the proposed frequency gives 8.3 boardings per electric bus trip. The comparable current estimate ranges from 18.6 to 37.3 because the operator’s trip unit may refer to a single direction or a return movement. These are boardings accumulated over a trip. They cannot describe the maximum number of passengers onboard at any particular point.

The proposed duty implies 320 service-km per bus per day compared with 99 under the observed duty assumption. In the absence of a depot inventory we considered parking at terminals and return to a district stand. The latter adds an estimated 1.7% to vehicle-kilometres under the longer duty and 5.5% under the shorter duty.

Using separate vehicle-class assumptions, annual gross operating expenditure is provisionally estimated at INR 513–859 crore for the planned duty and INR 165–276 crore under the shorter duty assumption. Corresponding emissions are 55–82 and 17–26 thousand tonnes of carbon dioxide. Diesel fuel economy and cost per kilometre still require local verification. These scenarios omit separate crew costs, capital expenditure, depots and charging infrastructure. They supply different amounts of service and cannot establish savings for an equivalent timetable.

## 5.13 Scenario analysis.

**Table 4. Changes to the proposed plan under alternative operating assumptions**

| Scenario | Buses | Interpretation |
|---|---:|---|
| Specified plan | 1,011 | Reference schedule |
| Observed urban and peri-urban pace | 1,169 | Headways retained at representative pace |
| Additional rural pace adjustment | 1,271 | Exploratory bound based on two long corridors |
| Regional interval of 35 minutes | 1,106 | More frequent rural service |
| More extensive merging | 533 | 84 routes and 20.3% regional coverage |
| Urban interval of 15 minutes | 1,172 | 14.5% of residents reach frequent service |

Two alternatives in Table 4 require almost the same fleet for materially different reasons. In one, additional buses compensate for slower running so that the planned intervals remain feasible. In the other, additional buses purchase more frequent urban departures at the original modelled speed. The authority cannot assume the second benefit will follow from funding the first requirement. The extensive-merging exercise sums the existing allocations of surviving services without resizing them for displaced demand. It also allows indirect consolidation through connected groups. Its fleet is an illustrative accounting result.

## 5.14 Srinagar passenger questionnaire

The four files contain 286 pages. We identified 142 forms with both sides present in the same file and two loose sides. One file ends with a front page and the next begins with a reverse. We retained them separately pending confirmation. All 143 fronts contained readable entries in both waiting-time columns. Only 20 matched the spreadsheet in both columns. The original extraction also labelled walking time as waiting time and gave a different age threshold from the printed form.

A participation mark was visible beside Yes on 126 fronts. The remaining 17 had no clear selection. Among the paired forms, 125 showed both an affirmative participation mark and a mark beside the statement that the respondent was at least 18. These are counts of forms. The number of distinct eligible respondents and the basis of the comparison remain unconfirmed.

[Author completion required. Establish whether the columns represent recall, repeated interviews or a baseline exercise. Reconcile the batches and report the eligible denominator and missing responses for each outcome. For confirmed paired journeys, summarise within-person changes separately from the marginal distributions. If the survey records baseline journeys only, report the baseline distribution.]

# 6. Validation

## 6.1 A validation architecture for the no-demand case

The comparison with CHALO is circular because operator information contributed to calibration, service frequency and minimum deployment. It can reveal an inconsistency between the proposed service and the operator’s records, but agreement would supply little independent evidence of demand. We therefore consider the operator comparison alongside separate checks of residential location, operating time and decision stability. Each addresses a different source of error. We considered six sources of evidence in the assessment. Their availability and independence varied, particularly for passenger demand.

## 6.2 The six channels

**Spatial comparison.** The first comparison used OpenStreetMap buildings. Rank correlations of 0.657 at route level and 0.312 across populated grid cells failed the requirement to reach 0.6 at both scales. The Microsoft layer was introduced after that test. Its footprint area correlated with population at 0.975 across catchments and 0.950 across populated 1 km cells. This exploratory comparison may share settlement inputs with WorldPop. It cannot establish residential occupancy or independently validate the population totals.

**Operator and peer benchmarks.** CHALO deployed 98 buses on the 30 electric services. If each reported trip represents a round trip, scaling the observed operation to the proposed 15-minute interval gives 179–220 buses as the assumed service day varies from 13 to 16 hours. The proposed allocation of 283 is 1.29–1.58 times this benchmark. Counting each direction separately instead yields a ratio of 0.64–0.79. Both interpretations fail the 15% tolerance, but the direction of the discrepancy reverses. The operator must confirm the reporting unit. Agreement in the ordering of route allocations is weak (Spearman’s rho = 0.22, p = 0.24). This failed check warrants a review of actual cycle times and how the operator counts trips before any expansion of the backbone. The peer-city comparison in Section 5.7 provides context for the scale of the fleet.

**Expert assessment.** Independent elicitation of the weights and a blind ranking of routes by practitioners remain outstanding.

**Field Validation of Route Rationalisation**

The available field evidence comprises observations from driver traces. Observed buses used roads along 183 of the 186 alignments. The median proportion of route length covered was 94%. Of these services, 171 have at least half their alignment observed and 137 have at least four-fifths. Requiring repeated observations consistent with a particular service reduced the count to 66 routes. A vehicle sharing the central part of a corridor provides evidence that a bus can use that road. It does not establish that the vehicle completed the proposed route. Partial adoption of the application also prevents an inference that unobserved services were inactive.

Across the five matched corridors in the register audit the mean absolute percentage error of free-flow time relative to observed moving time was 65.1%. In the five matches available for comparison with the earlier one-way plan, the corresponding error was 47.6% and the median planned-to-observed ratio was 0.51. These small matched samples should be distinguished from the full archive of driver runs. After retiming these same five corridors, the median ratio is 0.71 and mean absolute percentage error is 25.6%. On eight separate partial matches the pace error is 31.1% with rank correlation 0.12.

Across 14 corridor matches, the mean signed moving-speed bias of +1.4% masks a mean absolute percentage error of 28.4% and rank correlation of −0.07. Observed stationary time was 1.76 minutes per kilometre compared with the assumed 1.0. Distance explained little of its variation (R² = 0.03). In addition, the cycle limit in Eq. (7) applied to 169 of the 186 services. The median observed pace of 4.62 minutes per kilometre exceeded even the urban limit of 4.0. The small signed bias provides little assurance about individual routes.

**Parametric sensitivity.** Median agreement with the recalculated baseline tiers was 97.3%, with a central range of 94.6–100%. Of 186 routes, 178 retained their analytical tier in more than 80% of simulations. This is a different comparison from the 68.3% agreement with the original administrative designations. The first holds the classification procedure fixed and varies its inputs. The second changes the catchments, comparison set and treatment of service obligations.

**Structural uncertainty.** The simulation results in Fig. 6 show why the operating specification matters. Under regime A the median requirement is 1,013 buses, with a central 90% range of 989–1,058. Under regime B the median rises to 1,182 and the range to 1,130–1,266. The result of 1,169 in Table 4 fixes the pace at a representative value. The simulation instead varies pace and other inputs jointly before rounding vehicle requirements on each route.

[FIGURE 6]

The total-order sensitivity index for the spare allowance falls from 0.95 under regime A to 0.58 under regime B. Under the latter regime the indices for peri-urban and urban pace are 0.30 and 0.15. The original cycle limit suppresses the influence of parameters used to estimate travel time. Its narrow fleet interval therefore gives a misleading impression of certainty. Using moving pace and modelled stops instead gives a wider central range of approximately 1,093–1,342 buses.

## 6.3 Convergent validity: what can and cannot be claimed.

The spatial and operational comparisons help distinguish two decisions. The classification results support the use of the index to shortlist routes for further assessment. The differences in journey times, however, affect the number of vehicles required to maintain a given headway. Establishing whether the shortlisted routes serve the greatest passenger demand requires independent boarding counts. The Srinagar questionnaire records individual journeys and cannot supply these counts.

# 7. Discussion and policy implications

## 7.1 What the results mean for planning under data scarcity

The results suggest that the usefulness of administrative data depends on the decision being made. The register is informative about the concentration of authorisations. In combination with a road network it also identifies services that approach the same terminal along a common alignment. Its value diminishes when the question concerns the journey of a passenger boarding between those terminals. This explains how the plan can retain 99.4% of conventional terminal pairs while leaving identifiable communities outside the remaining catchments.

The finding extends earlier work on overlap in concession networks [@sanchezatondo2026reorganization]. In a permit system, the analyst must resolve duplication in the records before interpreting overlap on the road. The two operations have different consequences. Combining records changes the representation of supply. Withdrawing an intermediate alignment changes where a passenger can board. A single percentage reduction in route count conflates the two.

## 7.2 Instruments for the State Transport Authority

For each proposed consolidation, the transport authority could maintain a comparison of the existing and proposed stopping patterns. The record would identify the intermediate places served by each operator, the nearest alternative boarding point and the times at which a direct connection remains available. Zoonimar and Rainawari are candidates for a field inspection under the initial point-based screen. An inspection should establish whether a pedestrian connection exists and whether a short deviation would restore access without disrupting the rest of the timetable.

The authority also needs a reason for each high-priority designation that departs from the recalculated score. A hospital route may merit a frequent service even where few residents live immediately alongside it. Recording this justification would allow subsequent reviews to distinguish an intentional social commitment from an error in the underlying geography.

## 7.3 Urban local bodies, land use and metropolitan governance

Studies comparing street distance with circular catchments have shown that the definition of proximity affects estimates of transit availability [@gutierrez2008distance; @yenisetty2020measuring]. The Kashmir results indicate an additional consequence for fleet assessment. The same number of buses appears close to ordinary provision when related to the Division’s population and unusually high when related to residents who can reach a service. The denominator is therefore part of the policy question.

A local authority assessing an uncovered settlement should first determine where the walking path fails. A missing mapped crossing, a physical barrier and the absence of a nearby route require different responses. In the first case, correcting the map improves the estimate without changing the journey. In the second, a crossing or a relocated stop may improve actual access. In the third, the settlement may require an extension or feeder. Field verification can prevent expenditure on a new line where the problem lies in the approach to an existing stop.

## 7.4 Smart City and electric-bus integration

The electric network provides the most complete operating evidence in the study and also imposes the strongest constraints on the plan. Its routes are protected and its frequency is specified in advance. The failure of the deployment comparison is therefore especially informative. Allocating vehicles on the basis of the proposed schedule produces a materially different requirement from scaling the observed departures. Before expanding the fleet, the operator and planning authority should reconcile terminal departure records, running time, layover and the number of vehicles actually available during the peak.

The increase in departures also changes the interpretation of passenger loads. Even if total boardings remain unchanged, boardings per departure will fall when more buses run. Evaluating a frequency improvement solely by passengers per bus would penalise the intervention for delivering additional service. The operator could instead report passenger waiting time, missed departures and total boardings alongside the cost per vehicle-hour.

## 7.5 A low-data planning framework and the data-maturity ladder

An authority with a permit register alone can begin by identifying common terminals. A verified stop inventory then permits a comparison of intermediate access. With vehicle traces, the authority can assess timetable feasibility, while boarding counts allow it to examine how closely the proposed service corresponds to observed use. The sensitivity results help identify the next measurement worth making. For fleet planning the first administrative decision concerns the level at which spare vehicles can be shared. Once the reserve policy is specified, repeated observations of peri-urban round trips would address the largest remaining pace-related source of variation. Recording terminal arrival and departure separately would also allow recovery time to be estimated without forcing it to increase with route length.

For distributional assessment, a stop inventory and verified pedestrian approaches have greater immediate value. For an assessment of passenger demand, the field team would need boarding and alighting counts by trip and time of day, including services in the lower tiers. Sampling only the most frequent routes would make it difficult to distinguish low underlying demand from suppressed use of infrequent buses.

The passenger questionnaire addresses a further question. A shorter walk may be offset by a longer wait or a new transfer. Recording the components separately allows an investigation of where the inconvenience arises. The team should establish whether the batches represent comparable places and survey rounds before combining them. Even a verified improvement among interviewed passengers would leave open the experience of people who stopped travelling by bus.

## 7.6 Transferability: which cities, under what conditions

The method is most useful where records identify endpoints, intermediate places can be recovered and the authority can specify a minimum standard of service. Informal networks with flexible stopping or frequent deviations may first require field mapping of the kind documented for African public transport systems [@williams2015digital; @klopp2019mapping]. Where a reliable passenger matrix exists, planners can compare the proposed service floor with alternatives generated by passenger assignment. In that setting the supply assessment provides a baseline against which the distributional consequences of optimisation can be examined.

## 7.7 Implementation sequencing under budget constraint

An illustrative sequence that selects services by the number of additional residents reached per bus allocates 299 of the 303 budgeted vehicles to 63 routes. It reaches 22.4% of the Division’s population, equivalent to approximately 92% of the coverage of the complete proposal. Each step credits only residents outside the catchments already included. The result shows the declining contribution of successive services to geographic reach.

That sequence would be a poor stand-alone procurement rule. A second route sharing the first route’s catchment may provide a direct connection to a different hospital or reduce waiting at a busy interchange. Neither benefit adds a newly covered resident. A staged allocation should reserve resources for essential connections, then compare additions on their contribution to frequency and journey continuity as well as coverage.

**Table 5. Evidence required before implementing the proposed changes**

| Decision | Responsible body | Evidence for review |
|---|---|---|
| Combine operating rights | Transport authority and operators | Verified intermediate stops and remaining direct connections |
| Alter a stop or pedestrian approach | Local authority | Walked route, crossing availability and accessible boarding point |
| Set contractual frequencies | Contracting authority | Peak and off-peak intervals, actual departures and cancellations |
| Procure vehicles | Operators and funding authority | Repeated round trips, terminal recovery and feasible reserve sharing |
| Extend or retain a low-volume service | District transport team | Boarding counts, essential destinations and available alternatives |

## 7.8 Limitations.

The retained network reflects the geography of existing permissions. It can omit settlements that never obtained a service. Approximate endpoints can also collapse separate villages into one corridor. In the absence of a complete historical network, the local loss calculation cannot recover all changes in accessibility or provide a regional before-and-after Gini coefficient.

The population surface and destination inventory introduce different spatial errors. A coarse population allocation affects who appears near a route, while incomplete mapping affects its priority. The procedure also treats nominal boarding points as available and does not measure pavement condition, gradients or passengers’ ability to cross a road. Variation in the walking budget addresses only part of this uncertainty.

The observed operating sample is geographically concentrated. Applying class medians outside the measured corridors assumes comparable conditions within each class. Seasonal closures, tourist peaks, road width and vehicle restrictions could invalidate that assumption on particular routes. The simulations also condition on a fixed set of services and cannot capture changes in passenger behaviour following implementation. These limitations are most consequential for the long regional services for which direct observations are scarce.

# 8. Conclusions

This study examined how a transport authority could review bus services in the absence of a passenger origin–destination matrix. The application to Kashmir Division combined permit and timetable records with information on pedestrian access and observed bus operations.

The proposed network retained 156 of 157 terminal pairs. The review identified 32 omitted intermediate routings. Estimated coverage fell from 35.5% to 24.2% when pedestrian connections were taken into account. Median agreement with the baseline route classification was 97.3%. Incorporating observed urban and peri-urban operating speeds increased the median fleet estimate from 1,013 to 1,182 buses.

A comparison of terminal pairs establishes the extent of continuity between the registered and proposed services. Examining intermediate stops identifies settlements for which that comparison may conceal a change in access. Estimating cycle times separately allows the authority to assess the vehicles required to maintain the proposed service intervals.

For the State Transport Authority, the immediate priority is to verify the intermediate stops on corridors proposed for consolidation. Procurement decisions would benefit from measurements of complete operating cycles and reconciliation of electric bus deployments with recorded departures.

Further research should document former route alignments, measure rural cycle times, collect boarding counts by service and examine passenger experience through a survey with confirmed timing and eligibility.

The approach is applicable to permit-based systems where intermediate routes can be reconstructed. Its usefulness for fleet planning depends on how closely the available operating observations represent local conditions.
