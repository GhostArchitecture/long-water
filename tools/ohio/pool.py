# The errand pool: every public place in the testbed Reaches that an errand leg may stand at, with its role.
# Roles: water, crossing, town, ground. Each place is snapped to the walking network (cached, 1 request a second).
import json,re,subprocess,time,os,sys
REACHES=('05080001','05080002','05090202')
LIM={'covered bridge':60,'bridge':45,'lock':150,'mill':150,'dam':2000,'falls':250,'spring':250,'preserve':2000,'park':2000,'district':150}
# Places where a stranger lingering would be unwelcome, or that are not open ground
SKIP=re.compile(r'playground|tot lot|splash|pool\b|golf|country club|cemetery|memorial|veterans|school|academy|church|hospital|prison|jail|correctional|amusement|meeting ?house|monthly meeting|friends meeting|mansion|manor|residence|cottage|villa\b|homestead|farms?\b|houses?\b|homes?\b|apartments?|flats\b',re.I)
WET=re.compile(r'\b(lakes?|river\w*|creek|run|falls|springs?|gorge|island|canal|locks?|landing|reservoir|wetlands?|fen|bog|pond|water\w*|dam|mill\w*|bend)\b',re.I)
def role(a):
    k=a['kind']
    if k in('covered bridge','bridge'):return 'crossing'
    if k in('lock','dam','falls','spring','mill'):return 'water'
    if k in('park','preserve'):return 'water' if WET.search(a['n']) else 'ground'
    return 'town'
A=json.load(open('anchors.json'));C=json.load(open('snap_cache.json'))
P=[a for a in A if a.get('reach') in REACHES and not a.get('own') and not SKIP.search(a['n'])]
todo=[a for a in P if a['q'] not in C]
print(len(P),'places,',len(todo),'to snap',flush=True)
for i,a in enumerate(todo):
    u=f"https://routing.openstreetmap.de/routed-foot/nearest/v1/foot/{a['lng']},{a['lat']}?number=1"
    r=subprocess.run(['curl','-s','-m','20','-A','Striddent-atlas/0.1 (one-off build, 1 req/s)',u],capture_output=True,text=True)
    try:
        w=json.loads(r.stdout)['waypoints'][0];C[a['q']]={'d':round(w['distance'],1),'at':[round(w['location'][1],5),round(w['location'][0],5)],'way':w.get('name','')}
    except Exception:C[a['q']]={'err':r.stdout[:80]}
    if i%25==0:json.dump(C,open('snap_cache.json','w'));print(i,flush=True)
    time.sleep(1.05)
json.dump(C,open('snap_cache.json','w'))
out=[];cut=[]
for a in P:
    s=C.get(a['q'],{})
    if 'd' not in s or s['d']>LIM.get(a['kind'],80):cut.append((a['n'],s.get('d')));continue
    out.append({'q':a['q'],'n':a['n'],'kind':a['kind'],'role':role(a),'reach':a['reach'],'lat':s['at'][0],'lng':s['at'][1],'walk_m':s['d']})
json.dump(out,open('pool_miami.json','w'),indent=0)
from collections import Counter
print('pool',len(out),Counter(x['role'] for x in out),'cut',len(cut))
for n,d in cut:print('  cut',n,d)
