# Named foot trails and the parks they lie in, state by state, from OpenStreetMap (ODbL), for Rounds. Resumable.
import subprocess,os,sys,time,json
UA='Striddent walking game data build (one-off; github.com/GhostArchitecture/long-water)'
H='https://overpass.openstreetmap.fr/api/interpreter'
def ask(q,out):
    for k in range(3):
        r=subprocess.run(['curl','-s','-m','600','-A',UA,'-o',out+'.tmp','-w','%{http_code}','--data-urlencode','data='+q,H],capture_output=True,text=True)
        if r.stdout=='200' and os.path.getsize(out+'.tmp')>100 and open(out+'.tmp','rb').read(1)==b'{':os.rename(out+'.tmp',out);return True
        time.sleep(15)
    return False
for st in sys.argv[1].split(','):
    a=f'area["ISO3166-2"="US-{st}"][admin_level=4]->.s;'
    for k,q in(('trails',f'[out:json][timeout:580];{a}(way["highway"~"^(path|footway|track|steps)$"]["name"](area.s);relation["route"~"^(hiking|foot|walking)$"]["name"](area.s););out geom;'),
               ('parks',f'[out:json][timeout:580];{a}(way["leisure"~"^(park|nature_reserve)$"]["name"](area.s);relation["leisure"~"^(park|nature_reserve)$"]["name"](area.s);way["boundary"="protected_area"]["name"](area.s);relation["boundary"="protected_area"]["name"](area.s););out geom;')):
        f=f'osm/{st}_{k}.json'
        if os.path.exists(f):continue
        t=time.time();ok=ask(q,f);print(st,k,ok,os.path.getsize(f) if ok else 0,round(time.time()-t),'s',flush=True)
