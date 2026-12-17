import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
        async def mk(save=None,**k):
            c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,**k)
            async def h(r):
                if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
                await r.abort()
            await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
            if save: await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
            await pg.goto('https://x.test/'); return c,pg
        base=json.loads(open('/home/claude/blueblaze/starter.txt').read())
        ob={'dye':'obsidian','set':{},'light':False,'map':'sun','face':'serif','form':'vee','lamp':True,'name':'Walker'}
        c,pg=await mk({**base}); await pg.wait_for_timeout(300); await pg.screenshot(path='v_gate_water.png'); await c.close()
        c,pg=await mk({**base,'look':ob},geolocation={'latitude':39.515,'longitude':-84.405,'accuracy':6},permissions=['geolocation']); await pg.wait_for_timeout(300); await pg.screenshot(path='v_gate.png'); await pg.click('#go'); await pg.wait_for_timeout(700)
        await pg.click('[data-tab=rank]'); await pg.wait_for_timeout(200); await pg.evaluate("document.getElementById('sheet').scrollTop=150"); await pg.screenshot(path='v_order.png'); await pg.fill('#fit','3.4'); await pg.click('#fitb'); await pg.wait_for_timeout(4300); await pg.evaluate("document.getElementById('sheet').scrollTop=150"); await pg.wait_for_timeout(100); await pg.screenshot(path='v_full.png')
        await pg.click('#works'); await pg.evaluate("document.getElementById('read').scrollTop=99999"); await pg.wait_for_timeout(200); await pg.screenshot(path='v_works.png'); await c.close()
        c,pg=await mk({**base,'look':ob}); await pg.click('#practice'); await pg.wait_for_timeout(4200); await pg.click('#arbtn'); await pg.wait_for_timeout(800); await pg.screenshot(path='v_far.png')
        for _ in range(200):
            await pg.wait_for_timeout(100)
            if await pg.evaluate('!!__lw.near'): break
        await pg.wait_for_timeout(750); await pg.screenshot(path='v_sight.png'); await pg.wait_for_timeout(2500)
        print('lit by sighting alone:',await pg.evaluate('JSON.stringify(__lw.S.found)'),'| reading open:',await pg.evaluate("!document.getElementById('read').hidden")); await pg.wait_for_timeout(3600)
        n=await pg.evaluate("JSON.stringify(__lw.S.found)"); await pg.wait_for_timeout(1500); print('nothing else lit behind the page:',n==await pg.evaluate("JSON.stringify(__lw.S.found)")); await pg.click('#close')
        # off to one side: must not light
        for _ in range(250):
            await pg.wait_for_timeout(100)
            if await pg.evaluate('!!__lw.near'): break
            if await pg.evaluate("!document.getElementById('read').hidden"): await pg.click('#close')
        nm=await pg.evaluate('__lw.near&&__lw.near.name'); await pg.mouse.move(100,420); await pg.mouse.down(); await pg.mouse.move(360,420,steps=4); await pg.mouse.up(); await pg.wait_for_timeout(2200)
        print('turned away from',nm,'| still unlit:',await pg.evaluate("document.getElementById('read').hidden")); await pg.screenshot(path='v_off.png')
        print('errors',errs); await b.close()
asyncio.run(main())
