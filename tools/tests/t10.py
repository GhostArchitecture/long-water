import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        src=open('/home/claude/blueblaze/app/index.html',encoding='utf-8').read()
        src=src.replace('env(safe-area-inset-top,0px)','59px').replace('env(safe-area-inset-top)','59px')
        for n,(w,hh) in enumerate([(375,667),(390,844),(402,874),(440,956)]):
            for face in('black','serif'):
                c=await b.new_context(viewport={'width':w,'height':hh},device_scale_factor=1)
                async def h(r):
                    if r.request.url.startswith('https://x.test/'): return await r.fulfill(body=src,content_type='text/html; charset=utf-8')
                    await r.abort()
                await c.route('**/*',h); pg=await c.new_page()
                await pg.add_init_script("localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps({**json.loads(open('/home/claude/blueblaze/starter.txt').read()),'look':{'dye':'obsidian' if face=='serif' else 'water','set':{},'light':False,'map':'sun','face':face,'form':'vee','lamp':True,'name':'Walker'}})))
                await pg.goto('https://x.test/'); await pg.wait_for_timeout(300)
                print(w,hh,face,'lettering top',await pg.evaluate("Math.round(Math.min(...[...document.querySelectorAll('#inst text')].map(t=>t.getBoundingClientRect().top)))"),'title lines',await pg.evaluate("Math.round(document.querySelector('#gate h1').getBoundingClientRect().height/parseFloat(getComputedStyle(document.querySelector('#gate h1')).fontSize)*10)/10"),'scrolls by',await pg.evaluate("document.getElementById('gate').scrollHeight-innerHeight"))
                await pg.screenshot(path=f'y_{w}_{face}.png'); await c.close()
        await b.close()
asyncio.run(main())
