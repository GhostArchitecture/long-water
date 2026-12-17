import asyncio
from playwright.async_api import async_playwright
code=open('backup.txt').read()
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); errs=[]
        c=await b.new_context(viewport={'width':402,'height':812},device_scale_factor=2,is_mobile=True,has_touch=True,geolocation={'latitude':39.40,'longitude':-84.28,'accuracy':6},permissions=['geolocation'])
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('https://x.test/'); await pg.click('#go'); await pg.wait_for_timeout(600); await pg.click('[data-tab=rank]')
        # as a phone would paste it, with stray blank lines around it
        await pg.fill('#pack','\n'+code+'\n'); await pg.click('text=Load it'); await pg.wait_for_timeout(500)
        print((await pg.inner_text('.who')).replace('\n',' | ')); await pg.reload(); await pg.wait_for_timeout(400); print('after reopening:',(await pg.inner_text('#gate')).split('\n')[:6]); await pg.click('#go'); await pg.wait_for_timeout(500); await pg.click('[data-tab=rank]'); print((await pg.inner_text('.who')).replace('\n',' | '),'|',await pg.evaluate("[...document.querySelectorAll('#page p')].map(p=>p.innerText).find(t=>/miles in all/.test(t))")); print('errors',errs); await b.close()
asyncio.run(main())
