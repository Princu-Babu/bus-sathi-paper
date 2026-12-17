"""One-time text repairs against 721fb07. Refuse to overwrite newer work."""
from pathlib import Path
import subprocess
p=Path('paper/reference_draft/manuscript.md')
s=p.read_text(encoding='utf8')
s=subprocess.check_output(['git','show','721fb07:'+p.as_posix()]).decode().replace('\r\n','\n')
a=['']+s.splitlines()
def fix(i,x,y):
    assert x in a[i],(i,x)
    a[i]=a[i].replace(x,y)
for i in (3,359):fix(i,'97.8%','97.3%')
fix(359,'179 retained','178 retained')
fix(3,'Nevertheless, an estimated 13,087 residents near omitted intermediate points fall outside the walking catchment of the retained services.', 'Depending on how omitted intermediate stops are located and modelled, 3,822–13,087 nearby residents lie outside the proposed walking catchment. Previous access is unknown.')
fix(91,'the constrained WorldPop R2025A population surface at 100 m resolution','the archived WorldPop surface at nominal 100 m resolution. Its release and constraint variant require confirmation from the download record')
fix(108,'6 January 2026 map extract','archived map extract')
fix(116,'For 37 villages','For some villages')
fix(158,'Each is rescaled','We cap the population density at its 95th percentile before scaling. Each component is then rescaled')
fix(160,'z(P_r^*/L_r)',r'z(\min\{P_r^*/L_r,q_{95}\})')
fix(162,'Here L','Here q denotes the population-density cap, L')
fix(168,'c represents overlap-weighted competition','c is the product of the competitor count and the overlap measure, with a minimum of one')
a[178]='For 31 of the 32 omitted alternatives we could geocode an intermediate place. We compared a 400 m straight-line disc around each selected point with the union of proposed walking catchments. We counted residents in the combined discs only once. Alternative point screens and walking geometries test sensitivity. This procedure identifies potential gaps near omitted places. Without earlier paths or operating records it cannot measure a change in individual access.'
fix(189,'urban services','urban and peri-urban services')
a[199]=r'$$t_r=\chi_r t_r^0+\delta\max\{1,\lfloor L_r/\Delta\rfloor\}+J_r \tag{6}$$'
a[201]='The multiplier is 2.2 in the designated city core and 1.4 elsewhere. The stored routing duration already includes an eight-minute allowance where an endpoint-longitude rule indicates a possible Jhelum crossing. The model allows half a minute per completed 500 m of route, with at least one stop, and adds the junction penalty J after applying congestion. The 250 m boarding-point spacing used to estimate access serves a separate purpose.'
fix(205,'The second term limits','The five directly retimed routes bypass this cap. For other services the second term limits')
fix(209,'We sum','The reconstruction infers the binding electric fleet floors from published allocations. Reproduction on those routes is partly mechanical. We sum')
fix(219,'Five routes use their own corridor evidence and 84 use the median for their type.','Five routes retain their measured corrections. The remaining 84 receive class-specific pace assumptions. The effective-pace case includes observed stationary time and also allows terminal recovery. A second case uses moving speed with modelled stops and junctions to examine possible overlap in these allowances.')
fix(227,'3.65 km of route alignment.', '3.65 km of route alignment under exact link matching. Allowing coordinate snapping at up to 10 m raises the ratio to as much as 4.02.')
fix(270,'would yield 914 vehicles','would yield 914 vehicles before any separate deployment constraints')
fix(280,'Two changes contribute to the discrepancy.', 'All 20 belong to the protected electric backbone. Outside that network agreement reaches 79.5%. Two changes contribute to the overall discrepancy.')
a[288]='In the straight-line disc comparison, 114,879 residents live near the geocoded intermediate places and 13,087 lie outside all proposed walking catchments. Across eight combinations of point screening and geometry, the latter count ranges from 3,822 to 13,087. This sensitivity range is descriptive. It identifies areas for field inspection without establishing how many people lost a previously available bus.'
a[300]='Of 68 consolidated terminal pairs, 66 retain a direct service and two require an interchange. Modelled waiting depends on the duty factor and the arrival process [@welding1957instability; @osuna1972control]. Across 16 combinations, the median difference ranges from 199.2 minutes shorter to 16.4 minutes longer. The observed duty proxy comes from app drivers on electric buses. It cannot establish how often private permit holders operated. The illustrative transfer penalties at break-even are 71.31 and −8.54 minutes for the two affected pairs. The latter pair fares worse even with no interchange penalty.'
a[306]='Using separate vehicle-class assumptions, annual gross operating expenditure is provisionally estimated at INR 513–859 crore for the planned duty and INR 165–276 crore under the shorter duty assumption. Corresponding emissions are 55–82 and 17–26 thousand tonnes of carbon dioxide. Diesel fuel economy and cost per kilometre still require local verification. These scenarios omit separate crew costs, capital expenditure, depots and charging infrastructure. They supply different amounts of service and cannot establish savings for an equivalent timetable.'
for i,t in enumerate(a):
    if t.startswith('Two alternatives in Table 4'): a[i]+=' The extensive-merging exercise sums the existing allocations of surviving services without resizing them for displaced demand. It also allows indirect consolidation through connected groups. Its fleet is an illustrative accounting result.'
    if '13,087' in t and i not in [3,288]:print('Review',i)
    if 'The largest estimated losses' in t: a[i]=t.replace('The largest estimated losses at Zoonimar and Rainawari provide starting locations for a field inspection.', 'Zoonimar and Rainawari are candidates for a field inspection under the initial point-based screen.')
