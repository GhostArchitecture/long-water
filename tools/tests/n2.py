import asyncio,json
from playwright.async_api import async_playwright
import importlib.util
src=open('n1.py').read().split('async def main')[0]; exec(src)
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); c=await b.new_context(viewport={'width':402,'height':874}); ph=Phone()
        async def h(r): await (r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html') if r.request.url.endswith('test/') else r.abort())
        await c.route('**/*',h); pg=await c.new_page(); await c.expose_function('__phone',lambda m,o:json.dumps(ph.call(m,json.loads(o)))); await pg.add_init_script(BRIDGE); await pg.goto('https://x.test/'); await pg.wait_for_timeout(23000)
        print('asked for before Begin:',sorted(set(ph.calls))); await pg.click('#go'); await pg.wait_for_timeout(800); print('after Begin:',sorted(set(ph.calls))); await b.close()
asyncio.run(main())
