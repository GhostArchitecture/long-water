import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':375,'height':812},device_scale_factor=2,geolocation={'latitude':39.515,'longitude':-84.405,'accuracy':6},permissions=['geolocation']); errs=[]
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto('https://x.test/'); await pg.click('#go'); await pg.wait_for_timeout(800)
        await pg.click('[data-tab=rank]'); await pg.click('#works'); await pg.click('[data-look=dye][data-v=astro]'); await pg.fill('#nm','A'*24); await pg.click('#nmb'); await pg.click('#close')
        await pg.fill('#pack',open('/home/claude/blueblaze/starter.txt').read()); await pg.click('#load'); await pg.wait_for_timeout(4200)
        print('after starter code:',await pg.inner_text('#rk'),await pg.evaluate("__lw.S.look.dye"),'| sideways scroll',await pg.evaluate("document.querySelector('#sheet').scrollWidth-document.querySelector('#sheet').clientWidth")); await pg.screenshot(path='w1.png')
        await pg.click('#works'); await pg.evaluate("document.getElementById('read').scrollTop=99999"); await pg.wait_for_timeout(200); await pg.screenshot(path='w2.png'); print('sideways scroll',await pg.evaluate("document.querySelector('#read').scrollWidth-document.querySelector('#read').clientWidth"),errs); await b.close()
asyncio.run(main())
