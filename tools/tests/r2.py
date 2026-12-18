# Restoring a backup combines it with the save on the phone: nothing newer is lost, nothing older is lost. Chrome or WebKit.
import asyncio,json,sys,os
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome';APP='/home/claude/blueblaze/app/'
# the phone: played after the backup was made
PHONE={'v':1,'xp':12000,'miles':{'2026-12-16':4.0,'2026-12-17':2.0},'found':{'w-Q58904070':'2026-12-17'},'done':{'gate':{'d':'2026-12-17','ok':True}},
 'relics':[{'n':'The Nail of the Third Lock','k':0,'d':'2026-12-17'}],'pilg':{'woodside':{'s':'2027-winter','d':'2026-12-17','n':1}},
 'log':[{'d':'2026-12-17','t':1797550000000,'k':'pilg','n':'Woodside Cemetery & Arboretum','xp':50,'w':'Kept the quiet','c':'garden'}],
 'look':{'dye':'obsidian','set':{},'light':False,'map':'sun','face':'serif','form':'vee','lamp':True,'name':'A Walker'},'climb':40,'cells':{'1:1':'2026-12-17'},'logB':1}
# the backup: older, with things the phone no longer has
BACK={'v':1,'xp':11000,'miles':{'2026-12-15':8.77,'2026-12-16':5.5},'found':{'cut':'2026-12-15'},'done':{'under':{'d':'2026-12-15','ok':False}},
 'relics':[{'n':'The Pin of the Old Weir','k':1,'d':'2026-12-15'}],'pilg':{'jacobs':{'s':'2027-winter','d':'2026-12-15','n':1}},
 'log':[{'d':'2026-12-15','t':1797370000000,'k':'pilg','n':'Jacob’s Church','xp':50,'w':'Kept the quiet','c':'church'}],
 'look':{'dye':'water','set':{},'light':False,'map':'sun','face':'black','form':'blaze','lamp':True,'name':'Old Name'},'climb':90,'cells':{'2:2':'2026-12-15'}}
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];fails=[]
        c=await b.new_context(viewport={'width':402,'height':874},timezone_id='America/New_York')
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(PHONE)))
        await pg.add_init_script("window.__t=[];document.addEventListener('DOMContentLoaded',()=>new MutationObserver(()=>__t.push(document.getElementById('toast').textContent)).observe(document.getElementById('toast'),{childList:true,characterData:true,subtree:true}))")
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:39.515,longitude:-84.405,accuracy:6},timestamp:Date.now()});return 1}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(1500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        await pg.click('[data-tab=rank]');await pg.wait_for_timeout(300)
        # the copy is the whole save
        full=await pg.evaluate("JSON.stringify(__lw.S)");check('backup copies the whole save',all(k in json.loads(full) for k in ['found','done','relics','pilg','log','look','cells']))
        x0=json.loads(full)['xp'];await pg.fill('#pack',json.dumps(BACK));await pg.click('#load');await pg.wait_for_timeout(600)
        S=await pg.evaluate("__lw.S")
        check('xp: the higher',S['xp']==max(x0,11000) and x0>=12000,[x0,S['xp']])
        check('miles: each day the higher',S['miles']=={'2026-12-15':8.77,'2026-12-16':5.5,'2026-12-17':2.0},S['miles'])
        check('seals from both',set(S['found'])>={'w-Q58904070','cut'},S['found'])
        check('errands from both',set(S['done'])>={'gate','under'},list(S['done']))
        check('relics from both',{r['n'] for r in S['relics']}>={'The Nail of the Third Lock','The Pin of the Old Weir'})
        check('pilgrimages from both',set(S['pilg'])>={'woodside','jacobs'},S['pilg'])
        check('journal from both',{v['n'] for v in S['log']}>={'Woodside Cemetery & Arboretum','Jacob’s Church'},len(S['log']))
        check('ground and climb kept',set(S['cells'])>={'1:1','2:2'} and S['climb']==90)
        check('the phone keeps its own look and name',S['look']['name']=='A Walker' and S['look']['dye']=='obsidian',S['look']['name'])
        t=' / '.join(await pg.evaluate('__t'));check('says nothing was lost','Nothing was lost' in t,t)
        # restoring the same backup again changes nothing
        await pg.click('[data-tab=rank]');await pg.fill('#pack',json.dumps(BACK));await pg.evaluate('__t.length=0');await pg.click('#load');await pg.wait_for_timeout(600)
        t=' / '.join(await pg.evaluate('__t'));S2=await pg.evaluate("__lw.S")
        check('a second restore adds nothing','holds nothing' in t and S2['xp']==S['xp'] and len(S2['log'])==len(S['log']),t)
        # and after a reload it is all still there
        await pg.reload();await pg.wait_for_timeout(500);S3=await pg.evaluate("JSON.parse(localStorage.getItem('longwater.v1'))")
        check('saved',set(S3['found'])>={'w-Q58904070','cut'} and set(S3['pilg'])>={'woodside','jacobs'})
        # a fresh phone: the backup comes back whole
        await pg.evaluate("localStorage.clear()");c2=await b.new_context(viewport={'width':402,'height':874});await c2.route('**/*',h);q=await c2.new_page()
        await q.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:39.515,longitude:-84.405,accuracy:6},timestamp:Date.now()});return 1}")
        await q.goto('https://x.test/');await q.wait_for_timeout(500);await q.click('#go');await q.wait_for_timeout(1200);await q.click('[data-tab=rank]')
        await q.fill('#pack',full);await q.click('#load');await q.wait_for_timeout(600);F=await q.evaluate("__lw.S")
        check('fresh phone gets everything back',F['xp']==x0 and 'w-Q58904070' in F['found'] and 'woodside' in F['pilg'] and F['look']['name']=='A Walker',F['xp'])
        check('no page errors',not errs,errs[:3])
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
