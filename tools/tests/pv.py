import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); c=await b.new_context(viewport={'width':402,'height':812},device_scale_factor=2); pg=await c.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x)))
        await c.route('http**',lambda r:r.abort()); await pg.goto('file:///home/claude/send/striddent-v4-preview.html'); await pg.click('#practice'); await pg.wait_for_timeout(1500); await pg.click('[data-tab=quests]'); await pg.wait_for_timeout(300)
        print('rounds listed in practice:',await pg.evaluate("document.querySelectorAll('#page [data-round]').length")); await pg.click('[data-all]'); await pg.wait_for_timeout(300); print('grounds listed:',await pg.evaluate("document.querySelectorAll('#read [data-ground]').length")); await pg.click('#read [data-ground=hueston-woods-state-park]') ; await pg.wait_for_timeout(200); await pg.screenshot(path='pv.png'); print((await pg.inner_text('#read'))[:230].replace('\n',' | ')); print('errors',e); await b.close()
asyncio.run(main())
