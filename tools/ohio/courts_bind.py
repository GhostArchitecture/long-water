# Gives every Reach seal its Court by kind, and binds the Court motifs to seals that had run out of motifs (record only).
# Seals that already carry a myth keep it word for word, so nothing a walker has read changes.
import json,re,hashlib,collections,sys
sys.path.insert(0,'.')
from court_motifs import CM,COURT_OF
from gen import fill,words,reach_name
APP=sys.argv[1] if len(sys.argv)>1 else '/home/claude/blueblaze/app/reaches.json'
src=open('anchors.py').read();exec(src[src.index('OWN='):src.index('\n',src.index('OWN='))])
OWN+=r'|tuscarora|occaneechi|haliwa|saponi|cherokee|lumbee|confedera|plantation|slave|lynch|battle|psychiatric|hospital'
RX=json.load(open(APP));nm={**{b['id']:b['name'] for b in RX['basins']},**{r['id']:r['name'] for r in RX['reaches']}}
KW=r'\s+(Covered Bridge|Bridge|Historic District|Commercial Historic District|Residential Historic District|Commercial District|District|Park|State Park|Metro ?Park|Nature Preserve|State Nature Preserve|Preserve|Reservation|Dam|Lake|Falls|Spring|Station|Depot|Courthouse|City Hall|Town Hall|Library|Museum|Theatre|Theater|Building|Tower|Mill|Lock)$'
NOMYTH={'w-Q123150328'}   # Dix Park: grounds of a former psychiatric hospital, record only
used=collections.defaultdict(set);h=lambda *a:int(hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest(),16)
for s in RX['seals']:
    s['ct']=COURT_OF.get(s['sort'],'razor')
c=collections.Counter()
for s in sorted(RX['seals'],key=lambda s:s['id']):
    if s.get('myth') or s['id'] in NOMYTH or re.search(OWN,(s['name']+' '+s['fact']).lower()):continue
    m=re.search(r'Dated (\d{4})\.',s['fact']);v={'name':s['name'],'short':re.sub(KW,'',s['name']).strip() or s['name'],'reach':nm.get(s['reach'],'').strip() or reach_name('this')}
    if m and 1700<int(m[1])<=2026:
        v['year']=m[1];a=2026-int(m[1])
        if a>=20:v['age']=words(a)+' years'
    opts=sorted([x for x in CM if s['sort'] in x[1] and x[0] not in used[s['reach']]],key=lambda x:h(s['id'],x[0]))
    for mid,_,t in opts:
        txt=fill(t,v)
        if txt and len(txt)<=330:s['myth']=txt;s['motif']=mid;used[s['reach']].add(mid);c[s['ct']]+=1;break
json.dump(RX,open(APP,'w'),separators=(',',':'))
print('seals',len(RX['seals']),'with myth now',sum(1 for s in RX['seals'] if s.get('myth')),'newly bound by Court',dict(c))
print('seals per Court',collections.Counter(s['ct'] for s in RX['seals']))
