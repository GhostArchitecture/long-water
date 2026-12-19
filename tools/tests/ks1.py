# Keepsakes of the Reaches: one per Reach, 1 in 8 caches opened inside it, the log by Water and subregion, titles, merge
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
LAT,LNG=36.1386,-78.8442
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,str(x)[:300])
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[]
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
        r=await pg.evaluate("""(async()=>{const L=__lw;await L.ksLoad();const K=L.KS,h=L.reachNow(),it=L.ksIt(h);
          let hits=0;const S=L.S;S.ward=S.ward||{have:{},worn:{}};for(let i=0;i<4000;i++){S.ward.ks={};if(L.ksRoll('c'+i))hits++}S.ward.ks={};
          return{n:K.items.length,held:K.items.filter(x=>x[0].slice(0,2)>'18').length,h,it:it&&{nm:it.nm,line:it.line,found:it.found,pal:it.pal.length,g:it.g.length},rate:hits/4000}})()""")
        check('a keepsake for each of 1,788 Reaches, none in the held Waters',r['n']==1788 and r['held']==0,r)
        check('the Reach you stand in has its keepsake',bool(r['it']) and r['it']['g']==16 and r['it']['pal']==5,r)
        check('about one cache in eight holds it',0.10<r['rate']<0.15,r['rate'])
        q=await pg.evaluate("""(()=>{const L=__lw,S=L.S;let i=0,a=null;for(;i<500;i++){S.ward.ks={};a=L.ksRoll('d'+i);if(a)break}
          let again=null;for(let j=i+1;j<i+400&&!again;j++)again=L.ksRoll('d'+j);
          let k=0;for(;k<500;k++){S.ward.ks={};if(L.ksRoll('etest'+k))break}S.ward.ks={};S.bank={};S.earned={};S.eday=null;L.bank('test'+k,'Test feat');L.openEarned();
          return{a:a&&a.id,h:L.reachNow(),again,k,found:Object.keys(S.ward.ks)}})()""")
        check('the roll is fixed by the cache and gives the Reach underfoot',q['a']==q['h'],q)
        check('a Reach gives its keepsake once',q['again'] is None,q)
        t=await pg.inner_text('#read');check('an earned cache shows it beside the roll','Also in the cache' in t and q['found']==[q['h']],t[-260:].replace('\n',' | '))
        px=await pg.evaluate("(()=>{const c=document.querySelector('#read canvas[data-ks]');const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n})()")
        check('its icon is drawn',px>200,px)
        await pg.evaluate("__lw.readLog()");await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        check('the log counts keepsakes by Water','Keepsakes of the Reaches' in t and '1 of 1,788' in t and 'The Fall-Line Water' in t,re.findall(r'Keepsakes.{0,200}',t.replace('\n',' | '))[:1])
        await pg.click('[data-ksw="03"]');await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        n=await pg.evaluate("document.querySelectorAll('#read [data-ksi]').length")
        check('a Water page by subregion with every keepsake',n==196 and 'keepsakes found' in t,(n,t[:200].replace('\n',' | ')))
        await pg.click(f'[data-ksi="{q["h"]}"]');await pg.wait_for_timeout(200);t=await pg.inner_text('#read')
        check('a found keepsake reads its line and where it was last seen','Order lore, not record' in t and 'The keepsake of the' in t,t[:300].replace('\n',' | '))
        z=await pg.evaluate("""(()=>{const L=__lw,S=L.S,h4=L.reachNow().slice(0,4);for(const x of L.KS.items)if(x[0].startsWith(h4))S.ward.ks[x[0]]={d:'2026-12-19'};const t=L.ksTitles();L.bearTitle(t[0]);
          const m=L.merge({at:1,ward:{have:{},worn:{},ks:{'01010002':{d:'2026-01-02'}}}},{at:2,ward:{have:{},worn:{},ks:{'01010003':{d:'2026-01-03'}},title:'x'}});
          return{t,title:S.ward.title,mk:Object.keys(m.ward.ks),mt:m.ward.title}})()""")
        check('a whole subregion earns a title you can bear',len(z['t'])==1 and z['t'][0].startswith('Keeper of the ') and z['title']==z['t'][0],z)
        check('two saves keep every keepsake',sorted(z['mk'])==['01010002','01010003'] and z['mt']=='x',z)
        await pg.click('#close');await pg.click('[data-tab=walker]');await pg.wait_for_timeout(400);t=await pg.inner_text('#page')
        check('the Character page shows the borne title',z['title'] in t,t[:200].replace('\n',' | '))
        check('no page errors',not errs,errs[:3])
        await b.close()
    sys.exit(1 if fails else 0)
asyncio.run(main())
