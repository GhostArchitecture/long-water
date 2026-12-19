# Nationwide Rounds: real closed walking loops in named parks, from OpenStreetMap (ODbL), cut into river-basin tiles.
# Rounds per state go to rounds_st/{ST}.json; `python3 rounds_us.py tile` then writes rounds/{HUC4}.json and rounds/index.json.
# Respect: no loop in solemn, sacred, military or private ground, on tribal land, or in a Park Service unit that keeps its own story.
import json,re,math,sys,os,gc,glob,hashlib,collections
from shapely.geometry import LineString,Polygon,Point,shape
from shapely.ops import linemerge,polygonize,unary_union
from shapely.strtree import STRtree
sys.path.insert(0,'/home/claude/audit');from respect import drop
OSM='/home/claude/us/osm';OUTST='/home/claude/us/rounds_st';APP='/home/claude/blueblaze/app'
BASE=json.load(open(APP+'/atlas.json'))
def km(a,b):
    p=math.radians;x=math.sin(p(b[0]-a[0])/2)**2+math.cos(p(a[0]))*math.cos(p(b[0]))*math.sin(p(b[1]-a[1])/2)**2;return 12742*math.asin(min(1,math.sqrt(x)))
def length(c):
    s=0
    for (a,b),(x,y) in zip(c,c[1:]):s+=math.hypot((x-a)*math.cos(math.radians((b+y)/2))*111320,(y-b)*110950)
    return s
def enc(c):
    o='';la=ln=0
    for x,y in c:
        for v in (round(y*1e5)-la,round(x*1e5)-ln):
            v=~(v<<1) if v<0 else v<<1
            while v>=32:o+=chr((32|(v&31))+63);v>>=5
            o+=chr(v+63)
        la,ln=round(y*1e5),round(x*1e5)
    return o
def poly(e):
    if e['type']=='way':
        g=[(p['lon'],p['lat']) for p in e.get('geometry',[])]
        return Polygon(g).buffer(0) if len(g)>3 and g[0]==g[-1] else None
    ls=[LineString([(p['lon'],p['lat']) for p in m['geometry']]) for m in e.get('members',[]) if m.get('role')!='inner' and len(m.get('geometry') or [])>1]
    if not ls:return None
    ps=list(polygonize(linemerge(ls) if len(ls)>1 else ls));return unary_union(ps).buffer(0) if ps else None
def km2(g):
    c=g.centroid.y;return g.area*111.32*111.32*math.cos(math.radians(c))
BADNAME=r'\b(mtb|mountain bike|bike|bicycle|bridle|horse|equestrian|singletrack|pump track|disc golf|golf|atv|ohv|off[- ]?road|jeep|motocross|snowmobile|ski|xc|cross country ski|nordic|portage|canoe|kayak|water trail|paddl|connector|spur|cutoff|shortcut|access|service|haul|logging|fire road|road)\b'
def ok(t):
    if t.get('access') in('private','no','customers','permit','delivery','agricultural','forestry') or t.get('foot') in('no','private','discouraged'):return False
    if t.get('informal')=='yes' or t.get('abandoned') or t.get('disused') or t.get('highway') in('proposed','construction'):return False
    if t.get('sac_scale') not in(None,'hiking','mountain_hiking') or t.get('trail_visibility') in('bad','horrible','no'):return False
    if t.get('highway')=='track' and t.get('motor_vehicle') in('yes','designated','permissive'):return False
    if re.search(BADNAME,t.get('name',''),re.I) or (t.get('mtb:scale') or t.get('bicycle')=='designated' or t.get('horse')=='designated') and t.get('foot') not in('yes','designated'):return False
    if drop(t.get('name',''),'park'):return False
    return True
def rings(ways):
    ls=[LineString(w) for w in ways if len(w)>1]
    if not ls:return None
    u=unary_union(ls);ps=list(polygonize(u if u.geom_type!='LineString' else [u]))
    if not ps:return None
    whole=unary_union(ps);hull=max(whole.geoms,key=lambda g:g.area) if whole.geom_type=='MultiPolygon' else whole
    best=list(hull.exterior.coords);return best if length(best)>600 else None
TR=[shape(f['geometry']) for f in json.load(open('/home/claude/us/tribal.json'))['features'] if f.get('geometry')];TT=STRtree(TR)
def tribal(g):return any(TR[i].intersects(g) for i in TT.query(g))
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:40]
def tier(n,t):
    if re.search(r'\bNational (Park|Forest|Recreation Area|Seashore|Lakeshore|Preserve|Grassland|River|Wildlife Refuge|Scenic Area)\b',n):return 'nation'
    if re.search(r'\bState (Park|Forest|Natural Area|Nature Preserve|Preserve|Recreation Area|Wildlife Area|Game Land|Beach|Reserve)\b|\bWildlife Management Area\b|\bState Natural\b',n):return 'state'
    return 'metro'
