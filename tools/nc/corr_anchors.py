# Seal candidates for the pack: the Spring Hope circle plus the drive from West Virginia on (Ohio is already in the game)
import json,re,collections,math,sys
src=open('/home/claude/long-water/tools/ohio/anchors.py').read()
exec(src[src.index('KIND=['):src.index('rows=collections')])
OWN+=r'|tuscarora|occaneechi|haliwa|saponi|cherokee|shawnee|lumbee|confedera|plantation|slave|lynch|battle'
from shapely.geometry import shape,Point,LineString
from shapely.ops import nearest_points
c=json.load(open('route_full.json'))['routes'][0]['geometry']['coordinates'];RT=LineString(c).simplify(.002)
H=[f for f in json.load(open('corr_huc8.json'))['features']+json.load(open('nc_huc8.json'))['features']]
HP=[(f['properties'],shape(f['geometry'])) for f in H]
SKIP=lambda h:h.startswith('0509') or h.startswith('0506') or h in('05030202','05080002','05080001')
rows=collections.defaultdict(lambda:{'cls':set()})
for fn in('corr_wd.json','nc_wd.json'):
    for b in json.load(open(fn))['results']['bindings']:
        r=rows[b['i']['value'].rsplit('/',1)[1]]
        r['name']=b['iLabel']['value'];r['desc']=b.get('iDescription',{}).get('value','');r['cls'].add(b['clsLabel']['value'].lower());r.setdefault('src',set()).add(fn)
        m=re.search(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)',b['coord']['value'])
        if not m:continue
        r['lng'],r['lat']=float(m[1]),float(m[2])
        if 'nrhp' in b:r['nrhp']=b['nrhp']['value']
        if 'gone' in b:r['gone']=1
        if 'year' in b:
            try:r['year']=min(int(b['year']['value']),r.get('year',9999))
            except ValueError:pass
        if 'art' in b:r['art']=b['art']['value']
def km(a,b):return math.hypot((a[1]-b[1])*111.2,(a[0]-b[0])*111.2*math.cos(math.radians(a[1])))
SH=(-78.112,35.945)
out=[];why=collections.Counter()
for q,r in rows.items():
    if 'lat' not in r:continue
    p=Point(r['lng'],r['lat'])
    near_route=km(nearest_points(RT,p)[0].coords[0],(r['lng'],r['lat']))<=6
    if not(near_route or km(SH,(r['lng'],r['lat']))<=36):why['off the road']+=1;continue
    cl=' | '.join(sorted(r['cls']));txt=(r['name']+' '+r['desc']).lower()
    if r.get('gone') or re.search(r'\b(former|demolished|destroyed|razed|removed|burned|collapsed|relocated|proposed|future|planned)\b',r['desc'].lower()):why['gone, moved or not built']+=1;continue
    if re.fullmatch(r'Q\d+',r['name']):why['no name']+=1;continue
    if re.search(r'\b(mound|earthworks?|indian|village site|reservation|petroglyph)\b',txt) or 'archaeological site' in cl:why['Indigenous ground']+=1;continue
    if re.search(NOT,cl) or re.search(r'\b(houses?|homes?|homestead|farms?|farmstead|plantation|church|cemetery|school|academy|apartments?|residences?|flats|hall of|mansion|cottage|cabin)\b',r['name'].lower()) or re.search(r'\b(historic (house|home)|house in|home in|residence)\b',r['desc'].lower()):why['excluded ground']+=1;continue
    if re.search(r'\b(agency|department|authority|organi[sz]ation|company|corporation|foundation|association|society|business|brand|manufacturer|facility|plant)\b',r['desc'].lower()):why['organisation or works']+=1;continue
    kind=next(((k,w) for pat,k,w in KIND if any(re.search(pat,c) for c in r['cls'])),None)
    if not kind:why['no playable kind']+=1;continue
    k,w=kind
    if k in('dam','district','building') and re.search(r'\b(state park|nature preserve|state forest|nature reserve|game land|national river)\b',r['desc'].lower()):k,w='preserve',2
    if k=='dam' and 'art' not in r:why['unsung dam']+=1;continue
    if k=='park' and not('art' in r or 'nrhp' in r):w=0.5
    hu=[pr for pr,g in HP if g.contains(p)]
    if not hu or SKIP(hu[0]['huc8']):why['Ohio, already in the game, or no basin']+=1;continue
    s=w+(2 if 'art' in r else 0)+(1.5 if 'nrhp' in r else 0)+(0.5 if 'year' in r else 0)
    out.append({'q':q,'n':r['name'],'d':r['desc'],'kind':k,'lat':round(r['lat'],5),'lng':round(r['lng'],5),'reach':hu[0]['huc8'],'reachName':hu[0]['name'],'year':r.get('year'),'nrhp':r.get('nrhp'),'art':r.get('art'),'own':bool(re.search(OWN,txt)),'score':s,'cls':cl})
print('kept',len(out),'| dropped',dict(why))
def m(a,b):return km((a['lng'],a['lat']),(b['lng'],b['lat']))*1000
out.sort(key=lambda o:-o['score']);seals=[];grid=collections.defaultdict(list)
for o in out:
    if o['score']<2.5 or not(o['d'] or o['art'] or o['nrhp']):continue
    gk=(int(o['lat']/.01),int(o['lng']/.01))
    if any(m(o,s)<800 for dx in(-1,0,1) for dy in(-1,0,1) for s in grid[(gk[0]+dx,gk[1]+dy)]):continue
    seals.append(o);grid[gk].append(o)
json.dump(seals,open('pack_candidates.json','w'))
print('seals',len(seals),'own',sum(o['own'] for o in seals));print(collections.Counter(o['reachName'] for o in seals).most_common())
print(collections.Counter(o['kind'] for o in seals).most_common())
