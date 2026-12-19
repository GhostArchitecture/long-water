# Walking navigation: routes from the chart's own tiles, chimes before turns, a reroute when the walker leaves the way,
# the map turned by the walker's course, and an objective no path reaches counted from its landing spot.
# Uses OpenFreeMap tiles for Portland, Maine, kept in /home/claude/navtiles (fetched once if missing).
import asyncio,json,sys,os,math,subprocess
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/';TD='/home/claude/navtiles/';TJ='https://tiles.openfreemap.org/planet/20261214_190122_pt/{z}/{x}/{y}.pbf'
A=(43.6570,-70.2580);B=(43.65999,-70.25601);OFF=(43.6549,-70.2637)
def tile(x,y):
    f=f'{TD}14_{x}_{y}.pbf'
    if not os.path.exists(f):os.makedirs(TD,exist_ok=True);subprocess.run(['curl','-s','-m','30','-o',f,TJ.format(z=14,x=x,y=y)])
    return f
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,str(x)[:300])
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b=await (p.webkit.launch() if len(sys.argv)>1 and sys.argv[1]=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if u.rstrip('/')=='https://tiles.openfreemap.org/planet':return await r.fulfill(body=json.dumps({'tiles':[TJ]}),content_type='application/json',headers={'access-control-allow-origin':'*'})
            if u.startswith('https://tiles.openfreemap.org/planet/') and u.endswith('.pbf'):
                z,x,y=u[:-4].split('/')[-3:]
                if z=='14':return await r.fulfill(path=tile(int(x),int(y)),content_type='application/x-protobuf',headers={'access-control-allow-origin':'*'})
            if 'cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/' in u:f='/tmp/ml/package/dist/'+u.rsplit('/',1)[1];return await r.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'application/javascript')
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{window.__ok=ok;ok({{coords:{{latitude:{A[0]},longitude:{A[1]},accuracy:8}},timestamp:Date.now()}});return 1}};window.__fix=(la,ln,t)=>window.__ok({{coords:{{latitude:la,longitude:ln,accuracy:8}},timestamp:t||Date.now()}})")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(4000)
        async def goal(id,ll):
            await pg.evaluate(f"(()=>{{const S=__lw.S;S.roam=false;S.caches=(S.caches||[]).filter(c=>c.id!=='{id}');S.caches.push({{id:'{id}',cache:1,name:'A cache',lat:{ll[0]},lng:{ll[1]},x:.5,u:.5,th:3}});S.active='{id}';__lw.target()}})()")
            for _ in range(60):
                r=await pg.evaluate(f"(()=>{{const r=__lw.route;return r&&r.id==='{id}'&&!r.straight?{{src:r.src,n:r.pts.length,len:r.len,steps:r.steps.length,land:r.land,gap:r.gap}}:null}})()")
                if r:return r
                await pg.wait_for_timeout(250)
        r=await goal('kTEST1',B)
        check('a route worked out on the phone, from the chart tiles',bool(r) and r['src']=='here' and r['n']>5 and 300<r['len']<800 and r['steps']>=2,r)
        t=await pg.inner_text('#turn');check('the card names the next turn and its street',t.startswith(('Right','Left','Bear','Sharp')) and ' on ' in t,t)
        pts=await pg.evaluate("__lw.route.pts.map(p=>[p.lat,p.lng])")
        def walk(pts,step=8):
            out=[];acc=0
            for i in range(1,len(pts)):
                a,b2=pts[i-1],pts[i];d=math.hypot((b2[0]-a[0])*111195,(b2[1]-a[1])*111195*math.cos(math.radians(a[0])))
                n=max(1,int(d/step))
                for k in range(n):out.append((a[0]+(b2[0]-a[0])*k/n,a[1]+(b2[1]-a[1])*k/n))
            out.append(tuple(pts[-1]));return out
        W=walk(pts);t0=await pg.evaluate("Date.now()");half=int(len(W)*.62)
        for k,q in enumerate(W[:half]):await pg.evaluate(f"__fix({q[0]},{q[1]},{t0}+{k}*6000)");await pg.wait_for_timeout(60)
        log=await pg.evaluate("__lw.navLog.map(x=>x.t+':'+(x.mod||''))")
        check('a chime before the turns walked, no reroute on the way',any(x.startswith('cue:') for x in log) and not any(x.startswith('reroute') for x in log),log)
        q0,q1=W[half-3],W[half-1];cb=math.degrees(math.atan2((q1[1]-q0[1])*math.cos(math.radians(q0[0])),q1[0]-q0[0]))%360
        mh=await pg.evaluate("__lw.mapHead()");check('the map turns with the walk, not just the compass',mh is not None and abs((mh-cb+540)%360-180)<25,(mh,cb))
        # leave the way: 90 m to the side, twice
        await pg.wait_for_timeout(5200);q=W[half-1];side=(q[0]+0.0006,q[1]+0.0009)
        n0=await pg.evaluate("__lw.route.at")
        for k in range(1,13):await pg.evaluate(f"__fix({q[0]+(side[0]-q[0])*k/12},{q[1]+(side[1]-q[1])*k/12},{t0}+({half}+{k})*6000)");await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(800)
        rr=await pg.evaluate(f"(()=>{{const r=__lw.route;return{{at:r.at,src:r.src,first:r.pts[0],log:__lw.navLog.map(x=>x.t)}}}})()")
        f0=rr['first'];kx=111195*math.cos(math.radians(q[0]));ax,ay=(side[1]-q[1])*kx,(side[0]-q[0])*111195;px,py=(f0['lng']-q[1])*kx,(f0['lat']-q[0])*111195;u=max(0,min(1,(px*ax+py*ay)/(ax*ax+ay*ay)));dd=math.hypot(px-u*ax,py-u*ay)
        check('off the way twice: a new way from where the walker stands, at once',rr['at']!=n0 and rr['src']=='here' and dd<5 and 'reroute' in rr['log'],(rr['log'],round(dd,1)))
        # an objective no path reaches lands at the closest spot a walker can stand
        r=await goal('kTEST2',OFF)
        check('an objective off every path gets a landing spot',bool(r) and r['land'] is not None and r['gap']>20,r)
        L=r['land'];await pg.evaluate(f"__fix({L['lat']},{L['lng']},{t0}+400*6000)");await pg.wait_for_timeout(400)
        nr=await pg.evaluate("__lw.near&&__lw.near.id");check('standing at the landing spot puts it within reach',nr=='kTEST2',nr)
        await pg.evaluate("__lw.claimNear()");await pg.wait_for_timeout(300);t=await pg.inner_text('#read')
        gone=await pg.evaluate("!__lw.S.caches.some(c=>c.id==='kTEST2')")
        check('and it opens there',gone and 'A cache on the road' in t,t[:80])
        check('no page errors',not errs,errs[:3])
        await b.close()
    sys.exit(1 if fails else 0)
asyncio.run(main())
