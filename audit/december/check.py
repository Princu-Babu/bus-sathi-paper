from pathlib import Path
import hashlib
import pandas as pd, numpy as np, json, re, sys, subprocess, csv
A=Path('audit/december')
D=Path('data/derived')
P=Path('paper/reference_draft/manuscript.md')
if hashlib.sha256(P.read_text(encoding='utf8').encode()).hexdigest()!='23098d8d43caf4b0276ea54b8557e004e2bf89de87d61554a4c11ce8018356fd':
 raise ValueError('Review locators.txt against the edited manuscript before updating its digest.')
def save(p,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
checks=[['Evidence','Operation','Actual','Expected','Status']]
def test(label,v,target):
 checks.append([src,label,json.loads(json.dumps(v,default=lambda x:x.item())),target,'PASS' if v==target else 'REVIEW'])
def read(f):
 global src
 src='data/derived/'+f+'.csv'
 return pd.read_csv(src)
raw=src='data/raw/Rationalised_Routes_Kashmir_v3.csv'
d=pd.read_csv(raw)
r=d[d.Fleet_Required>0]
test('rows, active fleet>0, absorbed',[len(d),len(r),sum(d.Action_Taken=='MERGED_INTO_TRUNK')],[644,186,458])
test('HPV MPV LPV total',r[['HPV_Count','MPV_Count','LPV_Count','Fleet_Required']].sum().tolist(),[187,754,70,1011])
test('per route split errors',sum(r.HPV_Count+r.MPV_Count+r.LPV_Count!=r.Fleet_Required),0)
test('CMP_Trunk routes and fleet',[sum(r.CMP_Trunk),r[r.CMP_Trunk].Fleet_Required.sum()],[30,283])
test('sum ceil(cycle/headway)',int(np.ceil(r.Cycle_Time_Min/r.Headway_Min).sum()),794)
test('headways 15,20,35,50',r.Headway_Min.value_counts().sort_index().tolist(),[30,25,69,62])
test('route types Peri,Regional,Urban',r.Route_Type.value_counts().sort_index().tolist(),[47,71,68])
b=read('a02_catchment_bias')
for col,v in [('pop_euclid',37.4),('pop_net',59.7)]:test('median 100*(E-N)/'+col,round(((b.pop_euclid-b.pop_net)/b[col]).median()*100,1),v)
t=r.merge(read('a04_route_tiers'),on='New_Route_ID',validate='one_to_one')
eq=t.Priority_Band.map({'HP':1,'MP':2,'LP':3})==t.tier_rank
test('joined rank agreement all and outside backbone',[round(100*x.mean(),1) for x in (eq,eq[~t.CMP_Trunk])],[68.3,79.5])
x=t[(t.Priority_Band=='HP')&(t.tier_rank==3)]
test('HP in lowest tier, protected subset',[len(x),sum(x.CMP_Trunk)],[20,20])
mc=read('a09_mc_draws')
test('draws',len(mc),5000)
for c,v in [('fleet_A',[989,1013,1058]),('fleet_B',[1130,1182,1266]),('fleet_B_moving',[1093,1182,1342]),('tier_agreement',[94.6,97.3,100])]:
 test(c+' percentiles 5 50 95',(mc[c].quantile([.05,.5,.95])*(100 if c=='tier_agreement' else 1)).round(1 if c=='tier_agreement' else 0).tolist(),v)
t=read('a09_route_tier_stability')
test('rates strictly above 0.80',sum(t.tier_stability_rate>.8),178)
ss=read('a09_sobol_indices')
for o,k,v in [('fleet_A','FLEET_SPARE_RATIO',.95),('fleet_B','FLEET_SPARE_RATIO',.58),('fleet_B','PACE_PERI',.30),('fleet_B','PACE_URBAN',.15)]:
 test(o+' '+k+' ST rounded',round(ss.loc[(ss.output==o)&(ss.parameter==k),'ST'].item(),2),v)
y=read('a15_funding_sequence').query('within_budget==True')
test('within budget rows, fleet, final cumulative %',[len(y),sum(y.fleet),round(100*y.cum_coverage.iloc[-1],1)],[63,299,22.4])
z=read('v04_corridor_comparison').query("sample_status=='retimed_in_sample'")
for c,v in [('plan_oneway_min',47.6),('plan_oneway_pub_min',25.6)]:test('MAPE five '+c,round((z[c]/z.obs_oneway_min-1).abs().mean()*100,1),v)
src='paper/literature_review/table1_final.csv'
l=pd.read_csv(src)
test('corpus, full texts, equity none, full plans',[len(l),sum(l.basis=='fulltext'),sum(l.equity=='none'),sum(l.implementable_plan=='Yes')],[60,46,42,6])
src='data/derived/survey_scan_check.json'
marks=json.loads(Path(src).read_text())
for key,n in marks['total'].items():
 test('sum parts '+key,sum(p[key] for p in marks['parts'].values()),n)
save(A/'checks.csv',checks)
print([x for x in checks if x[-1]=='REVIEW'])

# Section-to-evidence map. Context is a search aid, not verification.
from collections import defaultdict, Counter
files=defaultdict(list)
for token in 'q01:1-23 a02b:24-25,30 a02_network:26-29 v04:15-19,31-36,55 a04:37-39 a10:40 a05:41 a11:42-43 a12:44-45 a13:46-47 a16:48,60 a06:49 a07:50 a14:51 a15:52,61 v01:53 v02:54 a09:56-58 survey_intake:67-68 survey_scan:69'.split():
 k,ids=token.split(':')
 for group in ids.split(','):
  for j in range(int(group.split('-')[0]),int(group.split('-')[-1])+1):files[j].append(next(D.glob(k+'*.json')).as_posix())
for j in range(62,67):files[j]=['paper/literature_review/'+x for x in ['prisma_counts.md','table1_summary.json','table1_final.csv','04_fulltext_verification.md']]
files[59]=['analysis/fleet_model.py','analysis/common.py','E:/kash/transit_kashmir_v3.py']
files[36].append(raw)
mapping={}
for i,blocks in enumerate(['1,8,28,45,56,57','1,8,40','62,63,64,65,66','11,18 11,12,13,14,20,21 1,5,54 1,18,20,54,67 1,10,24,25 18,69','5,59 1,2,24,55 26,27,28,42,44 20,59 30,59,54 8,9,45,59 37,39,59,36 31,36,55,59 18,35,53,54,67,68,69 56,57,58 56,57,58 67,68,69','1,2,3,8,40 26,27,28,29 43 6,36,59 7,8,9,40 42,43 36,48,56,60 37,38,39 44,45 41,50 46,47 49,51 52,56 67,68,69','54,59 53,54 15,16,17,18,19,31,32,33,34,35 56,57,58','8,9,45 39,45 28,48 50,54 58,69 1,64 61 14,21,24,45,56','8,45,54,56,57']):
 mapping[str(i)]=blocks.split()[0]
 if ' ' in blocks:
  for j,ids in enumerate(blocks.split(),1):mapping[f'{i}.{j}']=ids
old={'4.4':'26,27,28','4.5':'20,30,59','4.9':'54,59','4.10':'24,55','5.3':'15,16,17,31,32,33,34','5.7':'48,56,58','5.10':'46,47','5.11':'41,49,50','6.2':'18,53,54,55,56,57,58'}
risk={'97.8':'97.3% median, a09','179 of 186':'178 routes above 80%, a09','15,360':'14,336 evaluations, a09','1,054':'superseded cost envelope, a14','642–':'superseded class costs, a14','31.4':'two separate thresholds, a13','303':'299 allocated of 303, a15','13,087':'exposure proxy only, a12','1.29':'direction flips with trip definition, v02','1.4 %':'signed bias can conceal errors, v04','1.4%':'check signed bias, v04','0.94':'check Sobol estimates, a09','0.55':'check parameter versus Sobol estimate','0.32':'check updated sensitivity indices','37.4':'denominator E, not N','31.9':'denominator E, not N','0.975':'post hoc layer, v01','R2025A':'unconfirmed raster release','65.1':'q01 uses five matches','86.7':'one duty case only','43,809':'incidences, not distinct runs','95.7%':'check scope','342 permits':'legacy cohort','207 routes':'legacy cohort','1,009':'legacy fleet','0.18':'check scale against 0.33','upper bound':'review direction and assumptions','pre-registered':'obtain dated registration','validated against ridership':'no independent patronage test'}
num=re.compile(r'(?<![A-Za-z0-9])[-−+]?\d+(?:,\d{3})*(?:\.\d+)?(?:\s?%)?')
def flags(t):return ' / '.join(v for k,v in risk.items() if k.lower() in t.lower())
def base(path):
 snapshot=A/'base_721fb07.md'
 if snapshot.exists():return snapshot.read_text(encoding='utf8')
 return subprocess.check_output(['git','show','721fb07:'+path]).decode()
locations={}
for row in (A/'locators.txt').read_text(encoding='utf8').splitlines():
 span,label,note=row.split('|',2)
 lo,*hi=map(int,span.split('-'))
 for n in range(lo,(hi or [lo])[0]+1):locations[n]=label+' — '+note
versions=[('Revised',P.as_posix(),P.read_text(encoding='utf8')),('721fb07',P.as_posix(),base(P.as_posix()))]
versions += [('Original',f.as_posix(),f.read_text(encoding='utf8')) for f in sorted(Path('paper/sections').glob('*.md'))]
lines=[['Version','Source','Lines','Section','Text','Numeric strings','Citation keys','Ledger pointers','Evidence candidates','Review category','Challenge']]
lines[0].append('Revised source notes')
mapping.update({'4.2':'1,2,24,55','4.3':'26,27,28,42,44','4.4':'20,59','4.5':'30,59,54','4.6':'8,9,45,59','4.7':'37,39,59,36','4.8':'31,36,55,59','4.9':'18,35,53,54,67,68,69','4.10':'56,57,58'})
old.update({'4.2':'11,18,20,54','4.3':'1,2,24,55','4.11':'56,57,58','4.12':'67,68,69'})
revised=dict(mapping)
revised.update({'5.1':'1,2,3','5.2':'40','5.3':'26,27,28,29','5.4':'70','5.5':'1,6,8,36','5.6':'37,38,39,42,43','5.7':'36,48,56,60','5.8':'1,8,40,45','5.9':'44,45','5.10':'42,43,45','5.12':'41,49,50,51','6.2':'53,54,55,56,57,58,15,16,17,18,19,31,32,33,34,35','6.3':'53,54,55,56,57,58'})
files[70]=['data/derived/a03_index_weights.json']
def index(ver,path,text):
 source_map=revised if ver=='Revised' else mapping
 section='0'; legacy=ver=='Original'; content=text.splitlines()
 for block in re.finditer(r'(?m)^[^\n]+(?:\n[^\n]+)*',text):
  start=text.count('\n',0,block.start())+1
  chunk=block.group()
  if not chunk.strip():continue
  h=re.match(r'^#+\s+(\d+(?:\.\d+)?)',chunk)
  if h:section=h[1]
  ids=list(map(int,(old.get(section) if legacy and section in old else source_map.get(section,source_map.get(section.split('.')[0],'1'))).split(',')))
  explicit=re.findall(r'CL-(\d+)',chunk)
  if explicit:ids=list(map(int,explicit))
  citations=re.findall(r'@([\w:-]+)',chunk)
  fs=list(dict.fromkeys(y for n in ids for y in files[n]))
  if section in ['4.4','4.5','4.7','4.10']:fs+=['analysis/a03_index_weights.py','data/derived/a03_index_weights.json']
  if section in ['3.4','5.4','5.7','4.7','4.8']:fs+=[raw]
  if citations:fs+=['paper/references.bib','audit/december/bibliography.csv']
  if section.startswith('2'):fs+=['audit/december/literature.md']
  if legacy and section[0] in '137':fs+=['audit/december/original.md']
  if section.startswith('4'):fs+=['analysis/fleet_model.py','analysis/common.py']
  if chunk.startswith('[FIGURE ') and not legacy:
   j=int(chunk[8])
   if j:fs=[next(Path('paper/figures').glob('fig'+['','02','03','06','07','08','09'][j]+'_*.png')).as_posix()]+fs
  for offset,line in enumerate(chunk.splitlines()):
   line=line.strip()
   sentences=[line] if line.startswith(('#','|','$','>','[')) else re.split(r'(?<=[.!?])\s+(?=[A-Z])',line)
   for st in sentences:
    nums=num.findall(re.sub(r'@[\w:-]+|CL-\d+','',st))
    cat='Heading or markup' if st.startswith(('#','|---')) else 'Author action' if st.startswith(('[Author','>')) else 'Literature review needed' if '@' in st else 'Model specification' if section.startswith('4') else 'Check numerical basis' if nums else 'Interpretation / evidence review'
    lines.append([ver,path,start+offset,section,st,' | '.join(nums),', '.join(citations),', '.join('CL-%02d'%n for n in ids),'; '.join(dict.fromkeys(fs)),cat,flags(st)])
    note=locations.get(start+offset,'') if ver=='Revised' else ''
    if note:
     extra=[p.as_posix() for p in sorted(D.glob('*.json')) if re.search(r'\b'+p.stem.split('_')[0]+r'(?=\b|_)',note)]
     lines[-1][8]='; '.join(dict.fromkeys(extra+lines[-1][8].split('; ')))
    lines[-1].append(note)
for v in versions:index(*v)
save(A/'line_index.csv',lines)
print(Counter(r[0] for r in lines[1:]))
if len(sys.argv)>1:
 g=Path(sys.argv[1]);rows=[['Export line','Text','Numbers','Challenge','Exact text match','Evidence candidates']]
 norm=lambda s:re.sub(r'\W','',s.lower())
 bytext={norm(r[4]):r for r in lines[1:] if len(norm(r[4]))>15}
 for i,line in enumerate(g.read_text(encoding='utf-8-sig').splitlines(),1):
  if line.strip():
   r=bytext.get(norm(line))
   rows.append([i,line,' | '.join(num.findall(line)),flags(line) or 'Check against section source and manuscript index',f'{r[0]} {r[1]} L{r[2]}' if r else '',r[8] if r else ''])
 save(g.parent/'Google_doc_review.csv',rows)
 print('Google lines',len(rows)-1)
if any(x[-1]!='PASS' for x in checks[1:]):sys.exit(1)
