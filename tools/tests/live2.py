import asyncio,subprocess,sys,collections
from playwright.async_api import async_playwright
SRC=sys.argv[1]; OUT=sys.argv[2]; GO=len(sys.argv)>3
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,geolocation={'latitude':39.5150,'longitude':-84.4050,'accuracy':6},permissions=['geolocation'])
        logs=[];cnt=collections.Counter()
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                return await r.fulfill(path=SRC,content_type='text/html')
            pr=await asyncio.create_subprocess_exec('curl','-sS','-m','25','--compressed','-D','/dev/stderr',u,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
            o,e=await pr.communicate(); hd=e.decode(errors='ignore').replace('\r','').split('\n\n')
            H={}; st=0
            for blk in hd:
                if blk.startswith('HTTP/') and 'Connection established' not in blk:
                    L=blk.split('\n'); st=int(L[0].split()[1]); H={k.lower():v for k,v in (x.split(': ',1) for x in L[1:] if ': ' in x)}
            for k in('content-encoding','content-length','transfer-encoding'): H.pop(k,None)
            cnt[(u.split('/')[2],st,'acao='+H.get('access-control-allow-origin','none'))]+=1
            try:
                if st: await r.fulfill(status=st,headers=H,body=o)
                else: await r.abort()
            except Exception: pass
        await c.route('**/*',h); pg=await c.new_page()
        pg.on('console',lambda m:logs.append(m.type+': '+m.text[:300]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:logs.append('PAGE '+str(e)[:300]))
        await pg.goto('https://x.test/'); await pg.click('#go' if GO else '#practice')
        for i in range(40):
            await pg.wait_for_timeout(1000)
            if await pg.evaluate('__lw.mapOK'): print('map ready after',i+1,'s'); break
        await pg.click('[data-tab=quests]')
        for ln in('','1'):
            await pg.click('[data-err=gate]'); await pg.click('[data-lay]'+('[data-long]' if ln else ':not([data-long])')); 
            for i in range(45):
                await pg.wait_for_timeout(1000)
                if await pg.query_selector('[data-take]') or (i>3 and await pg.query_selector('.two')): break
            t=await pg.inner_text('#read'); print('asked','2 mi' if ln else '1 mi','| took',i+1,'s |',[l for l in t.split(chr(10)) if 'miles by' in l or 'loop' in l or 'connection' in l])
            if not ln: await pg.click('#close')
        await pg.click('[data-take]'); await pg.wait_for_timeout(6000); await pg.screenshot(path=OUT); print(await pg.inner_text('#card'))
        for k,v in cnt.items(): print(v,k)
        print('\n'.join(dict.fromkeys(logs))[:2500]); await b.close()
asyncio.run(main())
