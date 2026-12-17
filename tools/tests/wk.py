# every page in Safari's engine at the size of the phone in the recording
import asyncio,json,sys
from playwright.async_api import async_playwright
tag=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); errs=[]
        c=await b.new_context(viewport={'width':402,'height':812},device_scale_factor=2,is_mobile=True,has_touch=True,geolocation={'latitude':39.515,'longitude':-84.405,'accuracy':6},permissions=['geolocation'])
        async def h(r):
            if r.request.url.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
            await r.abort()
        await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        save={**json.loads(open('/home/claude/blueblaze/starter.txt').read()),'look':{'dye':'obsidian','set':{},'light':False,'map':'sun','face':'serif','form':'vee','lamp':True,'name':'A Walker'},'done':{'gate':{'d':'2026-12-16','ok':True},'under':{'d':'2026-12-16','ok':False}},'found':{'cut':'2026-12-16'},'relics':[{'n':'The Nail of the Third Lock','k':0,'d':'2026-12-16'}]}
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.goto('https://x.test/'); await pg.wait_for_timeout(500); n=0
        async def shot(k):
            await pg.wait_for_timeout(250); await pg.screenshot(path=f'k_{tag}_{k}.png')
            big=await pg.evaluate("""()=>[...document.querySelectorAll('svg')].filter(s=>s.checkVisibility&&s.checkVisibility()).map(s=>{const r=s.getBoundingClientRect();return[s.parentElement.className||s.parentElement.id||s.parentElement.tagName,Math.round(r.width),Math.round(r.height)]}).filter((v,i,a)=>a.findIndex(w=>w+''==v+'')==i)""")
            print(k,big)
        await shot('gate'); await pg.click('#go'); await pg.wait_for_timeout(800); await shot('road')
        for t in('quests','codex','rank'):
            await pg.click(f'[data-tab={t}]'); await shot(t)
        await pg.click('#works'); await shot('works'); await pg.evaluate("document.getElementById('read').scrollTop=99999"); await shot('works2'); await pg.click('#close')
        await pg.click('[data-tab=quests]'); await pg.click('[data-err]'); await shot('offer'); await pg.click('#close')
        await pg.click('[data-tab=codex]'); await pg.click('[data-tale]'); await shot('tale'); await pg.click('#close')
        await pg.evaluate("document.querySelector('[data-tab=map]').click()"); await pg.click('#arbtn'); await pg.wait_for_timeout(600); await shot('ar')
        print('errors',errs); await b.close()
asyncio.run(main())
