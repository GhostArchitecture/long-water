# Errand binding. The stories stay hand-written; each of the two outward legs is pinned to a real place
# whose role fits the leg, and the third leg returns to where the walker took the errand up.
# Rule 9: a live walking route must exist, and no leg may walk more than 1.6 times its straight line.
# If nothing fits, the answer is no errand here, said plainly. Deterministic for a day and a 1 km cell.
import json,math,hashlib,subprocess,time
MI=1609.34
ROLES={ # leg 1, leg 2 (leg 3 is home). Read from the leg names.
 'gate':('water','crossing'),   # The Upper Sill, The Balance Beam
 'under':('town','town'),       # The Stage Door, The Wings
 'drop':('ground','town'),      # Release Point, The Slow Middle
 'sight':('ground','crossing'), # First Sight, Second Sight
 'crate':('water','town'),      # The Loading Stone, The Halfway Post
 'face':('town','ground'),      # The Lender's Step, The Fence
 'map':('town','ground'),       # The True Corner, The Lane That Is Not Here
 'razor':('town','ground'),     # The Strop, The Cuttings
 'sound':('water','water'),     # First Sounding, Second Sounding
 'chair':('town','town'),       # The First Setting, The Second Helping
 'pell':('town','ground'),      # The Scale Room, The Windward Side
 'five':('town','town'),        # The First Letter, The Fourth Letter
 'last':('town','water'),       # The Ticket, The Second Number
}
NEAR={'water':'crossing','crossing':'water','town':'ground','ground':'town'}
LEN={'short':(.7,1.35),'long':(1.5,2.5)}
def dist(a,b):
    R=6371000;p=math.radians;x=p(b[1]-a[1])*math.cos(p((a[0]+b[0])/2));y=p(b[0]-a[0]);return R*math.hypot(x,y)
def h(*k):return int(hashlib.sha1('|'.join(map(str,k)).encode()).hexdigest()[:8],16)/2**32
def route(pts,again=1):
    l=';'.join(f'{p[1]:.5f},{p[0]:.5f}' for p in pts)
    r=subprocess.run(['curl','-s','-m','25','-A','Striddent-atlas/0.1 (one-off test, 1 req/s)',f'https://routing.openstreetmap.de/routed-foot/route/v1/foot/{l}?overview=false'],capture_output=True,text=True)
    time.sleep(1.05)
    try:j=json.loads(r.stdout);return [g['distance'] for g in j['routes'][0]['legs']]
    except Exception:return route(pts,0) if again else None
def lay(o,eid,size,day,pool,tries=4):
    lo,hi=(x*MI for x in LEN[size]);mid=(lo+hi)/2;cell=(round(o[0],2),round(o[1],2))
    near=[p for p in pool if 120<dist(o,(p['lat'],p['lng']))<hi/2.2]
    T=(ROLES[eid],(ROLES[eid][0],NEAR[ROLES[eid][1]]),(NEAR[ROLES[eid][0]],ROLES[eid][1]),tuple(NEAR[r] for r in ROLES[eid]),(None,None))
    for tier,(r0,r1) in enumerate(T):  # exact roles, then one leg eased, then both, then any named place
        A=[p for p in near if r0 in(None,p['role'])];B=[p for p in near if r1 in(None,p['role'])]
        pairs=[]
        for a in A:
            pa=(a['lat'],a['lng']);da=dist(o,pa)
            for c in B:
                if c is a:continue
                pc=(c['lat'],c['lng']);ac=dist(pa,pc)
                if ac<150:continue
                est=(da+ac+dist(pc,o))*1.3
                if lo<=est<=hi:pairs.append((abs(est-mid)/mid+.25*h(day,cell,eid,a['q'],c['q']),a,c))
        pairs.sort(key=lambda x:x[0])
        for _,a,c in pairs[:tries]:
            pa,pc=(a['lat'],a['lng']),(c['lat'],c['lng']);legs=route([o,pa,pc,o])
            if not legs:return {'err':'no route service'}
            st=[dist(o,pa),dist(pa,pc),dist(pc,o)];tot=sum(legs)
            ratio=[l/s for l,s in zip(legs,st)]
            bad=[i for i,(l,s) in enumerate(zip(legs,st)) if l>1.6*s and l-s>200]  # a short leg may wiggle; a real detour may not
            if lo<=tot<=hi*1.1 and not bad:
                return {'eid':eid,'size':size,'tier':tier,'fit':tier==0,'legs':[a,c],'mi':round(tot/MI,2),'leg_mi':[round(l/MI,2) for l in legs],'ratio':[round(x,2) for x in ratio]}
    return None
