# Walk to a relic and a seal of the Reach, claim both, open the Reach in the codex. Chrome or WebKit.
import asyncio,json,subprocess,sys,hashlib,os
from playwright.async_api import async_playwright
os.makedirs('/tmp/cache',exist_ok=True);ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome'
APP='/home/claude/blueblaze/app/'
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']));errs=[]
        RX=json.load(open(APP+'reaches.json'));rel=next(x for x in RX['relics'] if x['id']=='relic-Q58904070');seal=next(x for x in RX['seals'] if x['id']=='w-Q58904070')
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2,geolocation={'latitude':rel['lat'],'longitude':rel['lng'],'accuracy':6},permissions=['geolocation'] if ENG!='webkit' else [])
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('/')[-1] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if not u.startswith('http'):return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200') and 'routed-foot' not in u:open(t+'.h','w').write(x)
            else:x=open(t+'.h').read()
            x=x.split(' ',1)
            try:await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception:await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '')[:300]))
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read())
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        if ENG=='webkit':await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{window.__go=(la,ln)=>ok({coords:{latitude:la,longitude:ln,accuracy:6,heading:null,speed:null},timestamp:Date.now()});__go(%f,%f);return 1};navigator.geolocation.getCurrentPosition=(ok)=>ok({coords:{latitude:%f,longitude:%f,accuracy:6},timestamp:Date.now()})"%(rel['lat'],rel['lng'],rel['lat'],rel['lng']))
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(2500);print('RX loaded:',await pg.evaluate('!!__lw.RX'),'pos:',await pg.evaluate('JSON.stringify(__lw.pos)')[:80] if False else '')
        async def go(la,ln):
            if ENG=='webkit':await pg.evaluate(f"__go({la},{ln})")
            else:await c.set_geolocation({'latitude':la,'longitude':ln,'accuracy':6})
            await pg.wait_for_timeout(900)
        await pg.click('[data-tab=quests]');await pg.wait_for_timeout(300);await pg.click('[data-roam]');await pg.wait_for_timeout(500)
        print('roaming:',await pg.evaluate("[__lw.S.roam,__lw.S.active,document.getElementById('qname').textContent,document.getElementById('pick').textContent]"));await pg.screenshot(path=f'j_{ENG}_roam.png')
        await go(rel['lat'],rel['lng']+.00001)
        print('near while roaming:',await pg.evaluate("(__lw.near||{}).id"),'| active',await pg.evaluate('__lw.S.active'))
        st=await pg.evaluate("[__lw.S.xp,__lw.S.relics.length,Object.keys(__lw.S.courts).join(','),document.getElementById('claim').hidden,document.getElementById('claim').textContent,(__lw.near||{}).id]")
        print('at the relic: xp,relics,courts,claim hidden,claim text,near =',st)
        for k in range(2):
            n=await pg.evaluate("(__lw.near||{}).id")
            if not n:break
            await pg.click('#claim');await pg.wait_for_timeout(500);print('  errors so far',errs[:3],'read hidden',await pg.evaluate("document.getElementById('read').hidden"))
            print(' claimed',n,'| reader:',(await pg.inner_text('#read'))[:200].replace('\n',' | '))
            if k==0:await pg.screenshot(path=f'm_{ENG}_relic.png')
            await pg.click('#close');await pg.wait_for_timeout(300);await go(seal['lat'],seal['lng']+.00002)
        await pg.click('#pick');await pg.wait_for_timeout(500);print('bearing taken:',await pg.evaluate("[__lw.S.roam,!!__lw.S.active]"))
        st2=await pg.evaluate("[__lw.S.xp,__lw.S.relics.length,Object.keys(__lw.S.courts).join(','),!!__lw.S.found['relic-Q58904070'],!!__lw.S.found['w-Q58904070']]")
        print('after: xp,relics,courts,relic found,seal found =',st2)
        await go(39.7459,-84.1916);print('stops near Dayton:',await pg.evaluate("__lw.stops().filter(s=>s.court==='reach'||s.court==='relic').map(s=>s.name).join(' / ')"))
        await pg.wait_for_timeout(2500);await pg.screenshot(path=f'm_{ENG}_map.png')
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300)
        await pg.evaluate("[...document.querySelectorAll('h3')].find(x=>/The Reaches/.test(x.textContent)).scrollIntoView()");await pg.screenshot(path=f'm_{ENG}_codex.png')
        print('codex:',(await pg.inner_text('#page')).split('The Reaches')[1][:260].replace('\n',' | '))
        await pg.evaluate("Object.assign(__lw.S,{logB:0,found:{...__lw.S.found,cut:'2026-12-10'},done:{gate:{d:'2026-12-11',ok:true}},relics:[...__lw.S.relics,{n:'A Lesser relic of salt',k:0,d:'2026-12-09'}]})")
        await pg.click('[data-journal]');await pg.wait_for_timeout(500);await pg.screenshot(path=f'j_{ENG}_journal.png')
        print('journal:',await pg.evaluate("[(__lw.S.log||[]).length,(__lw.S.log||[]).slice(0,3).map(v=>v.k+':'+v.n).join(' / '),__lw.S.logB]"))
        await pg.evaluate("document.getElementById('read').scrollTop=900");await pg.wait_for_timeout(300);await pg.screenshot(path=f'j_{ENG}_journal2.png');await pg.click('#close');await pg.wait_for_timeout(200)
        await pg.click('[data-reach="05080002"]');await pg.wait_for_timeout(300);await pg.screenshot(path=f'm_{ENG}_reach.png')
        await pg.click('#close');await pg.click('[data-tab=quests]');await pg.wait_for_timeout(300)
        await pg.evaluate("[...document.querySelectorAll('h3')].find(x=>/Seals of the Reach|Relics of the Reach/.test(x.textContent))?.scrollIntoView()");await pg.screenshot(path=f'm_{ENG}_list.png')
        print('errors',errs);await b.close()
asyncio.run(main())
