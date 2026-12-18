# The chart inside the game: walking zoom, town zoom and region zoom, by day, at dusk and by night
import asyncio,json,subprocess,hashlib,os,sys
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/';AT=(39.7589,-84.1916)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=__import__('urllib.parse').parse.unquote(u.split('https://x.test/')[1].split('#')[0].split('?')[0]) or 'index.html';f=APP+n
                ct='text/html' if f.endswith('html') else 'application/x-protobuf' if f.endswith('pbf') else 'font/ttf' if f.endswith('ttf') else 'application/json'
                return await (r.fulfill(path=f,content_type=ct) if os.path.exists(f) else r.fulfill(status=404,body=''))
            if not u.startswith('http'):return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200'):open(t+'.h','w').write(x)
            else:x=open(t+'.h').read()
            x=x.split(' ',1)
            try:await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception:await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('console',lambda m:m.type=='error' and 'Failed to load resource' not in m.text and errs.append(m.text[:200]))
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read())
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:%f,longitude:%f,accuracy:6,heading:null,speed:null},timestamp:Date.now()});return 1};navigator.geolocation.getCurrentPosition=(ok)=>ok({coords:{latitude:%f,longitude:%f,accuracy:6},timestamp:Date.now()})"%(AT+AT))
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(9000)
        print('map ok',await pg.evaluate('__lw.mapOK'),'| style layers',await pg.evaluate("__lw.map.getStyle().layers.length"),'| tree',await pg.evaluate("__lw.map.hasImage('tree')"))
        await pg.evaluate(f"__lw.S.err={{id:'gate',pts:[{{lat:{AT[0]+.0012},lng:{AT[1]-.0016}}},{{lat:{AT[0]+.002},lng:{AT[1]+.001}}},{{lat:{AT[0]},lng:{AT[1]}}}],leg:1,mi:1,w:0}};__lw.S.found['w-Q30289047']='2026-12-01'")
        o=await pg.evaluate("__lw.offers()");print('offers',len(o))
        await pg.evaluate("__lw.onFix({lat:%f,lng:%f,acc:6,t:Date.now()+4000})"%AT);await pg.wait_for_timeout(1500)
        kinds=await pg.evaluate("[...document.querySelectorAll('.mk svg')].map(s=>s.classList.contains('glyph')?s.innerHTML.match(/class=\"(gf[^\"]*)\"/)?'glyph':'g':'form').length")
        print('markers',kinds,'| glyph markers',await pg.evaluate("document.querySelectorAll('.mk svg.glyph').length"),'| form markers',await pg.evaluate("document.querySelectorAll('.mk svg:not(.glyph)').length"),'| ground icons',await pg.evaluate("['g-metro','g-state','g-nation'].map(i=>__lw.map.hasImage(i))"))
        for n in (0,1):
            await pg.evaluate(f"__lw.chartTint({n})")
            for name,z,pitch in (('walk',16.4,40),('town',13.6,0),('region',9.4,0)):
                await pg.evaluate(f"__lw.map.jumpTo({{center:[{AT[1]},{AT[0]}],zoom:{z},pitch:{pitch}}})");await pg.wait_for_timeout(4500)
                await pg.screenshot(path=f'k_{n}_{name}.png')
            await pg.evaluate("document.querySelector('#frame .cart').click()");await pg.wait_for_timeout(600);await pg.screenshot(path=f'k_{n}_key.png')
            await pg.evaluate("document.getElementById('read').scrollTop=600");await pg.wait_for_timeout(300);await pg.screenshot(path=f'k_{n}_key2.png');await pg.click('#close')
        print('errors',errs[:8]);await b.close()
asyncio.run(main())
