import asyncio,json,math,re
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/'
P0=(39.4950,-84.3600)
old=json.loads(open('/home/claude/blueblaze/starter.txt').read()); old.update({"active":"faces","found":{},"relics":[],"drops":[],"rites":{},"courts":{},"own":[],"paint":0,"day":"2026-12-17","origin":None})
def L(pts):
    c=[];
    for i,p in enumerate(pts):
        if i: c.append([p[0],pts[i-1][1]])
        c.append(list(p))
    d=sum(abs(b[0]-a[0])*85800+abs(b[1]-a[1])*111195 for a,b in zip(c,c[1:])); return c,d
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
        c=await b.new_context(viewport={'width':375,'height':803},device_scale_factor=2,has_touch=True,is_mobile=True,geolocation={'latitude':P0[0],'longitude':P0[1],'accuracy':6},permissions=['geolocation','camera'])
        errs=[];hits=[]
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                import os,urllib.parse as U;f=U.unquote(u.split('https://x.test/')[1].split('?')[0].split('#')[0]) or 'index.html'
                if not os.path.exists(APP+f): return await r.fulfill(status=404,body='')
                return await r.fulfill(path=APP+f,content_type='text/html' if f.endswith('html') else 'font/ttf' if f.endswith('ttf') else 'application/x-protobuf' if f.endswith('pbf') else 'application/json')
            H={'Access-Control-Allow-Origin':'*'}
            m=re.search(r'nearest/v1/foot/([-\d.]+),([-\d.]+)',u)
            if m: hits.append('n'); return await r.fulfill(json={'waypoints':[{'location':[float(m[1]),float(m[2])],'distance':9}]},headers=H)
            m=re.search(r'route/v1/foot/([^?]+)',u)
            if m:
                hits.append('r'); pts=[tuple(map(float,q.split(','))) for q in m[1].split(';')]; co,d=L(pts); l1=abs(co[1][0]-co[0][0])*85800
                return await r.fulfill(json={'routes':[{'distance':d,'geometry':{'coordinates':co},'legs':[{'steps':[{'distance':l1,'name':'Elm Street','maneuver':{'type':'depart'}},{'distance':d-l1,'name':'Third Avenue','maneuver':{'type':'turn','modifier':'left'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]}]}]},headers=H)
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        # an iPhone opened from the Home Screen, with a page 41 points shorter than its screen
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s);Object.defineProperty(navigator,'standalone',{get:()=>true});Object.defineProperty(screen,'height',{get:()=>innerHeight+41})"%json.dumps(json.dumps(old)))
        await pg.goto('https://x.test/'); print('gap',await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--gap')"))
        await pg.click('#go'); await pg.wait_for_timeout(900); print('migrated: rank',await pg.inner_text('#rk'),'| active',await pg.evaluate('__lw.S.active'))
        await pg.screenshot(path='e1.png'); await pg.click('#pick'); await pg.wait_for_timeout(300); await pg.screenshot(path='e2.png')
        await pg.click('[data-lay]:not([data-long])'); await pg.wait_for_selector('[data-take]',timeout=30000); await pg.screenshot(path='e3.png')
        await pg.click('[data-take]'); await pg.wait_for_timeout(1500); print('card',repr(await pg.inner_text('#card')))
        pts=await pg.evaluate('__lw.S.err.pts'); print('ends at start',abs(pts[2]['lat']-P0[0])<1e-9)
        await pg.evaluate("__lw.onOri({alpha:0,beta:50,gamma:0,webkitCompassHeading:5})"); await pg.evaluate("__lw.onOri({alpha:0,beta:88,gamma:0,webkitCompassHeading:5})")
        await pg.click('#arbtn'); await pg.wait_for_timeout(4300); await pg.screenshot(path='e4.png')
        # face along the first stretch of road
        await pg.evaluate("""()=>{const r=__lw.route,p=__lw.pos,q=r.pts[1],h=(Math.atan2((q.lng-p.lng)*85800,(q.lat-p.lat)*111195)*180/Math.PI+360)%360;__lw.onOri({alpha:-h,beta:84,gamma:0,webkitCompassHeading:(h+5)%360});}"""); await pg.wait_for_timeout(400); await pg.screenshot(path='e5.png')
        await pg.click('#arbtn')
        for i,q in enumerate(pts):
            await c.set_geolocation({'latitude':q['lat'],'longitude':q['lng'],'accuracy':6}); await pg.wait_for_timeout(900)
            print('near',await pg.evaluate('__lw.near&&__lw.near.name'),'|',await pg.inner_text('#claim'))
            if i==0: await pg.screenshot(path='e6.png')
            await pg.click('#claim'); await pg.wait_for_timeout(300)
            if i==0: await pg.screenshot(path='e7.png')
            if i<2: await pg.click('#close')
        await pg.click('#close'); print('owed',repr(await pg.inner_text('#card'))); await pg.reload(); await pg.click('#go'); await pg.wait_for_timeout(900); await pg.click('#claim'); await pg.wait_for_timeout(3900); await pg.screenshot(path='e8.png')
        x=await pg.evaluate('__lw.S.xp'); await pg.click('[data-ans="1"]'); await pg.wait_for_timeout(200); print('xp +',await pg.evaluate('__lw.S.xp')-x,await pg.evaluate('JSON.stringify([__lw.S.done,__lw.S.err,__lw.S.rites])')); await pg.wait_for_timeout(8000); await pg.screenshot(path='e9.png'); await pg.click('#close')
        for t in('quests','codex'): await pg.click(f'[data-tab={t}]'); await pg.wait_for_timeout(250); await pg.screenshot(path=f'e_{t}.png')
        await pg.click('[data-tale]'); await pg.wait_for_timeout(200); await pg.screenshot(path='e_tale.png')
        print('hits',len(hits),'errors',errs); await b.close()
asyncio.run(main())
