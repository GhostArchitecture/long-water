# The chart keeps its own colors whatever the Dye; the Dye Works has no map setting; the key's glyphs match the chart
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
        await pg.wait_for_timeout(5000)
        q="""(()=>{const m=__lw.map;return{road:m.getPaintProperty('road','line-color'),paper:m.getPaintProperty('paper','background-color'),route:m.getPaintProperty('route','line-color'),cells:m.getLayer('cells-l')?m.getPaintProperty('cells-l','fill-color'):null,deep:getComputedStyle(document.documentElement).getPropertyValue('--deep').trim(),cpaper:getComputedStyle(document.documentElement).getPropertyValue('--cpaper').trim()}})()"""
        a=await pg.evaluate(q)
        other='astro'
        await pg.evaluate(f"(()=>{{__lw.S.look.dye='{other}';dress()}})()");await pg.wait_for_timeout(500)
        b2=await pg.evaluate(q)
        check('the Dye changes the menus',a['deep']!=b2['deep'],[a['deep'],b2['deep'],other])
        check('the chart keeps its colors',all(a[k]==b2[k] for k in ['road','paper','route','cpaper']),[a,b2])
        check('gold leads your route, iridescent along it',str(a['route']).lower() in ('#f1cb6c','rgba(241,203,108,1)'),a['route'])
        await pg.evaluate("works()");await pg.wait_for_timeout(300);t=await pg.inner_text('#read');check('the Dye Works has no Streets setting','Streets' not in t and 'By the hour' not in t)
        await pg.click('#close');await pg.evaluate("readKey()");await pg.wait_for_timeout(300)
        k=await pg.evaluate("(()=>{const e=document.querySelector('#read .kg svg.glyph .gf');return e?getComputedStyle(e).fill:null})()");check('the key draws glyphs in the chart colors',k=='rgb(27, 34, 44)',k)
        check('no page errors',not errs,errs[:3]);await b.close();sys.exit(1 if fails else 0)
asyncio.run(main())
