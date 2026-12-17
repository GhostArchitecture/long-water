import asyncio, json, math, sys, re
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/'
ML='/home/claude/blueblaze/package/dist/'
STYLE={"version":8,"sources":{},"layers":[{"id":"background","type":"background","paint":{"background-color":"#eee"}}]}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        errs=[]
        async def ctx(maps=True,routes=True):
            c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,geolocation={'latitude':39.50905,'longitude':-84.40845,'accuracy':6},permissions=['geolocation','camera'])
            async def h(r):
                u=r.request.url
                if u.startswith('https://lw.test/'):
                    f=u.split('/')[-1] or 'index.html'
                    t={'html':'text/html','png':'image/png'}.get(f.split('.')[-1],'application/json')
                    return await r.fulfill(path=APP+f,content_type=t)
                if 'maplibre-gl@' in u and maps: return await r.fulfill(path=ML+u.split('/')[-1])
                if 'styles/positron' in u and maps: return await r.fulfill(json=STYLE,headers={'Access-Control-Allow-Origin':'*'})
                m=re.search(r'nearest/v1/foot/([-\d.]+),([-\d.]+)',u)
                if m and routes: return await r.fulfill(json={'code':'Ok','waypoints':[{'location':[float(m[1]),float(m[2])],'distance':5,'name':'X'}]},headers={'Access-Control-Allow-Origin':'*'})
                m=re.search(r'route/v1/foot/([-\d.]+),([-\d.]+);([-\d.]+),([-\d.]+)',u)
                if m and routes:
                    a,bb,cc,d=map(float,m.groups()); mid=[cc,bb]
                    l1=abs(cc-a)*85800; l2=abs(d-bb)*111195
                    return await r.fulfill(json={'code':'Ok','routes':[{'distance':l1+l2,'geometry':{'coordinates':[[a,bb],mid,[cc,d]],'type':'LineString'},'legs':[{'steps':[{'distance':l1,'name':'First Street','maneuver':{'type':'depart'}},{'distance':l2,'name':'Verity Parkway','maneuver':{'type':'turn','modifier':'left'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]}]}]},headers={'Access-Control-Allow-Origin':'*'})
                return await r.abort()
            await c.route('**/*',h)
            pg=await c.new_page()
            pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.on('console',lambda m:errs.append('console '+m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
            return c,pg
        c,pg=await ctx()
        await pg.goto('https://lw.test/'); await pg.wait_for_timeout(500); await pg.screenshot(path='s1_gate.png')
        await pg.click('#go'); await pg.wait_for_timeout(9000)
        print('mapOK',await pg.evaluate('__lw.mapOK'),'drops',await pg.evaluate('__lw.S.drops.length'),'active',await pg.evaluate('__lw.S.active'))
        await pg.screenshot(path='s2_map.png')
        # steer to first cut, walk there
        await pg.click('[data-tab=quests]'); await pg.wait_for_timeout(200); await pg.screenshot(path='s3_quests.png')
        await pg.click('[data-go=cut]'); await pg.wait_for_timeout(1200)
        print('card',await pg.inner_text('#card'))
        # compass: fake iOS event upright facing the seal
        await pg.evaluate("""()=>{const L=__lw;const b=(()=>{const t={lat:39.506183,lng:-84.407433},p=L.pos;return (Math.atan2((t.lng-p.lng)*85800,(t.lat-p.lat)*111195)*180/Math.PI+360)%360})();window.__b=b;
          L.onOri({alpha:20,beta:50,gamma:0,webkitCompassHeading:b+5});L.onOri({alpha:20,beta:90,gamma:0,webkitCompassHeading:(b+185)%360});}""")
        print('bearing',await pg.evaluate('__b'),'heading',await pg.evaluate('__lw.heading'))
        await pg.click('#arbtn'); await pg.wait_for_timeout(1500); await pg.screenshot(path='s4_ar.png')
        await pg.click('#arbtn')
        m0=await pg.evaluate('__lw.S.miles'); lat=39.50905;lng=-84.40845
        for i in range(1,23):
            f=i/22
            await c.set_geolocation({'latitude':lat+(39.506183-lat)*f,'longitude':lng+(-84.407433-lng)*f,'accuracy':6}); await pg.wait_for_timeout(350)
        m1=await pg.evaluate('__lw.S.miles'); print('miles delta (test moves at 45 m/s, so 0 is right)',sum(m1.values())-sum(m0.values()))
        await pg.screenshot(path='s5_near.png'); print('near',await pg.evaluate('__lw.near&&__lw.near.name'))
        await pg.click('#claim'); await pg.wait_for_timeout(500); await pg.screenshot(path='s6_read.png'); await pg.click('#close')
        for t in ['codex','rank']:
            await pg.click(f'[data-tab={t}]'); await pg.wait_for_timeout(250); await pg.screenshot(path=f's7_{t}.png')
        await pg.fill('#fit','5.5'); await pg.click('#fitb'); await pg.wait_for_timeout(300)
        print('xp',await pg.evaluate('__lw.S.xp'),'today',await pg.evaluate('__lw.S.miles'))
        await pg.fill('#pack',json.dumps({'stops':[{'name':'<img src=x onerror=alert(1)>','lat':39.51,'lng':-84.40,'lore':'t<b>'}]})); await pg.click('#load'); await pg.wait_for_timeout(200)
        await pg.click('[data-tab=quests]'); await pg.wait_for_timeout(200); print('escaped',await pg.evaluate("document.querySelectorAll('#page img').length==0"))
        await pg.reload(); await pg.wait_for_timeout(400); print('persisted found',await pg.evaluate('Object.keys(__lw.S.found)'))
        await c.close()
        # practice, all network off, as in a chat preview
        c,pg=await ctx(False,False); await pg.goto('https://lw.test/'); await pg.click('#practice'); await pg.wait_for_timeout(2500); await pg.screenshot(path='p1.png')
        await pg.click('#arbtn'); await pg.wait_for_timeout(2500); await pg.screenshot(path='p2_ar.png')
        for _ in range(60):
            await pg.wait_for_timeout(900)
            if await pg.evaluate('!!__lw.near'): break
        await pg.wait_for_timeout(300); await pg.screenshot(path='p3_near.png'); print('practice near',await pg.evaluate('__lw.near&&__lw.near.name'),'miles today',await pg.evaluate('document.getElementById("miles").textContent'))
        await pg.click('#claim'); await pg.wait_for_timeout(400); await pg.screenshot(path='p4_relic.png')
        print('saved in practice?',await pg.evaluate("localStorage.getItem('longwater.v1')"))
        await c.close(); print('ERRORS',errs); await b.close()
asyncio.run(main())
