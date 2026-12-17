# The App Store build's save, against a stand-in for the phone: an app that can be deleted, an iCloud that answers late, and Apple Health
import asyncio,json,time
from playwright.async_api import async_playwright
BK=json.loads(open('backup.txt').read()); AT=(39.40,-84.28)
BRIDGE="""(()=>{const subs={};window.__fire=(e,d)=>(subs[e]||[]).forEach(f=>f(d));window.Capacitor={isNativePlatform:()=>true,nativePromise:(p,m,o)=>window.__phone(m,JSON.stringify(o||{})).then(r=>{r=JSON.parse(r);if(r.__no)throw{message:r.__no};return r}),nativeCallback:(p,m,o,cb)=>{(subs[o.eventName]=subs[o.eventName]||[]).push(cb)}}})()"""
class Phone:
    def __init__(s): s.local='';s.cloud='';s.late=0;s.health={};s.extra=0;s.allow=True;s.calls=[];s.writes=[]
    def call(s,m,o):
        s.calls.append(m)
        if m=='readSave':
            if s.late>0: s.late-=1; return {'local':s.local,'cloud':''}
            return {'local':s.local,'cloud':s.cloud}
        if m=='writeSave':
            if 'local' in o: s.local=o['local']
            if 'cloud' in o: s.cloud=o['cloud']; s.writes.append(json.loads(o['cloud']))
            return {}
        if m=='eraseSave': s.local=s.cloud=''; return {}
        if m=='walked':
            if not s.allow: return {'any':False,'days':{},'fresh':0,'now':time.time()*1000}
            f=s.extra; s.extra=0; return {'any':True,'days':{d:v for d,v in s.health.items() if d>=o['from']},'fresh':f,'now':time.time()*1000}
        if m=='glance': s.glance=o; return {}
        if m=='snap': return {**o['to'],'distance':12}
        if m=='route':
            P=o['points']; return {'routes':[{'distance':1700,'geometry':{'coordinates':[[q['lng'],q['lat']] for q in P]},'legs':[{'steps':[{'distance':850,'name':'','maneuver':{'type':'depart','modifier':'straight'}},{'distance':850,'name':'Example Street','maneuver':{'type':'turn','modifier':'left'}},{'distance':0,'name':'','maneuver':{'type':'arrive','modifier':'straight'}}]}]}]}
        return {}
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); errs=[]; web=[]
        async def launch(ph):
            c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2,is_mobile=True,has_touch=True)
            async def h(r):
                u=r.request.url
                if u.startswith('https://x.test/'):
                    if 'vendor' in u: web.append(u.split('/')[-1])
                    return await (r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html') if u.endswith('test/') else r.abort())
                web.append(u[:60]); await r.abort()
            await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
            await c.expose_function('__phone',lambda m,o:json.dumps(ph.call(m,json.loads(o)))); await pg.add_init_script(BRIDGE); await pg.goto('https://x.test/'); await pg.wait_for_timeout(700); return c,pg
        async def go(pg): await pg.click('#go'); await pg.wait_for_timeout(400); await pg.evaluate(f"__fire('north',{{off:11.5}});__fire('fix',{{lat:{AT[0]},lng:{AT[1]},acc:6,t:Date.now()}})"); await pg.wait_for_timeout(900)
        st="JSON.stringify({xp:__lw.S.xp,mi:+Object.values(__lw.S.miles).reduce((a,b)=>a+b,0).toFixed(2),name:__lw.S.look&&__lw.S.look.name,dye:__lw.S.look&&__lw.S.look.dye,since:__lw.S.since,relics:__lw.S.relics.length,done:Object.keys(__lw.S.done)})"
        day=await (await b.new_page()).evaluate("new Date(Date.now()-5*36e5).toLocaleDateString('en-CA')")
        ph=Phone(); ph.health={**BK['miles']}
        # 1 new app, no iCloud copy: paste the web backup once
        c,pg=await launch(ph); await go(pg); await pg.click('[data-tab=rank]'); await pg.fill('#pack',json.dumps(BK)); await pg.click('#load'); await pg.wait_for_timeout(800); print('1 pasted once      ',await pg.evaluate(st)); await pg.evaluate("__lw.S.relics.push({n:'The Bell of Still Water',k:0,d:'2026-12-17'});__lw.S.done.gate={d:'2026-12-17',ok:true}")
        await pg.wait_for_timeout(61000); await pg.evaluate("document.querySelector('[data-tab=map]').click()"); await pg.evaluate(f"__fire('fix',{{lat:{AT[0]},lng:{AT[1]},acc:6,t:Date.now()}})"); await pg.wait_for_timeout(900)
        print('  miles in the iCloud copy:',any('miles' in w or 'xpf' in w for w in ph.writes),'| iCloud XP',json.loads(ph.cloud)['xp'],'| bytes',len(ph.cloud)); await pg.click('[data-tab=rank]'); await pg.evaluate("document.getElementById('sheet').scrollTop=820"); await pg.wait_for_timeout(200); await pg.screenshot(path='n_save.png'); await c.close()
        print('  widget told:',getattr(ph,'glance',None))
        # 2 reopened
        c,pg=await launch(ph); print('2 reopened         ',await pg.evaluate(st)); await c.close(); x0=json.loads(ph.cloud)['xp']
        # 3 app deleted, 4 miles walked meanwhile, reinstalled, iCloud answers on the third try
        ph.local=''; ph.late=2; ph.health[day]=round(ph.health.get(day,0)+4,2); ph.extra=4; n=len(ph.writes)
        c,pg=await launch(ph); print('3 reinstalled, early',await pg.evaluate(st),'| blank written over iCloud:',len(ph.writes)>n); await go(pg); await pg.wait_for_timeout(4200); await pg.evaluate("document.querySelector('[data-tab=map]').click()"); print('  after iCloud      ',await pg.evaluate(st)); 
        await pg.evaluate("Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))"); await pg.wait_for_timeout(1500); s3=json.loads(await pg.evaluate(st)); print('  after Health      ',s3,'| XP gained',s3['xp']-x0,'(4 mi walked)')
        for _ in range(3): await pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); await pg.wait_for_timeout(500)
        print('  paid once only    ',json.loads(await pg.evaluate(st))['xp']==s3['xp']); await pg.click('[data-tab=rank]'); await pg.wait_for_timeout(300); await pg.screenshot(path='n_back.png')
        # errands laid by Apple routes
        await pg.click('[data-tab=quests]'); await pg.click('[data-err]'); await pg.click('[data-lay]'); await pg.wait_for_selector('[data-take]',timeout=15000); await pg.click('[data-take]'); await pg.wait_for_timeout(900); print('4 errand',(await pg.inner_text('#turn')),'| native calls',sorted(set(ph.calls)),'| volunteer server used:',any('routed-foot' in w for w in web))
        # 5 erase
        await pg.click('[data-tab=rank]'); await pg.click('#erase'); await pg.click('#erase'); await pg.wait_for_timeout(1500); print('5 erased           ',await pg.evaluate(st),'| iCloud empty',ph.cloud==''); await c.close()
        # 6 Health refused: GPS counts instead
        q=Phone(); q.allow=False; c,pg=await launch(q); await go(pg)
        for k in range(1,8): await pg.evaluate(f"__fire('fix',{{lat:{AT[0]+k*.0002},lng:{AT[1]},acc:6,t:Date.now()+{k*20000}}})"); await pg.wait_for_timeout(80)
        print('6 Health refused, GPS miles:',json.loads(await pg.evaluate(st))['mi']); await c.close()
        print('other web requests',sorted(set(web))[:4],'| errors',errs); await b.close()
asyncio.run(main())
