import asyncio,json,subprocess,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        for f in('index.html',):
            b=await p.webkit.launch(); logs=[]
            c=await b.new_context(viewport={'width':402,'height':812},geolocation={'latitude':39.5155,'longitude':-84.3983,'accuracy':6},permissions=['geolocation']); seen=[]
            async def h(r):
                u=r.request.url
                if u.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/'+f,content_type='text/html')
                seen.append(u.split('?')[0][:90]); t=f'/tmp/b{len(seen)}.bin'
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode().split(' ',1)
                try: await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
                except Exception as e: await r.abort()
            await c.route(lambda u:u.startswith('http'),h); pg=await c.new_page(); pg.on('console',lambda m:logs.append(m.text[:160])); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)[:160]))
            await pg.goto('https://x.test/'); await pg.click('#go'); up=None
            for i in range(25):
                await pg.wait_for_timeout(1000)
                if await pg.evaluate('!!__lw.mapOK'): up=i+1; await pg.wait_for_timeout(5000); await pg.screenshot(path='live4.png'); break
            print(f,'| map up after',up,'| requests',len(seen),[s for s in seen if 'routed-foot' not in s][:8],'|',logs[:5]); await b.close()
asyncio.run(main())
