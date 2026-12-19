# The national pack: every state's Wikidata places, by the Ohio rules, cut into river-basin tiles (HUC4) for the game.
# Seals are not snapped here: the game checks each one live as a walker approaches (decided 18 Dec), and shows it only if it passes.
import json,re,glob,collections,math,sys,hashlib,os
sys.path.insert(0,'/home/claude/long-water/tools/ohio')
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
import gen
sys.path.insert(0,'/home/claude/audit');from respect import drop
from motifs import M
from court_motifs import CM,COURT_OF
src=open('/home/claude/long-water/tools/ohio/anchors.py').read();exec(src[src.index('KIND=['):src.index('rows=collections')])
OWN+=r'|tuscarora|occaneechi|haliwa|saponi|cherokee|shawnee|lumbee|navajo|apache|lakota|sioux|ojibwe|chippewa|pueblo|hopi|seminole|creek nation|choctaw|chickasaw|confedera|plantation|slave|lynch|battle|psychiatric|hospital|internment|massacre|segregat'
OUT='/home/claude/blueblaze/app/packs';os.makedirs(OUT,exist_ok=True)
BASE=json.load(open('/home/claude/blueblaze/app/reaches.json'))
BLOCKQ={'Q7074339','Q5328518','Q5366281','Q5056714','Q5210832','Q6309868','Q106522212','Q6129120','Q4906492','Q7205340','Q134088911','Q5470727','Q2493254'}
NOMYTH={'Q123150328'}
rows=collections.defaultdict(lambda:{'cls':set()})
for f in glob.glob('wd/*.json'):
    st=os.path.basename(f).split('_')[0]
    for b in json.load(open(f))['results']['bindings']:
        r=rows[b['i']['value'].rsplit('/',1)[1]];r['st']=st
        r['name']=b['iLabel']['value'];r['desc']=b.get('iDescription',{}).get('value','');r['cls'].add(b['clsLabel']['value'].lower())
        m=re.search(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)',b['coord']['value'])
        if not m:continue
        r['lng'],r['lat']=float(m[1]),float(m[2])
        if 'nrhp' in b:r['nrhp']=b['nrhp']['value']
        if 'gone' in b:r['gone']=1
        if 'year' in b:
            try:r['year']=min(int(b['year']['value']),r.get('year',9999))
            except ValueError:pass
        if 'art' in b:r['art']=b['art']['value']
print('rows',len(rows))
H=[]
for f in glob.glob('huc/*.json'):H+=json.load(open(f))['features']
HP=[shape(f['geometry']) for f in H];HT=STRtree(HP)
TR=[shape(f['geometry']) for f in json.load(open('tribal.json'))['features'] if f.get('geometry')];TT=STRtree(TR)
def huc(p):
    for i in HT.query(p):
        if HP[i].contains(p):return H[i]['properties']
