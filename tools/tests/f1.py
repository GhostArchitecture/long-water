# The Courts: verdicts that stay made, standing, the compass and its titles, the Glut, one oath and breaking it, merging saves
import asyncio,json,sys,os
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];fails=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:39.7589,longitude:-84.1916,accuracy:6},timestamp:Date.now()});return 1}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(1500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        await pg.evaluate("(()=>{const S=__lw.S,d=S.day;for(const id of ['gate','crate','sound','last','under','pell'])S.done[id]={d,ok:true};S.verd={};S.oath=null;S.broke=null;S.thr={e:0,s:0}})()")
        st0=await pg.evaluate("['water','masks','air','razor'].map(__lw.standing)")
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300)
        t=await pg.inner_text('#page');check('the Codex door to the Courts','The Courts' in t and 'A verdict is waiting' in t)
        await pg.click('[data-tale=gate]');await pg.wait_for_timeout(300)
        n=await pg.evaluate("document.querySelectorAll('#read [data-verd]').length");check('a waiting verdict in the tale, three choices',n==3,n)
        await pg.click('[data-verd="gate:0"]');await pg.wait_for_timeout(150)
        check('one tap decides nothing',await pg.evaluate("!__lw.S.verd.gate"))
        await pg.click('[data-verd="gate:0"]');await pg.wait_for_timeout(300)
        rt=await pg.inner_text('#read');st1=await pg.evaluate("['water','masks','air','razor'].map(__lw.standing)")
        check('the verdict is made and told','Your verdict' in rt and 'Court of Air approves' in rt and 'Court of Water does not' in rt,rt[:160].replace('\n',' | '))
        check('Air rises, Water falls',st1[2]-st0[2]==30 and st1[0]-st0[0]==-15 and st1[1]==st0[1],[st0,st1])
        await pg.screenshot(path=f'f1_{ENG}_verdict.png')
        await pg.evaluate("__lw.verdict('gate',1);__lw.verdict('gate',1)");check('a verdict cannot be remade',await pg.evaluate("__lw.S.verd.gate.o")==0)
        await pg.click('#close');await pg.click('[data-tab=map]');await pg.click('[data-tab=codex]');await pg.wait_for_timeout(200);await pg.click('[data-tale=gate]');await pg.wait_for_timeout(200)
        n=await pg.evaluate("[document.querySelectorAll('#read [data-verd]').length,document.querySelector('#read').innerText.includes('Open it all the way')]");check('the tale remembers it',n==[0,True],n)
        await pg.click('#close')
        # the Glut
        await pg.evaluate("__lw.verdict('crate',2);__lw.verdict('crate',2)");await pg.wait_for_timeout(200)
        g=await pg.evaluate("[__lw.glutN(),__lw.thr(),['water','masks','air','razor'].map(__lw.standing)]")
        check('feeding the Glut: thirty thread, ten less from every Court',g[0]==1 and g[1]==30 and all(g[2][i]==st1[i]-10 for i in range(4)),g)
        await pg.click('#close')
        # the compass and its title
        await pg.evaluate("__lw.verdict('sound',0);__lw.verdict('sound',0)");await pg.click('#close')
        t=await pg.evaluate("[__lw.titleNow(),JSON.stringify(__lw.compass())]");check('two Air verdicts make a Ferryman',t[0]=='Ferryman',t)
        await pg.click('[data-tab=walker]');await pg.wait_for_timeout(300);check('the title on the Character tab','Ferryman' in await pg.inner_text('#page'))
        # swearing: Air is trusted now?
        await pg.evaluate("__lw.verdict('pell',2);__lw.verdict('pell',2)");await pg.click('#close')
        await pg.evaluate("__lw.verdict('last',0);__lw.verdict('last',0)");await pg.click('#close')
        sa=await pg.evaluate("__lw.standing('air')");print('air standing',sa)
        await pg.evaluate("(()=>{for(const id of ['drop','map','pell'])__lw.S.done[id]={d:__lw.S.day,ok:true}})()")
        sa=await pg.evaluate("__lw.standing('air')")
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(200);await pg.click('[data-courts="1"]');await pg.wait_for_timeout(300)
        n=await pg.evaluate("[...document.querySelectorAll('#read [data-swear]')].map(b=>b.dataset.swear)");check('only a trusted Court can be sworn to',(sa>=160)==('air' in n) and 'water' not in n,[sa,n])
        await pg.screenshot(path=f'f1_{ENG}_courts.png',full_page=True)
        await pg.click('[data-swear=air]');await pg.wait_for_timeout(100);check('one tap does not swear',await pg.evaluate("!__lw.S.oath"))
        await pg.click('[data-swear=air]');await pg.wait_for_timeout(300)
        o=await pg.evaluate("[__lw.S.oath&&__lw.S.oath.c,Object.keys(__lw.S.bank||{}).includes('oath:air'),document.querySelectorAll('#read [data-swear]').length]")
        check('sworn to Air, a cache banked, no second oath',o==['air',True,0],o)
        # breaking it
        before=await pg.evaluate("__lw.standing('air')")
        await pg.click('[data-unswear="1"]');await pg.wait_for_timeout(100);await pg.click('[data-unswear="1"]');await pg.wait_for_timeout(300)
        o=await pg.evaluate("[__lw.S.oath,__lw.standing('air'),__lw.S.broke.c]");check('a broken oath costs all standing',o[0] is None and o[1]==0 and o[2]=='air',[before,o])
        await pg.evaluate("__lw.swear('water');__lw.swear('water')");check('no new oath this season',await pg.evaluate("!__lw.S.oath"))
        await pg.click('#close')
        # merge
        m=await pg.evaluate("""__lw.merge({at:2,xp:1,miles:{},verd:{gate:{o:0,d:'2026-12-18'}},oath:{c:'air',d:'2026-12-10'}},{at:1,xp:1,miles:{},verd:{gate:{o:2,d:'2026-12-19'},map:{o:1,d:'2026-12-19'}},broke:{c:'air',s:'2027-winter',pen:100,d:'2026-12-12'}})""")
        check('merge: the first verdict stands, a later broken oath wins',m['verd']['gate']['o']==0 and m['verd']['map']['o']==1 and m['oath'] is None and m['broke']['c']=='air',[m['verd'],m['oath'],m['broke']])
        await pg.reload();await pg.wait_for_timeout(800);sv=await pg.evaluate("JSON.parse(localStorage.getItem('longwater.v1'))")
        check('kept after reload',sv['verd']['gate']['o']==0 and sv['broke']['c']=='air' and len(sv['verd'])==5,list(sv['verd']))
        check('no page errors',not errs,errs[:3])
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
# Court by kind: a lit Reach seal counts toward its Court
async def kinds():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
        c=await b.new_context();pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:35.9447,longitude:-78.1102,accuracy:6},timestamp:Date.now()});return 1}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(2500)
        r=await pg.evaluate("(()=>{const s=__lw.wild().find(x=>x.name==='Spring Hope Historic District');const a=__lw.standing(s.ct);__lw.S.found[s.id]=__lw.S.day;return[s.ct,s.sub,__lw.standing(s.ct)-a]})()")
        print(('PASS' if r[0]=='masks' and 'Kept by the Court of Masks' in r[1] and r[2]==10 else 'FAIL'),'a Reach seal is kept by its Court and counts',r,'errors',errs);await b.close()
asyncio.run(kinds())
