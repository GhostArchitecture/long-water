# A Round with the phone locked for long stretches: fixes arrive only now and then
import asyncio,json,math,os
from playwright.async_api import async_playwright
exec(open('n1.py').read().split('async def main')[0])
async def run(b,rid,every_m,speed,label):
    ph=Phone(); ph.allow=False
    c=await b.new_context(viewport={'width':402,'height':874})
    async def h(r):
        u=r.request.url
        if u.endswith('test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
        if 'atlas.json' in u: return await r.fulfill(path='/home/claude/blueblaze/app/atlas.json',content_type='application/json')
        await r.abort()
    errs=[]; await c.route('**/*',h); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    await c.expose_function('__phone',lambda m,o:json.dumps(ph.call(m,json.loads(o)))); await pg.add_init_script(BRIDGE); await pg.goto('https://x.test/'); await pg.wait_for_timeout(500); await pg.click('#go'); await pg.wait_for_timeout(300)
    ring=await pg.evaluate("id=>__lw.ringOf(__lw.AT.r[id])",rid); pts=[]
    for a,z in zip(ring,ring[1:]):
        d=math.hypot((z['lng']-a['lng'])*85800,(z['lat']-a['lat'])*111195); n=max(1,round(d/8)); pts+=[(a['lat']+(z['lat']-a['lat'])*i/n,a['lng']+(z['lng']-a['lng'])*i/n,d/n) for i in range(n)]
    pts+=pts[:12]; t=1797500000000; fix=lambda p:pg.evaluate(f"__fire('fix',{{lat:{p[0]},lng:{p[1]},acc:6,t:{t}}})")
    await fix(pts[0]); await pg.wait_for_timeout(700); await pg.evaluate("id=>{__lw.S.round={id,hit:[]}}",rid); t+=1000; await fix(pts[0]); await pg.wait_for_timeout(100); x0=await pg.evaluate('__lw.S.xp'); gone=0; sent=0
    for p in pts[1:]:
        gone+=p[2]; t+=int(p[2]/speed*1000)
        if gone>=every_m:
            gone=0; sent+=1; await fix(p); await pg.wait_for_timeout(60)
            if await pg.evaluate("!__lw.S.round"): break
    await fix(pts[-1]); await pg.wait_for_timeout(300)
    print(f"{label}: fixes sent {sent} | gates {await pg.evaluate('__lw.S.round?__lw.S.round.hit.length:null')} of {await pg.evaluate('id=>__lw.gates(__lw.AT.r[id]).length',rid)} | closed {await pg.evaluate('JSON.stringify(Object.keys(__lw.S.rounds))')} | XP +{await pg.evaluate('__lw.S.xp')-x0} | errors {errs}"); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch()
        await run(b,'sharon-woods.sharon-lake-trail',8,1.4,'screen on, a fix every 8 m')
        await run(b,'sharon-woods.sharon-lake-trail',500,1.4,'phone locked, a fix every 500 m at walking pace')
        await run(b,'sharon-woods.sharon-lake-trail',500,9,'same fixes at 20 mph (bike or cart): must stay shut')
        await b.close()
asyncio.run(main())
