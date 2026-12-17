import asyncio
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},geolocation={'latitude':39.50905,'longitude':-84.40845,'accuracy':6},permissions=['geolocation'])
        errs=[]
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/long-water/'):
                f=u.split('/')[-1] or 'index.html'; return await r.fulfill(path=APP+f,content_type='text/html' if f.endswith('html') else 'application/json')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('https://x.test/long-water/'); await pg.click('#go'); await pg.wait_for_timeout(1500)
        print('fresh:',await pg.inner_text('#rankbox'),await pg.inner_text('#miles'))
        await pg.click('[data-tab=rank]'); await pg.fill('#pack',open('/home/claude/blueblaze/starter.txt').read()); await pg.click('#load'); await pg.wait_for_timeout(300)
        print('starter:',await pg.inner_text('#rankbox'),await pg.inner_text('#miles'))
        await pg.reload(); await pg.click('#go'); await pg.wait_for_timeout(1200); print('after reload:',await pg.inner_text('#rankbox'))
        print('errors',errs); await b.close()
asyncio.run(main())
