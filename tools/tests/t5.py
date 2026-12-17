import asyncio,json,datetime
from playwright.async_api import async_playwright
SRC='/home/claude/blueblaze/app/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,geolocation={'latitude':39.5150,'longitude':-84.4050,'accuracy':6},permissions=['geolocation'],timezone_id='America/New_York')
        logs=[];cache={}
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'): return await r.fulfill(path=SRC,content_type='text/html')
            if u not in cache:
                pr=await asyncio.create_subprocess_exec('curl','-sS','-m','25','--compressed','-D','/dev/stderr',u,stdout=-1,stderr=-1); o,e=await pr.communicate(); st=0;H={}
                for blk in e.decode(errors='ignore').replace('\r','').split('\n\n'):
                    if blk.startswith('HTTP/') and 'established' not in blk: L=blk.split('\n'); st=int(L[0].split()[1]); H={k.lower():v for k,v in(x.split(': ',1) for x in L[1:] if ': ' in x)}
                for k in('content-encoding','content-length','transfer-encoding'):H.pop(k,None)
                cache[u]=(st,H,o)
            st,H,o=cache[u]
            try: await (r.fulfill(status=st,headers=H,body=o) if st else r.abort())
            except Exception: pass
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:logs.append('PAGE '+str(e)[:300])); pg.on('console',lambda m:logs.append(m.text[:200]) if m.type=='error' else None)
        save=json.loads(open('/home/claude/blueblaze/starter.txt').read()); save.update(found={'cut':'2026-12-17'},done={'gate':{'d':'2026-12-17','ok':True},'under':{'d':'2026-12-17','ok':False}},relics=[{'n':'The Key of Cold Hands','k':1,'d':'2026-12-17'}],paint=0)
        await pg.clock.install(time=datetime.datetime(2026,12,17,15,30,tzinfo=datetime.timezone.utc))
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.goto('https://x.test/'); await pg.click('#go'); await pg.clock.resume()
        for i in range(30):
            await pg.wait_for_timeout(700)
            if await pg.evaluate('__lw.mapOK'): break
        print('map',await pg.evaluate('__lw.mapOK'))
        await pg.wait_for_timeout(3500); await pg.screenshot(path='d_water_map.png')
        await pg.click('[data-tab=rank]'); await pg.wait_for_timeout(300); await pg.screenshot(path='d_order.png')
        await pg.click('#works'); await pg.wait_for_timeout(300); await pg.screenshot(path='d_works1.png')
        await pg.fill('#nm','Walker'); await pg.click('#nmb'); await pg.wait_for_timeout(200)
        for d in('obsidian','astro','deepwater','acid','sunset'):
            await pg.click(f'[data-look=dye][data-v={d}]'); await pg.wait_for_timeout(250); await pg.evaluate("document.getElementById('read').scrollTop=0"); await pg.wait_for_timeout(3900 if d=='obsidian' else 100); await pg.screenshot(path=f'd_{d}.png')
            print(d,await pg.evaluate("JSON.stringify(__lw.C)"))
        await pg.click('[data-look=dye][data-v=obsidian]'); await pg.evaluate("document.getElementById('read').scrollTop=620"); await pg.wait_for_timeout(200); await pg.screenshot(path='d_works2.png')
        # tuning with an unreadable choice
        await pg.evaluate("""()=>{const i=document.querySelector('[data-col=flame]');i.value='#22222a';i.dispatchEvent(new Event('input',{bubbles:true}))}"""); print('nudge:',await pg.inner_text('#nudge'),await pg.evaluate('__lw.C.flame')); 
        await pg.evaluate("""()=>{const i=document.querySelector('[data-col=ground]');i.value='#f4ead2';i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))}"""); await pg.wait_for_timeout(200); await pg.evaluate("document.getElementById('read').scrollTop=0"); await pg.screenshot(path='d_light.png'); print('light ground nudge:',await pg.inner_text('#nudge'))
        await pg.click('[data-look=reset]'); await pg.click('#close'); 
        for t in('codex','quests','rank'): await pg.click(f'[data-tab={t}]'); await pg.wait_for_timeout(250); await pg.screenshot(path=f'd_o_{t}.png')
        await pg.click('[data-tab=map]'); await pg.wait_for_timeout(3000); await pg.screenshot(path='d_o_map.png')
        for hr,n in((12.75,'dawn'),(26.5,'night')):
            await pg.clock.set_system_time(datetime.datetime(2026,12,17,tzinfo=datetime.timezone.utc)+datetime.timedelta(hours=hr)); await pg.evaluate('__lw.dress()'); await pg.wait_for_timeout(2500); await pg.screenshot(path=f'd_o_{n}.png'); print(n,await pg.evaluate("__lw.C.deep+' '+__lw.C.bone"))
        await pg.reload(); await pg.wait_for_timeout(500); await pg.screenshot(path='d_gate.png'); print('kept',await pg.evaluate("JSON.stringify(__lw.S.look)")); print('errors',logs[:8]); await b.close()
asyncio.run(main())
