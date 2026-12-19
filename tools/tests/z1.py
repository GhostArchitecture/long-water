# Glyphs on the map at every zoom: far seals as their own glyphs, scaled with zoom; near marks on the same curve; shots at six zooms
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
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));warn=[];pg.on('console',lambda m:warn.append(m.text) if 'image' in m.text.lower() else None)
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{LAT},longitude:{LNG},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(3500)
        await pg.wait_for_timeout(9000)
        shots=[];res={}
        for z in [8,10,11.5,12.5,14.5,16.5]:
            await pg.evaluate(f"__lw.map.jumpTo({{zoom:{z}}})");await pg.wait_for_timeout(1600)
            r=await pg.evaluate("""(()=>{const m=__lw.map,f=m.queryRenderedFeatures({layers:['far','farn']}),d=[...document.querySelectorAll('.mk svg.glyph')].filter(e=>e.getBoundingClientRect().width>0);return{far:f.length,icons:[...new Set(f.map(x=>x.properties.ic.split(':')[1]))],dom:d.length,domW:d.length?Math.round(d[0].getBoundingClientRect().width):0,gpx:getComputedStyle(document.documentElement).getPropertyValue('--gpx')}})()""")
            res[z]=r;print(z,r);await pg.screenshot(path=f'z_{ENG}_{z}.png');shots.append(f'z_{ENG}_{z}.png')
        check('far glyphs at wide zooms, of several kinds',res[8]['far']>20 and len(res[10]['icons'])>=2,res[10]['icons'])
        check('glyphs grow with zoom',res[8]['gpx']<res[11.5]['gpx'] and float(res[16.5]['gpx'][:-2])>float(res[12.5]['gpx'][:-2]),[res[z]['gpx'] for z in res])
        check('near marks match the curve',res[16.5]['dom']==0 or abs(res[16.5]['domW']-float(res[16.5]['gpx'][:-2]))<=2,[res[16.5]['domW'],res[16.5]['gpx']])
        check('no missing glyph images',not [w for w in warn if 'gly:' in w],warn[:3])
        check('no page errors',not errs,errs[:3])
        from PIL import Image
        ims=[Image.open(f).resize((402,874)) for f in shots];W=Image.new('RGB',(402*len(ims)+10*(len(ims)-1),874),'white')
        for i,im in enumerate(ims):W.paste(im,(i*412,0))
        W.save(f'z_{ENG}_sheet.jpg',quality=80)
        await b.close();sys.exit(1 if fails else 0)
asyncio.run(main())
