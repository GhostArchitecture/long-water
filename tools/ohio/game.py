# Writes reaches.json for the game: the three Miami Reaches with outline, canal, lore, seals and relics.
# Rule 12: a generated seal yields to hand-written lore within 1 km (the game's own STOPS).
import json,subprocess,math,sys
from shapely.geometry import shape
sys.argv=[sys.argv[0]];import sheet  # reuse the sheet's seal preparation (snap, edge rule, motif binding)
from gen import reach_name
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/blueblaze/app/reaches.json'
MIAMI=['05080001','05080002','05090202']
# Rule 6 and the pilgrimage ruling (18 Dec): Indigenous ground is never a seal. It may only be a hand-picked pilgrimage
BLOCK={'Q5470727':'Fort Ancient','Q2493254':'Indian Mound Reserve'}
STOPS=json.loads(subprocess.run(['node','-e',"const h=require('fs').readFileSync('/home/claude/blueblaze/app/index.html','utf8');const S=eval(h.match(/const STOPS=(\\[[\\s\\S]*?\\]);\\n/)[1]);console.log(JSON.stringify(S.map(s=>[s.id,s.lat,s.lng,s.name])))"],capture_output=True,text=True).stdout)
AT=json.load(open('/home/claude/blueblaze/app/atlas.json'))
GL=json.loads(subprocess.run(['node','-e',"const h=require('fs').readFileSync('/home/claude/blueblaze/app/index.html','utf8');const s=h.indexOf('const GLORE=');const e=h.indexOf('};',s);console.log(JSON.stringify(Object.keys(eval('('+h.slice(s+12,e+1)+')'))))"],capture_output=True,text=True).stdout)
STOPS+=[[g['id'],g['lat'],g['lng'],g['n']+' (written ground lore)'] for g in AT['grounds'] if g['id'] in GL]
def d(a,b):return 6371000*math.hypot(math.radians(b[1]-a[1])*math.cos(math.radians(a[0])),math.radians(b[0]-a[0]))
L=json.load(open('reach_lore.json'));R=json.load(open('relics.json'));CAN=json.load(open('canal_reaches.json'))
out={'v':1,'note':'Seals: Wikidata (CC0), myth hand-written. Reaches: USGS WBD (public domain). Walk points: OpenStreetMap via FOSSGIS (ODbL).','reaches':[],'seals':[],'relics':[]}
yield_=[]
for r in MIAMI:
    g=shape(sheet.H[r]['geometry']);g=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g;g=g.simplify(.004)
    out['reaches'].append({'id':r,'name':reach_name(sheet.names[r]) if hasattr(sheet,'names') else reach_name(sheet.H[r]['properties']['name']),
        'outline':[[round(x,4),round(y,4)] for x,y in g.exterior.coords],
        'canal':[f"{k}: {', '.join(v['towns'])}" for k,v in CAN.get(r,{}).items()],
        'facts':L[r]['facts'],'myth':L[r]['myth']})
    for s in sheet.by.get(r,[]):
        if s['q'] in BLOCK:continue
        w=s['walk'];near=[t for t in STOPS if d(w,(t[1],t[2]))<(2000 if 'ground lore' in t[3] else 1000)]  # grounds are areas: their point is the middle
        if near:yield_.append((s['n'],near[0][3]));continue
        out['seals'].append({'id':'w-'+s['q'],'reach':r,'name':s['n'],'sort':s['kind'],'lat':w[0],'lng':w[1],
            'myth':s.get('myth'),'fact':s['record'],'src':s.get('art') or 'https://www.wikidata.org/wiki/'+s['q']})
for x in R:
    out['relics'].append({'id':x['id'],'reach':x['reach'],'name':x['name'],'place':x['place'],'lat':x['at'][0],'lng':x['at'][1],'r':x['radius'],'fact':x['detail'],'src':x['source'],'myth':x['myth']})
# every basin touching Ohio, for The Divide and for naming the Reach you stand in; and the place pool for carry work
from shapely.geometry import box
OH=box(-84.83,38.40,-80.51,41.98);out['basins']=[]
for r,f in sheet.H.items():
    g=shape(f['geometry'])
    if not g.intersects(OH):continue
    g=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g;g=g.simplify(.012)
    out['basins'].append({'id':r,'name':reach_name(f['properties']['name']),'c':[round(v,3) for v in g.representative_point().coords[0]],'o':[[round(x,3),round(y,3)] for x,y in g.exterior.coords]})
out['places']=[[p['q'],p['n'],p['role'],p['lat'],p['lng']] for p in json.load(open('pool_miami.json'))]
json.dump(out,open(OUT,'w'),separators=(',',':'))
print('reaches',len(out['reaches']),'seals',len(out['seals']),'with myth',sum(1 for s in out['seals'] if s['myth']),'relics',len(out['relics']),'yielded',len(yield_))
for a,b in yield_:print('  yields:',a,'->',b)
