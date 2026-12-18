import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        for eng in ['chromium','webkit']:
            b=await (p.webkit.launch() if eng=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[]
            pg=await b.new_page(viewport={'width':402,'height':874},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/avatar/walker.html');await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'/tmp/wk_{eng}_top.png')
            await pg.click('#dice');await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/wk_{eng}_dice.png',full_page=True)
            print(eng,'errors',errs);await b.close()
asyncio.run(main())
