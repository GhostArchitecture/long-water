# Adds the drive and the Spring Hope circle to reaches.json and atlas.json, beside Ohio. Same rules as Ohio (tools/ohio/sheet.py, game.py)
import json,sys,collections,math,re
sys.path.insert(0,'/home/claude/long-water/tools/ohio')
from gen import assign,reach_name
from shapely.geometry import shape,LineString,Polygon
APP='/home/claude/blueblaze/app/'
LIM={'covered bridge':60,'bridge':45,'lock':150,'mill':150,'dam':200,'falls':250,'spring':250,'preserve':300,'park':250,'district':150}
BLOCK={'The Meadows':'a plantation house','Kenansville Historic District':'coordinates far from the place','Sunnyside':'a house'}
S=json.load(open('pack_candidates.json'));C=json.load(open('pack_snap.json'));L=json.load(open('lore_nc.json'))
BLOCKQ={'Q7074339':'a house','Q5328518':'a college building','Q5366281':'a house','Q5056714':'a house','Q5210832':'a house','Q6309868':'a college building','Q106522212':'a military works','Q6129120':'a college library','Q4906492':'hunting ground','Q7205340':'hunting ground','Q134088911':'a service, not a place'}
NOMYTH={'Q123150328':'the grounds of a former psychiatric hospital: record only'}
cut=collections.Counter();ok=[]
for s in S:
    if s['n'] in BLOCK:cut['blocked: '+BLOCK[s['n']]]+=1;continue
    if s['q'] in BLOCKQ:cut['blocked: '+BLOCKQ[s['q']]]+=1;continue
    if re.search(r'\b(college|campus|university)\b',s['n'].lower()) and s['kind']=='district':cut['blocked: a campus']+=1;continue
    if s['q'] in NOMYTH:s['own']=True
    c=C.get(s['q']);lim=LIM.get(s['kind'],80);area=s['kind'] in('dam','preserve','park')
    if not c or not c.get('at'):cut['no walk point']+=1;continue
    if c['d']>(2000 if area else lim):cut['too far from a walkable way']+=1;continue
    s['walk']=c['at'];ok.append(s)
G=assign(ok);print('seals',len(G),'with myth',sum(1 for s in G if s.get('myth')),'cut',dict(cut))
H={f['properties']['huc8']:f for f in json.load(open('corr_huc8.json'))['features']+json.load(open('nc_huc8.json'))['features']}
RX=json.load(open(APP+'reaches.json'));have={r['id'] for r in RX['reaches']};bas={b['id'] for b in RX['basins']}
def ring(h,tol):
    g=shape(H[h]['geometry']);g=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g;return g.simplify(tol)
new=sorted({s['reach'] for s in G}|{'03020101'})
for r in new:
    if r in have:continue
    g=ring(r,.004);lo=L['reach'].get(r,{})
    RX['reaches'].append({'id':r,'name':reach_name(H[r]['properties']['name']),'outline':[[round(x,4),round(y,4)] for x,y in g.exterior.coords],'canal':[],'facts':lo.get('facts',[]),'myth':lo.get('myth','')})
for s in G:
    RX['seals'].append({'id':'w-'+s['q'],'reach':s['reach'],'name':s['n'],'sort':s['kind'],'lat':s['walk'][0],'lng':s['walk'][1],'myth':s.get('myth'),'fact':s['record'],'src':s.get('art') or 'https://www.wikidata.org/wiki/'+s['q']})
for x in L['relics']:
    RX['relics'].append({'id':x['id'],'reach':x['reach'],'name':x['name'],'place':x['place'],'lat':x['at'][0],'lng':x['at'][1],'r':x['radius'],'fact':x['detail'],'src':x['source'],'myth':x['myth']})
for h in H:
    if h in bas:continue
    g=ring(h,.012);RX['basins'].append({'id':h,'name':reach_name(H[h]['properties']['name']),'c':[round(v,3) for v in g.representative_point().coords[0]],'o':[[round(x,3),round(y,3)] for x,y in g.exterior.coords]})
RX['note']='Seals: Wikidata (CC0), myth hand-written. Reaches: USGS WBD (public domain). Walk points and trails: OpenStreetMap (ODbL).'
ids=collections.Counter(s['id'] for s in RX['seals']);assert max(ids.values())==1
json.dump(RX,open(APP+'reaches.json','w'),separators=(',',':'))
print('reaches',len(RX['reaches']),'seals',len(RX['seals']),'relics',len(RX['relics']),'basins',len(RX['basins']))
print(collections.Counter(reach_name(H[s['reach']]['properties']['name']) for s in G).most_common())
json.dump(G,open('pack_seals.json','w'))
# ---- Rounds near Spring Hope
src=open('/home/claude/long-water/tools/atlas/build.py').read();exec(src[src.index('def enc('):src.index('# ---- what is left out')])
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
A=json.load(open(APP+'atlas.json'));gids={g['id'] for g in A['grounds']}
KEEP={('Medoc Mountain State Park','Pine Loop Trail'),('Medoc Mountain State Park','Fishing Creek Loop'),('Medoc Mountain State Park','Summit Loop Trail'),('Medoc Mountain State Park','Dam Site Loop Trail'),('Medoc Mountain State Park','Bluff Loop Trail'),
      ('Bailey and Sarah Williamson Nature Preserve','Two Pond Loop'),('Zebulon Community Park','Walking Track'),('Main Street Park','Trail A')}
GG={}
for o in json.load(open('loops/sw_loops.json')):
    if (o['park'],o['name']) not in KEEP:continue
    tier='state' if 'State Park' in o['park'] else 'metro';gid=slug(o['park'])
    if gid in gids:gid+='-nc'
    ring_=LineString(o['ring']).simplify(.00005);P=Polygon(o['ring']).representative_point()
    g=GG.setdefault(gid,{'id':gid,'n':o['park'],'t':tier,'pts':[]});g['pts'].append((P.y,P.x))
    A['rounds'].append({'id':gid+'.'+slug(o['name']),'g':gid,'n':o['name'],'mi':o['mi'],'l':enc(ring_.coords)})
for g in GG.values():
    p=g.pop('pts');g['lat'],g['lng']=round(sum(a for a,_ in p)/len(p),4),round(sum(b for _,b in p)/len(p),4);A['grounds'].append(g)
def km(a,b):
    p=math.radians;x=math.sin(p(b[0]-a[0])/2)**2+math.cos(p(a[0]))*math.cos(p(b[0]))*math.sin(p(b[1]-a[1])/2)**2;return 12742*math.asin(min(1,math.sqrt(x)))
g=A['grounds'];E=sorted((km((a['lat'],a['lng']),(b['lat'],b['lng'])),i,j) for i,a in enumerate(g) for j,b in enumerate(g) if i<j);up=list(range(len(g)))
def root(i):
    while up[i]!=i:up[i]=up[up[i]];i=up[i]
    return i
W=[]
for d,i,j in E:
    if d>700:break
    if root(i)!=root(j):up[root(i)]=root(j);W.append([i,j])
A['water']=W;json.dump(A,open(APP+'atlas.json','w'),separators=(',',':'),ensure_ascii=False)
print('grounds +',len(GG),'rounds now',len(A['rounds']),'water',len(W))