def tribal(p):return any(TR[i].contains(p) for i in TT.query(p))
out=[];why=collections.Counter()
for q,r in rows.items():
    if 'lat' not in r:continue
    if q in BLOCKQ:why['blocked']+=1;continue
    cl=' | '.join(sorted(r['cls']));txt=(r['name']+' '+r['desc']).lower()
    if r.get('gone') or re.search(r'\b(former|demolished|destroyed|razed|removed|burned|collapsed|relocated|proposed|future|planned|defunct)\b',r['desc'].lower()):why['gone or not built']+=1;continue
    if re.fullmatch(r'Q\d+',r['name']):why['no name']+=1;continue
    if re.search(r'\b(mound|earthworks?|indian|village site|reservation|petroglyph|pictograph|rock art|pueblo ruin|cliff dwelling)\b',txt) or 'archaeological site' in cl:why['Indigenous ground']+=1;continue
    if re.search(NOT,cl) or re.search(r'\b(houses?|homes?|homestead|farms?|farmstead|ranch|plantation|church|cemetery|school|academy|apartments?|residences?|flats|mansion|cottage|cabin|barn)\b',r['name'].lower()) or re.search(r'\b(historic (house|home)|house in|home in|residence|farm in|ranch in)\b',r['desc'].lower()):why['excluded ground']+=1;continue
    if re.search(r'\b(agency|department|authority|organi[sz]ation|company|corporation|foundation|association|society|business|brand|manufacturer|facility|plant|station \(radio|radio station|television station)\b',r['desc'].lower()):why['organisation or works']+=1;continue
    if re.search(r'wildlife management area|game land|hunting|shooting range|military|army|navy|air force|national guard|missile|prison|correctional',txt+' '+cl):why['hunting, military or prison']+=1;continue
    kind=next(((k,w) for pat,k,w in KIND if any(re.search(pat,c) for c in r['cls'])),None)
    if not kind:why['no playable kind']+=1;continue
    k,w=kind
    if k in('dam','district','building') and re.search(r'\b(state park|nature preserve|state forest|nature reserve|national river|national park)\b',r['desc'].lower()):k,w='preserve',2
    if k=='dam' and 'art' not in r:why['unsung dam']+=1;continue
    if k=='spring' and 'art' not in r:why['unsung spring']+=1;continue
    if k=='district' and re.search(r'\b(college|campus|university)\b',r['name'].lower()):why['campus']+=1;continue
    if k=='park' and not('art' in r or 'nrhp' in r):w=0.5
    # a building counts only when its name says what kind of working building it is; estate names (Hickory Hill, Mount Hope) are homes far more often than not
    if k=='building' and (re.search(r'\b(plantation|home|house|manor|estate|residence|homestead|farm|dwelling|villa)\b',r['desc'].lower()) or not re.search(r'\b(building|bank|store|mill|block|exchange|office|post office|warehouse|depot|company|market|arcade|factory|works|customs|opera|commercial|historic district|courthouse|hall|tower|garage|station|shop|plaza|center|centre|lofts?)\b',r['name'].lower())):why['a building with no working name']+=1;continue
    if re.search(r'\bhotel\b',r['name'].lower()):why['excluded ground']+=1;continue
    dw=drop(r['name'],k)
    if dw:why['rule 6: '+dw]+=1;continue
    p=Point(r['lng'],r['lat']);hu=huc(p)
    if not hu:why['no basin']+=1;continue
    if tribal(p):why['tribal land']+=1;continue
    s=w+(2 if 'art' in r else 0)+(1.5 if 'nrhp' in r else 0)+(0.5 if 'year' in r else 0)
    if s<2.5 or not(r['desc'] or r.get('art') or r.get('nrhp')):why['too little on record']+=1;continue
    own=bool(re.search(OWN,txt)) or hu['huc8'][:2] in('19','20','21','22') or q in NOMYTH
    out.append({'q':q,'n':r['name'],'d':r['desc'],'kind':k,'lat':round(r['lat'],5),'lng':round(r['lng'],5),'reach':hu['huc8'],'reachName':hu['name'],'year':r.get('year'),'nrhp':r.get('nrhp'),'art':r.get('art'),'own':own,'score':s})
print('kept',len(out),'dropped',dict(why))
def m(a,b):return math.hypot((a['lat']-b['lat'])*111.2,(a['lng']-b['lng'])*111.2*math.cos(math.radians(a['lat'])))*1000
import subprocess
ST=json.loads(subprocess.run(['node','-e',"const h=require('fs').readFileSync('/home/claude/blueblaze/app/index.html','utf8');const S=eval(h.match(/const STOPS=(\\[[\\s\\S]*?\\]);\\n/)[1]);console.log(JSON.stringify(S.map(s=>[s.lat,s.lng])))"],capture_output=True,text=True).stdout)
grid=collections.defaultdict(list);have={s['id'] for s in BASE['seals']}
for la,ln in ST:grid[(int(la/.01),int(ln/.01))].append({'lat':la,'lng':ln,'w':1})   # rule 12: hand-written lore wins within 1 km

