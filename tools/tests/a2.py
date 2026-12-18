# Tam Hollis's arc: offered only inside the Fall-Line Water, in order, first errand opens on the crate verdict; walked and given a verdict
import asyncio,json,sys,os
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
async def page(p,lat,lng):
    b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[]
    c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
    async def h(r):
        u=r.request.url
        if u.startswith('https://x.test/'):
            n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
            return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
        await r.abort()
    await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{lat},longitude:{lng},accuracy:6}},timestamp:Date.now()}});return 1}}")
    await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(2500)
    return b,pg,errs
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,x)
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b,pg,errs=await page(p,39.7589,-84.1916)
        o=await pg.evaluate("[__lw.waterNow(),__lw.offered().map(e=>e.id)]");check('in Ohio, no Fall-Line errands',o[0]=='05' and not any(x in o[1] for x in ['fall','grain','second']),o);await b.close()
        b,pg,errs=await page(p,35.9447,-78.1102)
        o=await pg.evaluate("[__lw.waterNow(),__lw.offered().map(e=>e.id)]");check('at Spring Hope, Tam’s first errand leads',o[0]=='03' and o[1][0]=='fall',o)
        t=await pg.evaluate("(()=>{const e=__lw.ERR.find(x=>x.id==='fall'),a=e.open;__lw.S.verd={crate:{o:1,d:'2026-12-18'}};const b=e.open;__lw.S.verd={};return[a.slice(0,40),b.slice(0,60)]})()")
        check('the first errand opens on the crate verdict',t[0].startswith('Tam Hollis, porter') and t[1].startswith('Tam Hollis left the warm crate'),t)
        await pg.evaluate("__lw.S.done.fall={d:__lw.S.day,ok:true}");o=await pg.evaluate("__lw.offered().map(e=>e.id)");check('then the second, in order',o[0]=='grain',o)
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300);await pg.click('[data-tale=fall]');await pg.wait_for_timeout(300)
        n=await pg.evaluate("document.querySelectorAll('#read [data-verd]').length");check('its verdict waits in the tale',n==3,n)
        await pg.click('[data-verd="fall:1"]');await pg.click('[data-verd="fall:1"]');await pg.wait_for_timeout(300)
        r=await pg.inner_text('#read');check('the verdict is made','Only what went over' in r and 'Court of the Razor approves' in r,r[:120].replace('\n',' | '))
        await pg.screenshot(path=f'a2_{ENG}.png')
        check('no page errors',not errs,errs[:3]);await b.close()
    print('RESULT',ENG,'fails:',fails)
asyncio.run(main())