# Park Service grounds already in the atlas: a park that holds one joins it; one that keeps its own story gets no Rounds
def unline(l):
    o=[];la=ln=0;i=0
    def n():
        nonlocal i
        r=k=0
        while True:
            b=ord(l[i])-63;i+=1;r|=(b&31)<<k;k+=5
            if b<32:break
        return ~(r>>1) if r&1 else r>>1
    while i<len(l):la+=n();ln+=n();o.append((ln/1e5,la/1e5))
    return o
BR=[(Polygon(unline(r['l'])).representative_point() if 'l' in r else Point(r['lng'],r['lat'])) for r in BASE['rounds']];BRN={(r['g'],r['n'].lower()) for r in BASE['rounds']}
def nearbase(p):return any(abs(q.y-p.y)<.01 and km((q.y,q.x),(p.y,p.x))<1.0 for q in BR)
# grounds the Order keeps out of: war and veterans' memorials, schools and campuses, church land, and places held sacred or kept for their people's story
GOUT=re.compile(r"veteran|soldier|war memorial|\bww ?i|national memorial|indian school|boarding school|cliff dwelling|ancients|ancestral|fremont indian|indian lands|chuckwalla|sunset crater|el malpais|san jacinto mountains|\bchurch (woodlands|grounds)|(saint|st\.?) [a-z']+ church|campus|university|educational|(?<!jubilee )college|\bschool\b|\bEKU\b|private|members only",re.I)
NPSG=[g for g in BASE['grounds'] if g.get('nps')];LOCAL=[g for g in BASE['grounds'] if not g.get('nps')]
def state(st):
    out=f'{OUTST}/{st}.json'
    if os.path.exists(out):return
    why=collections.Counter()
    P=[]
    for e in json.load(open(f'{OSM}/{st}_parks.json'))['elements']:
        t=e.get('tags',{});n=t.get('name','')
        if not n:continue
        if drop(n,'park') or GOUT.search(n):why['park: rule 6']+=1;continue
        if t.get('access') in('private','no','permit','customers','members') or t.get('protect_class') in('22','24','25','26') or re.search(r'military|(?<!corps of engineers)\barmy\b(?! corps)|navy|air force|reservation|tribe|tribal|nation lands|rancheria|pueblo|band of',n+' '+t.get('operator','')+' '+t.get('owner',''),re.I) or t.get('landuse')=='military':why['park: closed or tribal']+=1;continue
        try:g=poly(e)
        except Exception:g=None
        if g is None or g.is_empty:continue
        a=km2(g)
        if a<0.05:continue
        P.append({'n':n,'t':t,'g':g,'a':a})
    gc.collect();tree=STRtree([p['g'] for p in P])
    by=collections.defaultdict(list);rel=[];bike=set()
    W=json.load(open(f'{OSM}/{st}_trails.json'))['elements']
    for e in W:
        t=e.get('tags',{})
        if t.get('mtb:scale') or t.get('mtb') in('yes','designated') or t.get('route')=='mtb':bike.add(t.get('name'));continue
        if not t.get('name') or not ok(t) or not e.get('geometry') and not e.get('members'):continue
        if e['type']=='relation':rel.append(e);continue
        c=[(p['lon'],p['lat']) for p in e['geometry']];mid=Point(c[len(c)//2])
        inside=[P[i] for i in tree.query(mid) if P[i]['g'].contains(mid)]
        if not inside:continue
        big=[p for p in inside if p['a']>=0.2];park=min(big or inside,key=lambda p:p['a'])
        by[(id(park),t['name'])].append((c,park))
    del W;gc.collect()
    found={}
    def add(park,name,r):
        L=length(r)/1609.344
        if not .4<=L<=9:why['round: too short or long']+=1;return
        ring=Polygon(r)
        if not ring.is_valid or tribal(ring):why['round: tribal land or bad shape']+=1;return
        name=re.sub(r'\s*[-–(]\s*\d*\.?\d+\s*(mi|miles?)\.?\)?\s*$','',name,flags=re.I).strip()
        k=(id(park),name)
        if k in found or name in bike or re.search(r'private|members',name,re.I):return
        p=ring.representative_point()
        if nearbase(p):why['round: already in the hand-made atlas']+=1;return
        if any(f['park'] is park and abs(f['mi']-L)<.1*L and km((f['pt'].y,f['pt'].x),(p.y,p.x))<.15 for f in found.values()):why['round: the same ring twice']+=1;return
        found[k]={'park':park,'name':name,'mi':round(L,2),'ring':LineString(r).simplify(.00004).coords,'pt':ring.representative_point()}
    for (pk,name),l in by.items():
        r=rings([x[0] for x in l])
        if r:add(l[0][1],name,r)
    for e in rel:
        r=rings([[(p['lon'],p['lat']) for p in m['geometry']] for m in e.get('members',[]) if m.get('geometry')])
        if not r:continue
        mid=Polygon(r).representative_point();inside=[P[i] for i in tree.query(mid) if P[i]['g'].contains(mid)]
        if not inside:continue
        big=[p for p in inside if p['a']>=0.2];add(min(big or inside,key=lambda p:p['a']),e['tags']['name'],r)
    G={};R=[]
    for f in found.values():
        park=f['park'];g=park['g'];key=id(park)
        if key not in G:
            nps=[x for x in NPSG if g.contains(Point(x['lng'],x['lat'])) or x['n']==park['n']]
            loc=[x for x in LOCAL if g.contains(Point(x['lng'],x['lat']))]
            if loc:G[key]=None;why['park: already in the hand-made atlas']+=1
            elif nps and nps[0].get('own'):G[key]=None;why['park: keeps its own story']+=1
            elif nps:G[key]={'id':nps[0]['id'],'base':1}
            else:
                gid=slug(park['n'])+'-'+hashlib.md5(park['n'].encode()+str(round(g.centroid.x,2)).encode()).hexdigest()[:4]
                G[key]={'id':gid,'n':park['n'],'t':tier(park['n'],park['t']),'pts':[]}
        gr=G[key]
        if not gr:continue
        if 'pts' in gr:gr['pts'].append((f['pt'].y,f['pt'].x))
        if (gr['id'],f['name'].lower()) in BRN:continue
        R.append({'id':gr['id']+'.'+slug(f['name']),'g':gr['id'],'n':f['name'],'mi':f['mi'],'l':enc(f['ring']),'_p':[f['pt'].y,f['pt'].x]})
    # at most 10 Rounds a ground, the ones nearest a good walk's length first; ids unique
    byg=collections.defaultdict(list)
    for r in R:byg[r['g']].append(r)
    R=[];seen=set()
    for g,l in byg.items():
        l.sort(key=lambda r:abs(math.log(r['mi']/2)))
        for r in l[:10]:
            if r['id'] in seen:continue
            seen.add(r['id']);R.append(r)
    grounds=[]
    for gr in G.values():
        if not gr or 'pts' not in gr or gr['id'] not in byg:continue
        p=gr.pop('pts');gr['lat'],gr['lng']=round(sum(a for a,_ in p)/len(p),4),round(sum(b for _,b in p)/len(p),4);grounds.append(gr)
    json.dump({'grounds':grounds,'rounds':R,'why':why},open(out,'w'),separators=(',',':'),ensure_ascii=False)
    print(st,'parks',len(P),'grounds',len(grounds),'rounds',len(R),'joined to Park Service grounds',sum(1 for g in G.values() if g and g.get('base')),dict(why),flush=True)
def tile():
    H=[];[H.extend(json.load(open(f))['features']) for f in glob.glob('/home/claude/us/huc/*.json')]
    HP=[shape(f['geometry']) for f in H];HT=STRtree(HP)
    def h4(lat,lng):
        p=Point(lng,lat)
        for i in HT.query(p):
            if HP[i].contains(p):return H[i]['properties']['huc8'][:4]
    T=collections.defaultdict(lambda:{'grounds':[],'rounds':[],'water':[]});gid={};n=0
    for f in sorted(glob.glob(OUTST+'/*.json')):
        d=json.load(open(f))
        for g in d['grounds']:
            if g['id'] in gid:continue
            k=h4(g['lat'],g['lng'])
            if k and k[:2] in('19','20','21','22'):continue   # Alaska, Hawaii and the Caribbean keep their own story: no Order rite there
            if k:gid[g['id']]=k;T[k]['grounds'].append(g)
        for r in d['rounds']:
            k=gid.get(r['g']) or h4(*r['_p'])
            if not k or k[:2] in('19','20','21','22'):continue
            T[k]['rounds'].append(r);n+=1
    os.makedirs(APP+'/rounds',exist_ok=True);idx=[]
    for f in glob.glob(APP+'/rounds/*.json'):os.remove(f) if os.path.basename(f)!='index.json' else None
    for k,t in T.items():
        g=t['grounds']
        # the water between this tile's grounds: shortest crossings, none over 60 km
        E=sorted((km((a['lat'],a['lng']),(b['lat'],b['lng'])),i,j) for i,a in enumerate(g) for j,b in enumerate(g) if i<j);up=list(range(len(g)))
        def root(i):
            while up[i]!=i:up[i]=up[up[i]];i=up[i]
            return i
        for d,i,j in E:
            if d>60:break
            if root(i)!=root(j):up[root(i)]=root(j);t['water'].append([g[i]['id'],g[j]['id']])
        pts=[(x['lat'],x['lng']) for x in g]+[tuple(r['_p']) for r in t['rounds']]
        if not t['rounds']:continue
        for r in t['rounds']:r.pop('_p',None)
        lat=[p[0] for p in pts];lng=[p[1] for p in pts]
        idx.append([k,round(min(lng),3),round(min(lat),3),round(max(lng),3),round(max(lat),3)])
        json.dump(t,open(f'{APP}/rounds/{k}.json','w'),separators=(',',':'),ensure_ascii=False)
    json.dump(idx,open(APP+'/rounds/index.json','w'),separators=(',',':'))
    sz=sum(os.path.getsize(f) for f in glob.glob(APP+'/rounds/*.json'))
    print('tiles',len(idx),'grounds',len(gid),'rounds',n,'bytes',sz)
if __name__=='__main__':
    os.makedirs(OUTST,exist_ok=True)
    if sys.argv[1]=='tile':tile()
    else:
        for st in sys.argv[1].split(','):state(st)