fix(341,'Scaling the observed operation','If each reported trip represents a round trip, scaling the observed operation')
fix(341,'It falls outside the specified tolerance of 15% throughout the range.', 'Counting each direction separately instead yields a ratio of 0.64–0.79. Both interpretations fail the 15% tolerance, but the direction of the discrepancy reverses. The operator must confirm the reporting unit.')
fix(345,'Requiring repeated observations','Of these services, 171 have at least half their alignment observed and 137 have at least four-fifths. Requiring repeated observations')
fix(347,'Across 14 matched corridors','Across the five matched corridors in the register audit')
a[347]+=' After retiming these same five corridors, the median ratio is 0.71 and mean absolute percentage error is 25.6%. On eight separate partial matches the pace error is 31.1% with rank correlation 0.12.'
fix(349,'The city-core adjustment reproduced mean moving speed to within 1.4%, yet the overall time calculation remained optimistic.', 'Across 14 corridor matches, the mean signed moving-speed bias of +1.4% masks a mean absolute percentage error of 28.4% and rank correlation of −0.07.')
fix(349,'A reasonable estimate of speed in motion can therefore coexist with a timetable that allows insufficient time for the vehicle to return.', 'The small signed bias provides little assurance about individual routes.')
fix(357,'0.94','0.95')
fix(357,'0.55','0.58')
fix(357,'0.32 and 0.13','0.30 and 0.15')
a[357]+=' Using moving pace and modelled stops instead gives a wider central range of approximately 1,093–1,342 buses.'
fix(403,'assigns 303 vehicles','allocates 299 of the 303 budgeted vehicles')
a[49]='Reviews of transit planning cover both the design of bus networks and the organisation of operations [@ibarrarojas2015planning; @duranmicco2022survey]. Applications include route design and the joint selection of routes and frequencies [@cipriani2012transit; @szeto2011simultaneous]. An inherited register presents a prior question. Which records represent distinct travel opportunities?'
a[51]='One approach to overlapping services in Bangkok used onboard counts to inform route consolidation [@hoonsiri2020energy]. Without comparable counts an authority can identify overlapping road segments but cannot calculate how many passengers would be affected by withdrawing a service.'
fix(65,'although the completeness of each feature class varies geographically','with documented geographic differences in road mapping')
fix(77,'used a demand matrix.', 'were coded at data intensity level 4. Four of these entries leave the precise source of the demand input unclear.')
a[339]='The first comparison used OpenStreetMap buildings. Rank correlations of 0.657 at route level and 0.312 across populated grid cells failed the requirement to reach 0.6 at both scales. The Microsoft layer was introduced after that test. Its footprint area correlated with population at 0.975 across catchments and 0.950 across populated 1 km cells. This exploratory comparison may share settlement inputs with WorldPop. It cannot establish residential occupancy or independently validate the population totals.'
out='\n'.join(a[1:])+'\n'
if p.read_text(encoding='utf8') not in (s,out): raise RuntimeError('Input has been edited')
p.write_text(out,encoding='utf8',newline='\n')
