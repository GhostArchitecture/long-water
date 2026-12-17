# Walk a real loop end to end, on the real map, then look at the wide map
import asyncio,json,subprocess,sys,hashlib,os
from playwright.async_api import async_playwright
os.makedirs('/tmp/cache',exist_ok=True)
RID=sys.argv[1]; D=int(sys.argv[2])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']); errs=[]
        A=json.load(open('/home/claude/blueblaze/app/atlas.json')); 
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2,geolocation={'latitude':39.34,'longitude':-84.38,'accuracy':6},permissions=['geolocation'])
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                f='/home/claude/blueblaze/app/'+('atlas.json' if 'atlas' in u else 'index.html' if u.endswith('test/') else 'none'); return await (r.fulfill(path=f,content_type='application/json' if 'atlas' in u else 'text/html') if os.path.exists(f) else r.abort())
            if not u.startswith('http'): return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200') and 'routed-foot' not in u: open(t+'.h','w').write(x)
            else: x=open(t+'.h').read()
            x=x.split(' ',1)
            try: await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception: await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read()); save['look']['map']='dark'
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.add_init_script("window.__skew=0;const o=Date.now;Date.now=()=>o()+window.__skew;const w=navigator.geolocation.watchPosition.bind(navigator.geolocation);navigator.geolocation.watchPosition=(ok,err,q)=>w(p=>ok({coords:p.coords,timestamp:Date.now()}),err,q)"); await pg.goto('https://x.test/'); await pg.wait_for_timeout(500); await pg.click('#go'); await pg.wait_for_timeout(1200)
        ring=await pg.evaluate("id=>__lw.ringOf(__lw.AT.r[id])",RID); N=len(ring); k0=N//3; ring=ring[k0:-1]+ring[:k0+4]
        if D<0: ring=ring[::-1]
        await c.set_geolocation({'latitude':ring[0]['lat'],'longitude':ring[0]['lng'],'accuracy':6}); await pg.wait_for_timeout(600)
        await pg.click('[data-tab=quests]'); await pg.evaluate("[...document.querySelectorAll('h3')].find(x=>/Rounds near/.test(x.textContent)).scrollIntoView()"); await pg.wait_for_timeout(200); await pg.screenshot(path='r_near.png')
        await pg.evaluate("id=>document.querySelector('#page [data-round=\"'+id+'\"]')?document.querySelector('#page [data-round=\"'+id+'\"]').click():0",RID)
        if await pg.evaluate("document.getElementById('read').hidden"): print('not among the nearest four'); return
        await pg.wait_for_timeout(200); await pg.screenshot(path='r_read.png',full_page=False); x0=await pg.evaluate('__lw.S.xp'); await pg.click('[data-walk]'); await pg.wait_for_timeout(400); print('first target:',(await pg.inner_text('#card')).replace('\n',' | ')[:170])
        for _ in range(20):
            await pg.wait_for_timeout(700)
            if await pg.evaluate('__lw.mapOK'): break
        # walk it at about 2 m per step of simulated time
        import math; pts=[]
        for a,z in zip(ring,ring[1:]):
            d=math.hypot((z['lng']-a['lng'])*85800,(z['lat']-a['lat'])*111195); n=max(1,round(d/14)); pts+=[(a['lat']+(z['lat']-a['lat'])*i/n,a['lng']+(z['lng']-a['lng'])*i/n) for i in range(n)]
        pts.append((ring[-1]['lat'],ring[-1]['lng'])); log=[]; t0=await pg.evaluate('Date.now()')
        pass
        for i,(la,ln) in enumerate(pts):
            await pg.evaluate("__skew+=9000"); await c.set_geolocation({'latitude':la,'longitude':ln,'accuracy':6}); await pg.wait_for_timeout(45)
            if i%6==0:
                st=await pg.evaluate("[__lw.S.round?__lw.S.round.hit.length:-1,document.getElementById('qname').textContent,document.getElementById('turn').textContent]")
                if not log or log[-1][0]!=st[0]: log.append(st)
            if i==len(pts)//2: await pg.wait_for_timeout(3500); await pg.screenshot(path='r_mid.png')
            if await pg.evaluate("!__lw.S.round"): break
        for l in log: print('  ',l)
        await pg.wait_for_timeout(700); await pg.screenshot(path='r_done.png'); print('closed:',await pg.evaluate("JSON.stringify(__lw.S.rounds)"),'steps',i+1,'of',len(pts),'| XP',x0,'->',await pg.evaluate('__lw.S.xp'),'| grounds',await pg.evaluate("JSON.stringify(__lw.S.grounds)"))
        await pg.click('#close'); await pg.click('#atlasb'); await pg.wait_for_timeout(6500); await pg.screenshot(path='r_wide.png')
        await pg.evaluate("__lw.map.jumpTo({center:[-96,38.5],zoom:2.9})"); await pg.wait_for_timeout(5000); await pg.screenshot(path='r_nation.png')
        await pg.evaluate("document.querySelector('[data-tab=quests]').click();document.querySelector('[data-all]').click()"); await pg.wait_for_timeout(300); await pg.screenshot(path='r_all.png'); print('errors',errs); await b.close()
asyncio.run(main())
