# National tiles: tiles near you load, their seals stay hidden until checked live against the walking network, then show; far seals are drawn small
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
LAT,LNG=float(sys.argv[2]) if len(sys.argv)>2 else 37.2710,float(sys.argv[3]) if len(sys.argv)>3 else -79.9414   # Roanoke, Virginia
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
        t=await pg.evaluate("[Object.keys(__lw.TLOAD).length,__lw.RX.seals.filter(s=>s.u).length]");check('tiles near you load',t[0]>0 and t[1]>0,t)
        w0=await pg.evaluate("__lw.wild().filter(s=>s.u&&!__lw.SNAPC[s.id]).length");check('no seal shows before it passes its check',w0==0,w0)
        for _ in range(3):
            await pg.evaluate("__lw.checkNear()");await pg.wait_for_timeout(8000)
        k=await pg.evaluate("[Object.values(__lw.SNAPC).filter(Boolean).length,Object.values(__lw.SNAPC).filter(v=>!v).length,__lw.wild().filter(s=>s.u).length]")
        check('checked seals pass or fail by kind; passing ones show',k[0]>0 and k[2]>0,k)
        moved=await pg.evaluate("(()=>{const s=__lw.wild().find(s=>s.u);return s&&Math.abs(s.lng-__lw.RX.seals.find(x=>x.id===s.id).lng)})()")
        check('a shown seal stands at its walk point',moved is not None and moved>0.00005,moved)
        f=await pg.evaluate("__lw.map&&__lw.map.getSource('far')?__lw.map.getSource('far')._data.features.length:-1")
        check('far seals drawn small on the chart',f>10,f)
        await pg.evaluate("__lw.map.jumpTo({zoom:8.5})");await pg.wait_for_timeout(1500);await pg.screenshot(path=f'n3_{ENG}_far.png')
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300);t=await pg.inner_text('#page');i=t.find('The Reaches');print(t[i:i+200].replace('\n',' | '))
        await pg.reload();await pg.wait_for_timeout(1500);kk=await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('longwater.snap')||'{}')).length");check('checks are kept on the phone',kk==k[0]+k[1],kk)
        check('no page errors',not errs,errs[:3])
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
