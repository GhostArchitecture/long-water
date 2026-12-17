import json,re,math,html,collections,hashlib
from shapely.geometry import LineString,Polygon
L=json.load(open('sw_loops.json')); N=json.load(open('/tmp/nps.json'))['data']; V=json.load(open('vc.json'))['data']
def km(a,b):
    p=math.radians; x=math.sin(p(b[0]-a[0])/2)**2+math.cos(p(a[0]))*math.cos(p(b[0]))*math.sin(p(b[1]-a[1])/2)**2; return 12742*math.asin(min(1,math.sqrt(x)))
def enc(c):
    o='';la=ln=0
    for x,y in c:
        for v in (round(y*1e5)-la,round(x*1e5)-ln):
            v=~(v<<1) if v<0 else v<<1
            while v>=32: o+=chr((32|(v&31))+63); v>>=5
            o+=chr(v+63)
        la,ln=round(y*1e5),round(x*1e5)
    return o
# ---- what is left out: bike tracks, roads, gyms, sites that charge or ask for membership, typos of a trail already kept
DROP=r'(?i)campground|fitness|parcours|creamy whip|the wall|abracadabra|frankenlight|short park|wilson park|storybook|sol trace|shared use|bates-coombs|kuliga'
OUT=r'(?i)cincinnati nature center|rowe woods|long branch|wilson park|boone county|devou|winton woods cam|kramer preserve|robert w\. short|shor park'
FIXG={'E. Milo Beck Park':'Milo Beck Park','Gallagher Fen Sate Nature Preserve':'Gallagher Fen State Nature Preserve','Wegerzyn Gardens Metropark':'Wegerzyn Gardens MetroPark','Forest Run Wildlife Preserve Metropark':'Forest Run MetroPark','Forest Run MetroPark Timberman Ridge Area':'Forest Run MetroPark','Meadow Ridge Metropark':'Meadow Ridge MetroPark','Salamander Run':'Salamander Run MetroPark','Hueston Woods State Nature Reserve':'Hueston Woods State Park','Caesar Creek Gorge State Natural Area':'Caesar Creek State Park','Bachelor Preserve North Loop':'Bachelor Preserve','Otto Armleder Memorial Park & Recreation Complex':'Armleder Park'}
FIXR={'Orange Trial':'Orange Trail','Tallgrass Prarie Trail':'Tallgrass Prairie Trail','Swamp Forrest Trail':'Swamp Forest Trail',"Caesar's Trace":"Caesar's Trace",'Junction Trail (J)':'Junction Trail'}
G={};R=[]
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
# Audit, 17 Dec 2026: these are tagged in OpenStreetMap as bridle trails or a designated mountain-bike trail
SHARED={('Sycamore State Park','Blue Trail'),('Sycamore State Park','Red Trail'),('Sugarcreek MetroPark','Brown Trail'),('Cuyahoga Valley National Park','Wetmore Trail'),('Cuyahoga Valley National Park','Riding Run Trail'),('William Harbin Park','Green Trail')}
for o in L:
    if (o['park'],o['name']) in SHARED: continue
    if re.search(DROP,o['name']) or re.search(OUT,o['park']) or o['name'] in('Cabin Loop Trai',"Ceaser's Trace"): continue
    park=FIXG.get(o['park'],o['park']); name=FIXR.get(o['name'],o['name'])
    tier='nation' if 'National Park' in park else 'state' if re.search(r'State (Park|Nature|Natural)',park) else 'metro'
    ring=LineString(o['ring']).simplify(.00005); P=Polygon(o['ring']).representative_point(); gid='cuva' if tier=='nation' else slug(park)
    g=G.setdefault(gid,{'id':gid,'n':park,'t':tier,'pts':[]}); g['pts'].append((P.y,P.x)); R.append({'id':gid+'.'+slug(name),'g':gid,'n':name,'mi':o['mi'],'l':enc(ring.coords)})
for g in G.values():
    p=g.pop('pts'); g['lat'],g['lng']=round(sum(a for a,_ in p)/len(p),4),round(sum(b for _,b in p)/len(p),4)
G['taylorsville-metropark']={'id':'taylorsville-metropark','n':'Taylorsville MetroPark','t':'metro','lat':39.8741,'lng':-84.1619}
# ---- national ground. Where the walker can stand: the first visitor center, or the park's own point
vc={}
for v in V:
    try: vc.setdefault(v['parkCode'],(float(v['latitude']),float(v['longitude'])))
    except ValueError: pass
