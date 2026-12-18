import json,subprocess,time,os
C=json.load(open('pack_snap.json')) if os.path.exists('pack_snap.json') else {}
for i,s in enumerate(json.load(open('pack_candidates.json'))):
    if s['q'] in C:continue
    u=f"https://routing.openstreetmap.de/routed-foot/nearest/v1/foot/{s['lng']},{s['lat']}?number=1"
    r=subprocess.run(['curl','-s','-m','20','-A','Striddent-atlas/0.1 (one-off build, 1 req/s)',u],capture_output=True,text=True)
    try:w=json.loads(r.stdout)['waypoints'][0];C[s['q']]={'d':round(w['distance'],1),'at':[round(w['location'][1],5),round(w['location'][0],5)],'way':w.get('name','')}
    except Exception:C[s['q']]={'err':r.stdout[:80]}
    time.sleep(1.05)
json.dump(C,open('pack_snap.json','w'));print('snapped',len(C))
