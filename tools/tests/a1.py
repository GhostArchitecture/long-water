# Ground, Order, satchel and charms: a timed walk driven through the game's own fix handler. Chrome or WebKit.
import asyncio,json,subprocess,sys,hashlib,os,math
from playwright.async_api import async_playwright
os.makedirs('/tmp/cache',exist_ok=True);ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome';APP='/home/claude/blueblaze/app/'
TROY=(40.0395,-84.2033)
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']));errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('/')[-1] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if not u.startswith('http'):return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200'):open(t+'.h','w').write(x)
            else:x=open(t+'.h').read()
            x=x.split(' ',1)
            try:await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception:await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '')[:240]))
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read())
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:%f,longitude:%f,accuracy:6,altitude:null,altitudeAccuracy:null,heading:null,speed:null},timestamp:Date.now()});return 1};navigator.geolocation.getCurrentPosition=(ok)=>ok({coords:{latitude:%f,longitude:%f,accuracy:6},timestamp:Date.now()})"%(TROY+TROY))
        toasts=[];await pg.expose_function('__toast',lambda t:toasts.append(t))
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(3000)
        await pg.evaluate("new MutationObserver(()=>{const t=document.getElementById('toast');if(t&&t.textContent)__toast(t.textContent)}).observe(document.body,{subtree:true,childList:true,characterData:true})")
        T=[await pg.evaluate('Date.now()')];at=[TROY[0],TROY[1]];A=[0.0]
        async def fix(la,ln,dt,alt=None,acc=6):
            T[0]+=dt*1000;at[0],at[1]=la,ln
            await pg.evaluate(f"__lw.onFix({{lat:{la},lng:{ln},acc:{acc},t:{T[0]},alt:{'null' if alt is None else alt},altAcc:{'null' if alt is None else 5}}})")
        async def walk(to,pace=1.36,step=15,rise=0.0):
            la,ln=at;d=6371000*math.hypot(math.radians(to[1]-ln)*math.cos(math.radians(la)),math.radians(to[0]-la));n=max(1,int(d/step))
            for i in range(1,n+1):
                A[0]+=rise/n;await fix(la+(to[0]-la)*i/n,ln+(to[1]-ln)*i/n,d/n/pace,alt=A[0] if rise else None)
            await pg.wait_for_timeout(300)
        async def shot(tab,head,name):
            if await pg.evaluate("!document.getElementById('read').hidden"):await pg.click('#close')
            await pg.click(f'[data-tab={tab}]');await pg.wait_for_timeout(400)
            await pg.evaluate(f"[...document.querySelectorAll('#page h3')].find(x=>/{head}/.test(x.textContent))?.scrollIntoView()");await pg.wait_for_timeout(200);await pg.screenshot(path=f'a_{ENG}_{name}.png')
        S=lambda k:pg.evaluate(f"(()=>{{const S=__lw.S;return {k}}})()")
        x0=await S('S.xp')
        # 1 a kilometre east out of Troy, climbing 24 m: first foot, ten steady minutes, height
        await walk((TROY[0],TROY[1]+.0125),rise=24.0)
        print('1 walk: xp +',await S('S.xp')-x0,'| squares',await S('Object.keys(S.cells).length'),'| climb m',round(await S('S.climb||0'),1),'| steady blocks',await S('S.dx.meas'))
        # 2 carry work
        await pg.evaluate("__lw.page('quests')");of=await pg.evaluate("__lw.offers()")
        print('2 offers here:',[(o['it'],o['a']['n'],o['b']['n'],o['mi']) for o in of])
        if not of:
            await walk(TROY);await pg.evaluate("__lw.page('quests')");of=await pg.evaluate("__lw.offers()");print('  offers at the square:',[(o['it'],o['a']['n'],o['b']['n'],o['mi']) for o in of])
        o=None
        for spot in [None,TROY,(39.9926,-84.2042),(40.1489,-84.2422)]:   # here, the square, then south and north along the river
            if spot:await fix(spot[0],spot[1]+.0001,7200);await walk(spot)
            for _ in range(3):
                await pg.evaluate("__lw.page('quests')");of=await pg.evaluate("__lw.offers()")
                if not of:break
                k=of[0]['k'];await pg.evaluate(f"document.querySelector('[data-carry=\"{k}\"]').click()");await pg.wait_for_timeout(4000)
                print('  tried',of[0]['a']['n'],'->',of[0]['b']['n'],'|',toasts[-1])
                if await S('!!S.cgo'):o=of[0];break
            if o:break
        if o:
            await walk((o['a']['lat'],o['a']['lng']));print('  at the origin, near =',await pg.evaluate("(__lw.near||{}).id"),'| button',await pg.inner_text('#claim'))
            await pg.evaluate("document.getElementById('claim').click()");await pg.wait_for_timeout(300);print('  satchel',await S('S.sat.map(s=>s.it+(s.fr?" (fragile)":"")).join()'),'| used',await pg.evaluate('__lw.used()'),'of',await pg.evaluate('__lw.slots()'))
            await shot('quests','The satchel','satchel')
            if o['fr']:
                await fix(at[0]+.002,at[1],10);await fix(at[0]+.002,at[1],10);print('  two fast fixes: cracked =',await S('S.sat[0].cr'))
            x1=await S('S.xp');await walk((o['b']['lat'],o['b']['lng']));print('  at the far place, near =',await pg.evaluate("(__lw.near||{}).id"),'| button',await pg.inner_text('#claim'))
            await pg.evaluate("document.getElementById('claim').click()");await pg.wait_for_timeout(300);print('  handed over: carried',await S('S.carried'),'| satchel',await S('S.sat.length'),'| xp +',await S('S.xp')-x1)
        # 3 keeping an old seal
        await pg.evaluate("__lw.S.found['w-Q28153361']='2026-10-01';delete (__lw.S.kept||{})['w-Q28153361']");await walk(TROY)
        print('3 kept the square:',await S("(S.kept||{})['w-Q28153361']"))
        # 4 the Divide, east of Dayton
        await fix(39.752,-84.155,86400);await walk((39.75,-84.155));x2=await S('S.xp');await walk((39.744,-84.155))
        print('4 divides',await S('JSON.stringify(S.divides)'),'| xp +',await S('S.xp')-x2,'| here',await pg.evaluate("(__lw.basinOf(__lw.pos)||{}).name"))
        # 5 dead reckoning and a clean bearing
        await pg.evaluate("__lw.S.clean=2");print('5 dead reckoning open:',await pg.evaluate("__lw.has('Dead Reckoning')"))
        await pg.evaluate(f"__lw.S.err={{id:'gate',pts:[{{lat:{at[0]+.004},lng:{at[1]}}},{{lat:{at[0]+.004},lng:{at[1]+.005}}},{{lat:{at[0]},lng:{at[1]}}}],leg:0,mi:1,w:0,dr:true}};__lw.S.active=null")
        await fix(at[0],at[1]+.00002,5);await pg.wait_for_timeout(1500);print('  leg target',await S('S.active'),'| route drawn',await pg.evaluate('!!__lw.route'),'| card',(await pg.inner_text('#qsub'))[:60])
        c0=await S('S.clean');await pg.evaluate("__lw.S.err.w=1500;__lw.S.err.asked=1;__lw.answer(0)");print('  clean errands',c0,'->',await S('S.clean'))
        # 6 a charm
        await pg.evaluate("__lw.S.relics.push({n:'The Second Key',k:1,d:'2026-12-17',id:'relic-Q58904070'});__lw.page('codex')")
        await pg.evaluate("document.querySelector('[data-charm=\"relic-Q58904070\"]').click()");print('6 charms',await S('JSON.stringify(S.charms)'))
        await shot('codex','Relics carried','charms')
        # 7 fieldcraft and long sight
        await pg.evaluate("for(let i=0;i<30;i++)__lw.S.cells['9999:'+i]='2026-12-01';for(let i=0;i<10;i++)__lw.S.relics.push({n:'Test '+i,k:0,d:'2026-12-01'})")
        await fix(at[0],at[1]+.00002,5);await pg.wait_for_timeout(1200)
        print('7 fieldcraft',await pg.evaluate("__lw.has('Fieldcraft')"),'| cells layer',await pg.evaluate("!!(__lw.map&&__lw.map.getSource&&__lw.map.getSource('cells'))"),'| long sight',await pg.evaluate("__lw.has('Long Sight')"),'| seals shown',await pg.evaluate('__lw.wild().length'))
        await shot('rank','Body','order1');await shot('rank','Abilities','order2')
        await pg.evaluate("__lw.S.sat=[{k:'x1',a:{q:'Q1',n:'Brukner Park',lat:40.05,lng:-84.24},b:{q:'Q2',n:'Treasure Island Park',lat:40.04,lng:-84.20},it:'A pane of window glass',sz:2,fr:1,cr:0,mi:.9,d:'2026-12-17',until:Date.now()+2*864e5}]");await shot('quests','The satchel','satchel2')
        print('toasts',[t for t in dict.fromkeys(toasts)][:14]);print('errors',errs);await b.close()
asyncio.run(main())
