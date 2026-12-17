import subprocess,sys,time,os
HOSTS=['https://overpass.private.coffee/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter']
def ask(q,out,t=170):
    for k in range(4):
        h=HOSTS[k%2]; r=subprocess.run(['curl','-s','-m',str(t),'-A','Striddent walking game data build (one-off)','-o',out,'-w','%{http_code}','--data-urlencode','data='+q,h],capture_output=True,text=True)
        if r.stdout=='200' and os.path.getsize(out)>300 and open(out,'rb').read(1)==b'{' and b'runtime error' not in open(out,'rb').read()[-600:]: return h
        time.sleep(4)
    return None
if __name__=='__main__':
    S,W,N,E=38.40,-84.83,41.98,-80.51; n=0
    boxes=[(S+(N-S)*i/3,W+(E-W)*j/3,S+(N-S)*(i+1)/3,W+(E-W)*(j+1)/3) for i in range(3) for j in range(3)]
    for k,b in enumerate(boxes):
        f=f'oh_{k}.json'
        if os.path.exists(f): continue
        bb=','.join(f'{x:.4f}' for x in b)
        q=f'[out:json][timeout:160];(way["highway"~"^(path|footway|track|bridleway|steps)$"]["name"]({bb});relation["route"~"^(hiking|foot|walking)$"]["name"]({bb}););out geom;'
        t=time.time(); h=ask(q,f); print(k,h and h[8:30],os.path.getsize(f) if os.path.exists(f) else 0,round(time.time()-t),'s',flush=True); time.sleep(3)
