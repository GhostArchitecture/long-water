import asyncio,json,re
from playwright.async_api import async_playwright
src=open('/home/claude/blueblaze/app/index.html',encoding='utf-8').read()
i=src.index('const STOPS'); m=re.search(r"lat:([\d.]+),lng:(-[\d.]+)",src[i:]); LA,LN=float(m[1]),float(m[2])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,geolocation={'latitude':LA-0.00012,'longitude':LN,'accuracy':6},permissions=['geolocation'])
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto('https://x.test/')
        # squeeze test: pretend the phone has a notch
        await pg.evaluate("S=>0",0); await pg.click('#go'); await pg.wait_for_timeout(1500)
        async def face(h): await pg.evaluate("h=>__lw.onOri({alpha:(360-h)%360,beta:88,gamma:0,webkitCompassHeading:(h+5)%360})",h)
        print('in reach of',await pg.evaluate('__lw.near&&__lw.near.name'))
        await pg.click('#arbtn'); await pg.wait_for_timeout(300)
        for name,hd in(('right of it',60),('left of it',300),('behind',180)):
            for _ in range(12): await face(hd); await pg.wait_for_timeout(50)
            await pg.wait_for_timeout(2200); print(name,'-> lit:',await pg.evaluate('JSON.stringify(__lw.S.found)')); await pg.screenshot(path=f'x_{hd}.png')
        # sweep past quickly: crossing the V for under 1.4 s must not light
        for hd in range(60,-61,-8): await face(hd%360); await pg.wait_for_timeout(40)
        await pg.wait_for_timeout(1800); print('swept past -> lit:',await pg.evaluate('JSON.stringify(__lw.S.found)'))
        for _ in range(12): await face(0); await pg.wait_for_timeout(50)
        await pg.wait_for_timeout(300); await pg.screenshot(path='x_0.png'); await pg.wait_for_timeout(2000); print('faced and held -> lit:',await pg.evaluate('JSON.stringify(__lw.S.found)'),'| errors',errs); await b.close()
        # opening screen at several phone sizes
asyncio.run(main())
