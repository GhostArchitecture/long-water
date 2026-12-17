import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto('https://x.test/'); await pg.click('#practice'); await pg.wait_for_timeout(600)
        await pg.click('[data-tab=quests]'); await pg.click('[data-err=under]'); await pg.click('[data-lay]:not([data-long])'); await pg.wait_for_selector('[data-take]'); await pg.click('[data-take]')
        for n in range(9):
            for _ in range(90):
                await pg.wait_for_timeout(500)
                if await pg.evaluate('!!__lw.near'): break
            print(n,await pg.evaluate('__lw.near&&__lw.near.name')); 
            if n==0: await pg.screenshot(path='q1.png')
            nm=await pg.evaluate('__lw.near.leg')
            await pg.click('#claim'); await pg.wait_for_timeout(200)
            if await pg.query_selector('[data-ans]'): break
            await pg.click('#close')
        print('question shown',bool(await pg.query_selector('[data-ans]'))); await pg.click('[data-ans="0"]'); await pg.wait_for_timeout(200); await pg.screenshot(path='q2.png'); print(await pg.evaluate('JSON.stringify(__lw.S.done)'),errs); await b.close()
asyncio.run(main())
