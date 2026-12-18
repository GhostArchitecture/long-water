# Wikidata places near Spring Hope -> seal candidates, by the same rules as Ohio (tools/ohio/anchors.py), with NC's own record-only words
import json,re,collections,math,sys
sys.path.insert(0,'/home/claude/long-water/tools/ohio')
src=open('/home/claude/long-water/tools/ohio/anchors.py').read()
exec(src[src.index('KIND=['):src.index('rows=collections')])   # KIND, NOT, OWN exactly as Ohio has them
OWN+=r'|tuscarora|occaneechi|haliwa|saponi|lumbee|confedera|plantation|slave|lynch'
from shapely.geometry import shape,Point
rows=collections.defaultdict(lambda:{'cls':set()})
for b in json.load(open('nc_wd.json'))['results']['bindings']:
    r=rows[b['i']['value'].rsplit('/',1)[1]]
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
H=json.load(open('nc_huc8.json'))['features'];P=[shape(f['geometry']) for f in H]
out=[];why=collections.Counter()
for q,r in rows.items():
    if 'lat' not in r:continue
    cl=' | '.join(sorted(r['cls']));txt=(r['name']+' '+r['desc']).lower()
    if r.get('gone') or re.search(r'\b(former|demolished|destroyed|razed|removed|burned|collapsed|relocated)\b',r['desc'].lower()):why['gone or moved']+=1;continue
    if re.fullmatch(r'Q\d+',r['name']):why['no name']+=1;continue
    if re.search(r'\b(mound|earthworks?|indian|village site|reservation)\b',txt) or 'archaeological site' in cl:why['Indigenous ground']+=1;continue
    if re.search(NOT,cl) or re.search(r'\b(houses?|homes?|homestead|farms?|farmstead|plantation|church|cemetery|school|academy|apartments?|residences?|flats|hall of)\b',r['name'].lower()):why['excluded ground']+=1;continue
    if re.search(r'\b(agency|department|authority|organi[sz]ation|company|corporation|foundation|association|society)\b',r['desc'].lower()):why['organisation']+=1;continue
    kind=next(((k,w) for pat,k,w in KIND if any(re.search(pat,c) for c in r['cls'])),None)
    if not kind:why['no playable kind']+=1;continue
    k,w=kind
    if k in('dam','district','building') and re.search(r'\b(state park|nature preserve|state forest|nature reserve|game land)\b',r['desc'].lower()):k,w='preserve',2
    if k=='dam' and 'art' not in r:why['unsung dam']+=1;continue
    if k=='park' and not('art' in r or 'nrhp' in r):w=0.5
    pt=Point(r['lng'],r['lat']);hu=[H[i]['properties'] for i in range(len(P)) if P[i].contains(pt)]
    s=w+(2 if 'art' in r else 0)+(1.5 if 'nrhp' in r else 0)+(0.5 if 'year' in r else 0)
    out.append({'q':q,'n':r['name'],'d':r['desc'],'kind':k,'lat':round(r['lat'],5),'lng':round(r['lng'],5),'reach':hu[0]['huc8'] if hu else None,'reachName':hu[0]['name'] if hu else None,'year':r.get('year'),'nrhp':r.get('nrhp'),'art':r.get('art'),'own':bool(re.search(OWN,txt)),'score':s,'cls':cl})
print('kept',len(out),'| dropped',dict(why))
def m(a,b):return math.hypot((a['lat']-b['lat'])*111.2,(a['lng']-b['lng'])*111.2*math.cos(math.radians(a['lat'])))*1000
out.sort(key=lambda o:-o['score']);seals=[];grid=collections.defaultdict(list)
for o in out:
    if not o['reach'] or o['score']<2.5 or not(o['d'] or o['art'] or o['nrhp']):continue
    gk=(int(o['lat']/.01),int(o['lng']/.01))
    if any(m(o,s)<800 for dx in(-1,0,1) for dy in(-1,0,1) for s in grid[(gk[0]+dx,gk[1]+dy)]):continue
    seals.append(o);grid[gk].append(o)
json.dump(out,open('nc_anchors.json','w'));json.dump(seals,open('nc_seal_candidates.json','w'))
print('seals',len(seals),collections.Counter(o['reachName'] for o in seals).most_common())
for o in seals:print(f"  {o['score']:.1f} {o['kind']:9} {o['n'][:44]:44} | {o['d'][:50]:50} | {o['reachName']} {o['year'] or ''} {'OWN' if o['own'] else ''}")
