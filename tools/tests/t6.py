import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto('https://x.test/'); await pg.click('#practice'); await pg.wait_for_timeout(5500)
        await pg.click('[data-tab=rank]'); await pg.click('#works'); await pg.click('[data-look=dye][data-v=obsidian]'); await pg.click('#close'); await pg.click('[data-tab=map]'); await pg.click('#arbtn')
        for _ in range(60):
            await pg.wait_for_timeout(300)
            if await pg.evaluate('!!__lw.near'): break
        for f in('blaze','obelisk','arch','twin','ring','ghost'):
            await pg.evaluate(f"__lw.S.look.form='{f}';__lw.dress()"); await pg.wait_for_timeout(250); await pg.screenshot(path=f'f_{f}.png')
        print('look kept from practice:',await pg.evaluate("JSON.parse(localStorage.getItem('longwater.v1')).look.dye"),'| practice miles leaked:',await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('longwater.v1')).miles)"),'| errors',errs); await b.close()
asyncio.run(main())
