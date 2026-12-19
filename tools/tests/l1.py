# Lore: Reach myths and records, relics from the tiles, park lines, Court errands offered and laid near their kind of place, the Water chapters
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
        await pg.wait_for_timeout(2500)
        r=await pg.evaluate("""(()=>{const L=__lw,RX=L.RX;const rs=RX.reaches.filter(r=>r.myth).length,rl=RX.relics.filter(x=>x.u).length;return{reaches:RX.reaches.length,withMyth:rs,tileRelics:rl,cerr:L.CERR.length,verd:L.CERR.filter(e=>L.VERD[e.id]).length}})()""")
        check('Reaches near you carry myths and records',r['withMyth']>=r['reaches']-3 and r['reaches']>5,r)
        check('relics come with the tiles, checked live like seals',r['tileRelics']>0,r)
        check('48 Court errands, each with a verdict',r['cerr']==48 and r['verd']==48,r)
        await pg.evaluate("readGround(GID)".replace('GID',json.dumps(GID)));await pg.wait_for_timeout(300);t=await pg.inner_text('#read')
        check('the park has its own line','water was carried here by hand' not in t and len(t)>80,t[:200].replace('\n',' | '))
        await pg.click('#close');await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300)
        w=await pg.evaluate("__lw.waterNow()");t=await pg.inner_text('#page');check('the Codex shows the Water you stand in','The Fall-Line Water' in t,w)
        await pg.click('[data-water]');await pg.wait_for_timeout(300);t=await pg.inner_text('#read');check('its chapter and record',('Piedmont' in t) and 'On record' in t,t[:160].replace('\n',' | '))
        await pg.click('#close')
        o=await pg.evaluate("""(()=>{const L=__lw,W=L.WILD||[];let hit=[];for(const e of L.CERR){const t=W.find(s=>e.k.includes(s.sort)&&(!s.u||L.SNAPC[s.id])&&(!e.nm||new RegExp(e.nm,'i').test(s.name)));if(t){const a=L.courtSpot(e,{lat:t.lat+0.003,lng:t.lng});if(a)hit.push([e.id,a.name,a.sort])}}return hit.slice(0,6)})()""")
        check('Court errands find a place of their kind nearby to be laid past',len(o)>=3,o)
        check('no page errors',not errs,errs[:3])
        await b.close()
    sys.exit(1 if fails else 0)
asyncio.run(main())
