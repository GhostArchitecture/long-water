# Water sets: worn pieces fall only inside their Water, the badge comes with every keepsake of it, sets on the Water's page
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/';LAT,LNG=36.1386,-78.8442
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,str(x)[:300])
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if 'cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/' in u:f='/tmp/ml/package/dist/'+u.rsplit('/',1)[1];return await r.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'application/javascript')
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{LAT},longitude:{LNG},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(5000)
        r=await pg.evaluate("""(async()=>{const L=__lw,S=L.S;await L.ksLoad();S.ward=S.ward||{have:{},worn:{}};
          let x1=null;for(let x=0;x<1;x+=0.0005)if(L.ctier(x)===1){x1=x;break}
          const seen=new Set();for(let i=0;i<400;i++){S.ward.have={};const o=L.openRoll({x:x1,u:i/400,th:5});if(o.it)seen.add(o.it.id)}
          S.ward.have={};return{w:L.waterNow(),seen:[...seen]}})()""")
        s=set(r['seen'])
        check('caches in the Fall-Line Water can give its pieces',{'c188','c191'}<=s,r)
        check("never another Water's pieces, never a badge",not ({'c176','c179','c200','c203','c181','c193','c205'}&s),sorted(s))
        q=await pg.evaluate("""(()=>{const L=__lw,S=L.S,h=L.reachNow();S.ward.ks={};for(const x of L.KS.items)if(x[0].startsWith('03')&&x[0]!==h)S.ward.ks[x[0]]={d:'2026-12-19'};
          let it=null;for(let i=0;i<500&&!it;i++)it=L.ksRoll('z'+i);return{it:it&&it.id,badges:(it&&it.badges||[]).map(b=>b.id),have:!!S.ward.have.c193}})()""")
        check('the last keepsake of a Water gives its badge',q['badges']==['c193'] and q['have'],q)
        await pg.evaluate("__lw.readLog()");await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        check('the main log still counts the original sets',re.search(r'\d+ of 175 pieces found',t) is not None,t[:120].replace('\n',' | '))
        await pg.click('[data-ksw="03"]');await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        n=await pg.evaluate("document.querySelectorAll('#read [data-logit]').length")
        check('the Water page shows its set',('Fall-Line Porters' in t) and n==6 and 'Title earned: Warden of the Fall-Line Water' in t,(n,re.findall(r'Fall-Line Porters.{0,80}',t.replace('\n',' | '))))
        await pg.click('[data-logit="c188"]');await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        check('a set piece says where it falls','only in caches opened inside the Fall-Line Water' in t,t[:200].replace('\n',' | '))
        await pg.click('#close');await pg.evaluate("readLogIt('c193')");await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        check('the badge says how it is given','Given for finding every keepsake of the Fall-Line Water' in t and 'Stepped-stone badge' in t,t[:200].replace('\n',' | '))
        check('no page errors',not errs,errs[:3])
        await b.close()
    sys.exit(1 if fails else 0)
asyncio.run(main())
