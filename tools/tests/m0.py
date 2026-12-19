# The chart with real map tiles: shots at several zooms. APPDIR and TAG from the environment
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP=os.environ.get('APPDIR','/home/claude/blueblaze/app/')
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
                n=__import__('urllib.parse').parse.unquote(u.split('https://x.test/')[1].split('?')[0]) or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/x-protobuf' if n.endswith('pbf') else 'application/json') if os.path.exists(f) else r.abort())
            if 'cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/' in u:f='/tmp/ml/package/dist/'+u.rsplit('/',1)[1];return await r.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'application/javascript')
            if 'tiles.openfreemap.org' in u or 'elevation-tiles-prod' in u:return await r.continue_()
            m=re.search(r'nearest/v1/foot/(-?[\d.]+),(-?[\d.]+)',u)
            if m:
                asked.append(u);lng,lat=float(m[1]),float(m[2]);far=len(asked)%4==0   # every fourth place is far from any path
                return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'waypoints':[{'distance':900 if far else 12,'location':[lng+0.0001,lat]}]}))
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{LAT},longitude:{LNG},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(3500)
        TAG=os.environ.get('TAG','now');ZS=[float(z) for z in os.environ.get('ZS','7.5,9.5,11,12.5,14.5').split(',')];shots=[]
        await pg.wait_for_function("document.getElementById('radar').hidden",timeout=120000);await pg.wait_for_timeout(2000)
        for z in ZS:
            await pg.evaluate(f"__lw.map.jumpTo({{zoom:{z}}})");await pg.wait_for_timeout(1500)
            try:await pg.wait_for_function("__lw.map.loaded()",timeout=40000)
            except Exception:print("slow",z)
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'm_{TAG}_{z}.png');shots.append(f'm_{TAG}_{z}.png')
        from PIL import Image
        ims=[Image.open(f).resize((402,874)) for f in shots];W=Image.new('RGB',(402*len(ims)+10*(len(ims)-1),874),'white')
        for i,im in enumerate(ims):W.paste(im,(i*412,0))
        W.save(f'm_{TAG}_sheet.jpg',quality=82);print('errors',errs[:3]);await b.close()
asyncio.run(main())
