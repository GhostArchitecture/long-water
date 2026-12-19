# Nationwide Rounds: the tiles around you add grounds, Rounds and water to the atlas; you can read them, stand on a ground and take up a Round
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
GID,GNAME,GLAT,GLNG='horton-grove-nature-preserve-5755','Horton Grove Nature Preserve',36.1386,-78.8442
LAT,LNG=float(sys.argv[2]) if len(sys.argv)>2 else GLAT,float(sys.argv[3]) if len(sys.argv)>3 else GLNG
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,x)
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];asked=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if 'cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/' in u:f='/tmp/ml/package/dist/'+u.rsplit('/',1)[1];return await r.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'application/javascript')
            if 'tiles.openfreemap.org/planet' in u and u.rstrip('/').endswith('planet'):return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'tilejson':'3.0.0','tiles':['https://tiles.openfreemap.org/planet/x/{z}/{x}/{y}.pbf'],'minzoom':0,'maxzoom':14,'vector_layers':[]}))
            m=re.search(r'nearest/v1/foot/(-?[\d.]+),(-?[\d.]+)',u)
            if m:
                asked.append(u);lng,lat=float(m[1]),float(m[2]);far=len(asked)%4==0   # every fourth place is far from any path
                return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'waypoints':[{'distance':900 if far else 12,'location':[lng+0.0001,lat]}]}))
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{LAT},longitude:{LNG},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(3500)
        a=await pg.evaluate("""(()=>{const A=__lw.AT;return{tiles:Object.keys(__lw.RLOAD).length,grounds:A.grounds.length,rounds:A.rounds.length,water:A.water.length,badWater:A.water.filter(([x,y])=>!A.grounds[x]||!A.grounds[y]).length,dupRounds:A.rounds.length-new Set(A.rounds.map(r=>r.id)).size,dupGrounds:A.grounds.length-new Set(A.grounds.map(g=>g.id)).size,orphan:A.rounds.filter(r=>!A.g[r.g]).length,here:!!A.g[GID],hereR:(A.of[GID]||[]).map(r=>r.n)}})()""".replace('GID',json.dumps(GID)))
        check('Rounds tiles near you load',a['tiles']>0 and a['rounds']>172 and a['grounds']>511,a)
        check('no duplicate ids, every Round has its ground, all water joins real grounds',a['dupRounds']==0 and a['dupGrounds']==0 and a['orphan']==0 and a['badWater']==0,a)
        check('the ground you stand by is there with its Rounds',a['here'] and len(a['hereR'])>0,a['hereR'])
        await pg.wait_for_timeout(1500)
        k=await pg.evaluate("!!__lw.S.grounds[GID]".replace('GID',json.dumps(GID)));check('standing on it, the ground knows you',k)
        await pg.evaluate("readGround(GID)".replace('GID',json.dumps(GID)));await pg.wait_for_timeout(300)
        t=await pg.inner_text('#read');check('the ground reads with its Rounds','Rounds here' in t and GNAME in t,t[:200].replace('\n',' | '))
        await pg.screenshot(path=f'r1_{ENG}_ground.png');await pg.click('#close')
        n=await pg.evaluate("__lw.map.getSource('rings')?__lw.map.getSource('rings')._data.features.length:-1");check('rings drawn for the new Rounds',n>172 or ENG=='webkit',n)
        await pg.evaluate("__lw.map.jumpTo({center:[%f,%f],zoom:14.5})"%(GLNG,GLAT));await pg.wait_for_timeout(2500);await pg.screenshot(path=f'r1_{ENG}_map.png')
        check('no page errors',not errs,errs[:3])
        await b.close()
    sys.exit(1 if fails else 0)
asyncio.run(main())
