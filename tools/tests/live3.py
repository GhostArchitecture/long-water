import asyncio,json,subprocess
from playwright.async_api import async_playwright
U='https://ghostarchitecture.github.io/long-water/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2,geolocation={'latitude':39.5155,'longitude':-84.3983,'accuracy':6},permissions=['geolocation'])
        async def h(r):
            q=r.request
            x=subprocess.run(['curl','-s','-L','--max-time','25','-o','/tmp/b.bin','-w','%{http_code} %{content_type}',q.url],capture_output=True,text=True).stdout.split(' ',1)
            try: await r.fulfill(status=int(x[0]) or 502,body=open('/tmp/b.bin','rb').read(),headers={'content-type':x[1] if len(x)>1 else '','access-control-allow-origin':'*'})
            except Exception as e: await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        save=json.loads(open('/home/claude/blueblaze/starter.txt').read()); save.pop('look',None)
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.goto(U,timeout=60000); print('title',await pg.title()); await pg.click('#go')
        for i in range(60):
            await pg.wait_for_timeout(1000)
            if await pg.evaluate('!!__lw.mapOK'): print('map up after',i+1,'s'); break
        print('older save kept:',await pg.evaluate("document.getElementById('rankbox').innerText.replace(/\\n/g,' ')")); await pg.wait_for_timeout(4000); await pg.screenshot(path='live3.png'); print('errors',errs); await b.close()
asyncio.run(main())