for s in BASE['seals']:grid[(int(s['lat']/.01),int(s['lng']/.01))].append(s)
out.sort(key=lambda o:-o['score']);seals=[]
for o in out:
    if 'w-'+o['q'] in have:continue
    gk=(int(o['lat']/.01),int(o['lng']/.01))
    if any(m(o,s)<(1000 if s.get('w') else 800) for dx in(-1,0,1) for dy in(-1,0,1) for s in grid[(gk[0]+dx,gk[1]+dy)]):continue
    seals.append(o);grid[gk].append(o)
print('seals',len(seals))
# motifs: once per Reach, the original library first, then the Court motifs; seeded with what the base file already used
ALL=M+CM;used=collections.defaultdict(set)
for s in BASE['seals']:
    if s.get('motif'):used[s['reach']].add(s['motif'])
h=lambda *a:int(hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest(),16)
for s in sorted(seals,key=lambda s:-s['score']):
    s['record']=gen.record(s);s['myth']=None
    if s['own']:continue
    v=gen.slots(s);v['reach']=gen.reach_name(s['reachName'])
    for lib in(M,CM):
        opts=sorted([x for x in lib if s['kind'] in x[1] and x[0] not in used[s['reach']]],key=lambda x:h(s['q'],x[0]))
        for mid,_,t in opts:
            txt=gen.fill(t,v)
            if txt and len(txt)<=330:s['myth']=txt;s['motif']=mid;used[s['reach']].add(mid);break
        if s['myth']:break
print('with myth',sum(1 for s in seals if s['myth']))
# tiles by HUC4
T=collections.defaultdict(lambda:{'seals':[],'reaches':[],'basins':[]});box={}
for f,g in zip(H,HP):
    p=f['properties'];t=p['huc8'][:4];gg=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g
    o=gg.simplify(.012);T[t]['basins'].append({'id':p['huc8'],'name':gen.reach_name(p['name']),'c':[round(v,3) for v in gg.representative_point().coords[0]],'o':[[round(x,3),round(y,3)] for x,y in o.exterior.coords]})
    x0,y0,x1,y1=g.bounds;b=box.get(t);box[t]=[min(b[0],x0),min(b[1],y0),max(b[2],x1),max(b[3],y1)] if b else [x0,y0,x1,y1]
seen=set()
for s in seals:
    t=s['reach'][:4];T[t]['seals'].append({'id':'w-'+s['q'],'reach':s['reach'],'name':s['n'],'sort':s['kind'],'lat':s['lat'],'lng':s['lng'],'myth':s['myth'],'fact':s['record'],'src':s.get('art') or 'https://www.wikidata.org/wiki/'+s['q'],'ct':COURT_OF.get(s['kind'],'razor'),**({'motif':s['motif']} if s.get('motif') else {})})
    if s['reach'] not in seen:
        seen.add(s['reach']);f=next(f for f in H if f['properties']['huc8']==s['reach']);g=shape(f['geometry']);g=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g
        T[t]['reaches'].append({'id':s['reach'],'name':gen.reach_name(f['properties']['name']),'outline':[[round(x,4),round(y,4)] for x,y in g.simplify(.006).exterior.coords],'canal':[],'facts':[],'myth':''})
idx=[]
for t,d in T.items():
    json.dump(d,open(f'{OUT}/{t}.json','w'),separators=(',',':'),ensure_ascii=False);idx.append([t]+[round(v,3) for v in box[t]])
json.dump(sorted(idx),open(f'{OUT}/index.json','w'),separators=(',',':'))
sz=sum(os.path.getsize(f) for f in glob.glob(OUT+'/*.json'))
print('tiles',len(idx),'bytes',sz,'largest',max((os.path.getsize(f),f) for f in glob.glob(OUT+'/*.json')))
print('by Court',collections.Counter(COURT_OF.get(s['kind'],'razor') for s in seals))
print('by state',collections.Counter(rows[s['q']]['st'] for s in seals).most_common(60))
