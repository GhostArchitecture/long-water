# Wikidata places -> playable anchors. Every exclusion is a rule, not a judgment made item by item
import json,re,collections,math
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
KIND=[ # (class words, kind, weight). First match wins, so the most specific kinds come first
 (r'covered bridge',          'covered bridge',4),
 (r'aqueduct|suspension bridge|footbridge|road bridge|^bridge$|truss bridge|arch bridge|railroad bridge|viaduct', 'bridge',3),
 (r'canal lock|^lock$', 'lock',4),
 (r'waterfall',               'falls',4),
 (r'^spring$',                'spring',3),
 (r'nature reserve|protected area|national park|state park|state forest', 'preserve',2),
 (r'^park$|urban park',       'park',1),
 (r'lighthouse',              'lighthouse',3),
 (r'courthouse',              'courthouse',3),
 (r'city hall|rathaus|town hall|municipal building', 'hall',2),
 (r'railway station|train station|depot', 'station',2),
 (r'mill|gristmill|watermill','mill',3),
 (r'commercial district|historic district|neighborhood', 'district',2),
 (r'^dam$|^reservoir$',       'dam',1),
 (r'theatre building|theater building|movie theater|opera house', 'theater',2),
 (r'museum',                  'museum',1),
 (r'library',                 'library',2),
 (r'^tower$|water tower',     'tower',2),
 (r'^gate$',                  'gate',2),
 (r'commercial building|bank building|office building|^building$|historic building|factory|building complex|market', 'building',1),
]
NOT=r'house|home|residence|farm|church|chapel|cathedral|synagogue|mosque|temple|cemetery|burial|grave|school|college|university|prison|jail|archaeolog|mound|earthwork|clubhouse|apartment|hotel|hospital|asylum|village|cape|show cave|cave|fraternal|lodge|military|armory|arsenal|tavern|^inn$|parsonage|rectory|convent|monastery|orphan|sanatorium|funeral|mausoleum'
OWN=r'memorial|monument|battle|massacre|fort |fort$|veterans|underground railroad|soldiers|sailors|cemetery|tomb|mound|earthwork|indian|shawnee|miami tribe|wyandot|delaware|lenape|adena|hopewell|fort ancient|serpent|grave|slave|lynch|riot|shooting|disaster|explosion|flood memorial'
rows=collections.defaultdict(lambda:{'cls':set()})
for k in('nrhp','nature','built'):
    for b in json.load(open(f'wd_{k}.json'))['results']['bindings']:
        r=rows[b['i']['value'].rsplit('/',1)[1]]
        r['name']=b['iLabel']['value'];r['desc']=b.get('iDescription',{}).get('value','');r['cls'].add(b['clsLabel']['value'].lower())
        m=re.search(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)',b['coord']['value'])
        if not m: continue
        r['lng'],r['lat']=float(m[1]),float(m[2])
        if 'nrhp' in b:r['nrhp']=b['nrhp']['value']
        if 'year' in b:
            try:r['year']=min(int(b['year']['value']),r.get('year',9999))
            except ValueError:pass
        if 'art' in b:r['art']=b['art']['value']
H=json.load(open('huc4.json'))['features'];P=[shape(f['geometry']) for f in H];T=STRtree(P)
GONE=set(json.load(open('gone.json')));out=[];why=collections.Counter()
for q,r in rows.items():
    if 'lat' not in r: continue
    cl=' | '.join(sorted(r['cls']));txt=(r['name']+' '+r['desc']).lower()
    if q in GONE or re.search(r'\b(former|demolished|destroyed|razed|removed|burned|collapsed|relocated)\b',r['desc'].lower()):why['gone or moved']+=1;continue
    if re.fullmatch(r'Q\d+',r['name']):why['no name']+=1;continue
    if re.search(r'\b(mound|earthworks?|fort ancient|adena|hopewell culture|serpent mound|indian mound|village site)\b',txt) or 'archaeological site' in cl:why['Indigenous ground: pilgrimage only']+=1;continue
    if re.search(NOT,cl) or re.search(r'\b(houses?|homes?|homestead|farms?|farmstead|church|cemetery|school|apartments?|residences?|flats)\b',r['name'].lower()):why['excluded ground']+=1;continue
    if re.search(r'\b(park district|agency|department|authority|organi[sz]ation|company|corporation|foundation|association|society)\b',r['desc'].lower()):why['an organisation, not a place']+=1;continue
    kind=next(((k,w) for pat,k,w in KIND if any(re.search(pat,c) for c in r['cls'])),None)
    if not kind:why['no playable kind']+=1;continue
    k,w=kind
    if k in('dam','district','building') and re.search(r'\b(state park|metro ?park|nature preserve|state forest|nature reserve)\b',r['desc'].lower()):k,w='preserve',2   # the description knows better than a stray category
    if k=='dam' and 'art' not in r:why['unsung dam (often private)']+=1;continue
    if k=='park' and not('art' in r or 'nrhp' in r):w=0.5
    pt=Point(r['lng'],r['lat']);hu=[H[i]['properties'] for i in T.query(pt) if P[i].contains(pt)]
    s=w+(2 if 'art' in r else 0)+(1.5 if 'nrhp' in r else 0)+(0.5 if 'year' in r else 0)
    out.append({'q':q,'n':r['name'],'d':r['desc'],'kind':k,'lat':round(r['lat'],5),'lng':round(r['lng'],5),'reach':hu[0]['huc8'] if hu else None,'reachName':hu[0]['name'] if hu else None,'year':r.get('year'),'nrhp':r.get('nrhp'),'art':r.get('art'),'own':bool(re.search(OWN,txt)),'score':s})
print('kept',len(out),'| dropped',dict(why));c=collections.Counter(o['kind'] for o in out);print(c.most_common())
print('own (record only, no myth):',sum(o['own'] for o in out),'| no reach:',sum(not o['reach'] for o in out))
# Seals: greedy by score, none within 800 m of a stronger one
def m(a,b):return math.hypot((a['lat']-b['lat'])*111.2,(a['lng']-b['lng'])*111.2*math.cos(math.radians(a['lat'])))*1000
out.sort(key=lambda o:-o['score']);seals=[];grid=collections.defaultdict(list)
for o in out:
    if not o['reach']:continue
    if o['score']<2.5 or not (o['d'] or o['art'] or o['nrhp']):continue   # a seal needs something on record
    gk=(int(o['lat']/.01),int(o['lng']/.01))
    if any(m(o,s)<800 for dx in(-1,0,1) for dy in(-1,0,1) for s in grid[(gk[0]+dx,gk[1]+dy)]):continue
    seals.append(o);grid[gk].append(o)
json.dump(out,open('anchors.json','w'));json.dump(seals,open('seal_candidates.json','w'))
print('seal candidates',len(seals),collections.Counter(o['kind'] for o in seals).most_common())
rc=collections.Counter(o['reachName'] for o in seals);print('by reach',rc.most_common(50))
for o in seals[:12]:print('  ',o['score'],o['kind'],'|',o['n'],'|',o['d'][:60],'|',o['reachName'],o['year'])