WILD=('National Park','National Park & Preserve','National Preserve','National Recreation Area','National Seashore','National Lakeshore','National River','National Scenic River','National River & Recreation Area','Wild & Scenic River','National Scenic Riverways','National Scenic Riverway','National Reserve','National Parks','National and State Parks','National Geologic Trail','Wild River','National Wild and Scenic River')
OWN={'meve','havo','hale','jeff','choh'}                       # sacred or solemn ground inside a natural designation
for p in N:
    if p['designation'] in('National Historic Trail','National Scenic Trail') : continue
    c=(float(p['latitude']),float(p['longitude'])); w=vc.get(p['parkCode'])
    if w and km(w,c)<250 and w[0]: c=w
    d=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',p['description']))).strip(); s=re.split(r'(?<=[.!?])\s+(?=[A-Z"“])',d)[0]
    wild=(p['designation'] in WILD or 'National Park' == p['designation']) and p['parkCode'] not in OWN
    g=G.setdefault(p['parkCode'],{'id':p['parkCode'],'t':'nation'}); g.update({'n':p['fullName'],'lat':round(c[0],4),'lng':round(c[1],4),'nps':1,'s':p['states'].replace(',',', ') if len(p['states'])<12 else ''})
    if not wild: g['own']=1
    if 25<len(s)<240: g['f']=s
# ---- national loops, from the Park Service's own list. Nothing with cliffs, rungs, scrambles or permits
T=[]
for f in('ttd_0.json','ttd_500.json'): T+=json.load(open(f))['data']
RISK=r'(?i)\bcliff|rung|ladder|scrambl|exposed|permit|technical|strenuous|steep drop|mountain lion|backpack|overnight|snowshoe|ski\b|\bbike|bicycl|horse|paddle|drive the|driving|canoe|ranger-led|guided'
seen=set()
for x in T:
    t=x['title']; b=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x['shortDescription']+' '+x['longDescription'])))
    if not re.search(r'\bloop\b',t,re.I) or not any(re.search('Hik|Walk',a['name']) for a in x['activities']) or re.search(RISK,t+' '+x['shortDescription']) : continue
    m=re.search(r'(\d*\.?\d+)[- ]?(?:mile|mi\b)',x['shortDescription']) or re.search(r'(\d*\.?\d+)[- ]?(?:mile|mi\b)[^.]{0,30}loop',b) or re.search(r'loop[^.]{0,40}?(\d*\.?\d+)[- ]?(?:mile|mi\b)',b)
    try: la,ln=float(x['latitude']),float(x['longitude'])
    except ValueError: continue
    c=x['relatedParks'][0]['parkCode'] if x['relatedParks'] else ''
    if not m or c not in G or c=='cuva' or km((la,ln),(G[c]['lat'],G[c]['lng']))>160: continue
    mi=float(m[1]); n=re.sub(r'(?i)^(hike|walk|take|explore|stroll|discover)\s+(on\s+)?(the\s+|a\s+)?','',t).strip(); n=n[0].upper()+n[1:]
    if not .25<=mi<=9 or (c,n) in seen or len(n)>60: continue
    seen.add((c,n)); R.append({'id':c+'.'+slug(n)[:40],'g':c,'n':n,'mi':mi,'lat':round(la,5),'lng':round(ln,5),'u':x['url'].replace('https://www.nps.gov/','')})
ids=collections.Counter(r['id'] for r in R); R=[r for i,r in enumerate(R) if ids[r['id']]==1 or not any(q['id']==r['id'] for q in R[:i])]
# ---- the water between grounds: each component joined by its shortest crossings, none over 700 km
g=list(G.values()); E=sorted((km((a['lat'],a['lng']),(b['lat'],b['lng'])),i,j) for i,a in enumerate(g) for j,b in enumerate(g) if i<j); up=list(range(len(g)))
def root(i):
    while up[i]!=i: up[i]=up[up[i]]; i=up[i]
    return i
W=[]
for d,i,j in E:
    if d>700: break
    if root(i)!=root(j): up[root(i)]=root(j); W.append([i,j])
A={'made':'2026-12-17','grounds':g,'rounds':R,'water':W}; json.dump(A,open('atlas.json','w'),separators=(',',':'),ensure_ascii=False)
print('grounds',len(g),collections.Counter(x['t'] for x in g),'own story',sum('own' in x for x in g),'| rounds',len(R),'traced',sum('l' in r for r in R),'| water',len(W),'| bytes',len(open('atlas.json','rb').read()))
print(sorted({x['n'] for x in g if x['t']!='nation'})); print([ (r['n'],r['mi'],r['g']) for r in R if 'u' in r][:70])
print('longest',sorted(((r['mi'],r['n'],r['g']) for r in R if 'l' in r),reverse=True)[:14])
