# The Spring Hope and drive pack: seals, relics and Reach lore load beside Ohio; a Reach with no lore shows only its name
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
async def run(p,lat,lng,tag):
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
    w=await pg.evaluate("__lw.wild?__lw.wild().map(s=>s.name):null")
    await pg.click('[data-tab=codex]');await pg.wait_for_timeout(400);t=await pg.inner_text('#page')
    i=t.find('The Reaches');print(tag,'| near:',w[:8] if w else w);print(tag,'| codex:',t[i:i+400].replace('\n',' | '))
    await pg.screenshot(path=f'x1_{tag}_{ENG}.png',full_page=True)
    return pg,b,errs
async def main():
    async with async_playwright() as p:
        pg,b,errs=await run(p,35.9447,-78.1102,'springhope')
        await pg.click('[data-reach="03020101"]');await pg.wait_for_timeout(300);rt=await pg.inner_text('#read');print('reader:',rt[:500].replace('\n',' | '));await pg.screenshot(path=f'x1_reach_{ENG}.png');await pg.click('#close')
        await pg.click('[data-reach="05050007"]') if await pg.query_selector('[data-reach="05050007"]') else None;await pg.wait_for_timeout(300)
        rt=await pg.inner_text('#read');print('no-lore reach:',rt[:200].replace('\n',' | '),'| record shown:','On record' in rt)
        print('errors',errs);await b.close()
        pg,b,errs=await run(p,38.3498,-81.6326,'charleston');print('errors',errs);await b.close()
asyncio.run(main())
