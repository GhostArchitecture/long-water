# Each seal must sit on, or a short walk from, a way a person may walk. One request a second, kept in a cache
import json,subprocess,time,os
LIM={'covered bridge':60,'bridge':45,'lock':150,'mill':150,'dam':200,'falls':250,'spring':250,'preserve':300,'park':250,'district':150}
C=json.load(open('snap_cache.json')) if os.path.exists('snap_cache.json') else {}
S=json.load(open('seal_candidates.json'))
for i,s in enumerate(S):
    if s['q'] in C: continue
    u=f"https://routing.openstreetmap.de/routed-foot/nearest/v1/foot/{s['lng']},{s['lat']}?number=1"
    r=subprocess.run(['curl','-s','-m','20','-A','Striddent-atlas/0.1 (one-off build, 1 req/s)',u],capture_output=True,text=True)
    try:
        w=json.loads(r.stdout)['waypoints'][0];C[s['q']]={'d':round(w['distance'],1),'at':[round(w['location'][1],5),round(w['location'][0],5)],'way':w.get('name','')}
    except Exception: C[s['q']]={'err':r.stdout[:80]}
    if i%25==0: json.dump(C,open('snap_cache.json','w')); print(i,len(C),flush=True)
    time.sleep(1.05)
json.dump(C,open('snap_cache.json','w'));print('done',len(C))
