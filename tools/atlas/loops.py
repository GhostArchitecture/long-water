# Real closed loops: same-named foot trails that join into a ring, or a hiking relation that does
import json,glob,math,re,collections
from shapely.geometry import LineString,Polygon,Point,MultiLineString,MultiPolygon
from shapely.ops import linemerge,polygonize,unary_union
from shapely.strtree import STRtree
def E(*fs):
    out={}
    for f in fs:
        for e in json.load(open(f))['elements']: out[e['type'][0]+str(e['id'])]=e
    return out
def length(c):
    s=0
    for (a,b),(x,y) in zip(c,c[1:]): s+=math.hypot((x-a)*math.cos(math.radians((b+y)/2))*111320,(y-b)*110950)
    return s
def poly(e):
    if e['type']=='way':
        g=[(p['lon'],p['lat']) for p in e['geometry']]
        return Polygon(g).buffer(0) if len(g)>3 else None
    ls=[LineString([(p['lon'],p['lat']) for p in m['geometry']]) for m in e['members'] if m.get('role')!='inner' and len(m.get('geometry',[]))>1]
    ps=list(polygonize(linemerge(ls) if len(ls)>1 else ls)); return unary_union(ps).buffer(0) if ps else None
def ok(t):
    if t.get('access') in('private','no','customers','permit') or t.get('foot') in('no','private') or t.get('informal')=='yes': return False
    if t.get('abandoned')or t.get('disused') or t.get('highway') in('proposed','construction'): return False
    if re.search(r'\b(mtb|mountain bike|bridle|horse|equestrian|singletrack|pump track|disc golf|golf)\b',t.get('name',''),re.I) or t.get('mtb:scale') and t.get('foot') not in('yes','designated'): return False
    return True
def rings(ways):
    """longest simple ring made of these ways"""
    ls=[LineString(w) for w in ways if len(w)>1]
    if not ls: return None
    u=unary_union(ls); ps=list(polygonize(u if u.geom_type!='LineString' else [u]))
    if not ps: return None
    whole=unary_union(ps); hull=max(whole.geoms,key=lambda g:g.area) if whole.geom_type=='MultiPolygon' else whole
    best=list(hull.exterior.coords); return best if length(best)>300 else None
if __name__=='__main__':
    P=[]
    for e in E(*glob.glob('parks_*.json')).values():
        try: g=poly(e)
        except Exception: g=None
        if g is not None and not g.is_empty: P.append((e['tags']['name'],e['tags'],g))
    print('parks',len(P)); tree=STRtree([p[2] for p in P]); W=E(*[f for f in glob.glob('oh_*.json') if __import__('os').path.getsize(f)>1000]); ways={k:e for k,e in W.items() if k[0]=='w' and ok(e.get('tags',{})) and e.get('geometry')}
    print('ways',len(ways)); by=collections.defaultdict(list)
    for e in ways.values():
        c=[(p['lon'],p['lat']) for p in e['geometry']]; mid=Point(c[len(c)//2]); inside=[P[i] for i in tree.query(mid) if P[i][2].contains(mid)]
        if not inside: continue
        park=max(inside,key=lambda p:p[2].area); by[(park[0],e['tags']['name'])].append((c,e['tags'],park))
    out=[]
    for (park,name),l in by.items():
        r=rings([x[0] for x in l])
        if not r: continue
        L=length(r)/1609.344
        if .4<=L<=9: out.append({'park':park,'name':name,'mi':round(L,2),'ring':[[round(a,5),round(b,5)] for a,b in r],'surface':l[0][1].get('surface',''),'op':l[0][2][1].get('operator','')})
    for k,e in W.items():
        if k[0]!='r' or not ok(e['tags']): continue
        r=rings([[(p['lon'],p['lat']) for p in m['geometry']] for m in e['members'] if m.get('geometry')])
        if not r: continue
        L=length(r)/1609.344
        if not .4<=L<=9: continue
        mid=Polygon(r).representative_point(); inside=[P[i] for i in tree.query(mid) if P[i][2].contains(mid)]
        if inside:
            park=max(inside,key=lambda p:p[2].area)
            if not any(o['park']==park[0] and o['name']==e['tags']['name'] for o in out): out.append({'park':park[0],'name':e['tags']['name'],'mi':round(L,2),'ring':[[round(a,5),round(b,5)] for a,b in r],'surface':'','op':park[1].get('operator','')})
    json.dump(out,open('sw_loops.json','w')); print('loops',len(out)); c=collections.Counter((o['park'],o['op']) for o in out)
    for (k,op),v in c.most_common(70): print(v,k,'|',op,'|',', '.join(f"{o['name']} {o['mi']}" for o in out if o['park']==k)[:230])
