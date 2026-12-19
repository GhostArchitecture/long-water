# Glass pills: the tab lens follows the tab, section pills jump and follow the scroll, the Back pill closes a reader
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chromium';APP='/home/claude/blueblaze/app/'
GID,GNAME,GLAT,GLNG=None,None,39.7589,-84.1916
LAT,LNG=float(sys.argv[2]) if len(sys.argv)>2 else GLAT,float(sys.argv[3]) if len(sys.argv)>3 else GLNG
async def main():
    fails=[]
    def check(n,ok,x=''):
        print(('PASS ' if ok else 'FAIL ')+n,x)
        if not ok:fails.append(n)
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];asked=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if 'cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/' in u:f='/tmp/ml/package/dist/'+u.rsplit('/',1)[1];return await r.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'application/javascript')
            if 'tiles.openfreemap.org/planet' in u and u.rstrip('/').endswith('planet'):return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'tilejson':'3.0.0','tiles':['https://tiles.openfreemap.org/planet/x/{z}/{x}/{y}.pbf'],'minzoom':0,'maxzoom':14,'vector_layers':[]}))
            m=re.search(r'nearest/v1/foot/(-?[\d.]+),(-?[\d.]+)',u)
            if m:
                asked.append(u);lng,lat=float(m[1]),float(m[2]);far=len(asked)%4==0   # every fourth place is far from any path
                return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'waypoints':[{'distance':900 if far else 12,'location':[lng+0.0001,lat]}]}))
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{LAT},longitude:{LNG},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(3500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        fails=[]
        L="(()=>{const l=document.querySelector('#tabs .lens'),b=document.querySelector('#tabs [aria-current=true]');return[Math.round(parseFloat(l.style.getPropertyValue('--x'))),b.offsetLeft,b.dataset.tab,l.classList.contains('on')]})()"
        await pg.click('[data-tab=quests]');await pg.wait_for_timeout(700);a=await pg.evaluate(L);check('the tab lens sits under Errands',a[0]==a[1] and a[2]=='quests' and a[3],a)
        n=await pg.evaluate("[...document.querySelectorAll('#page .subnav [data-sn]')].map(b=>b.textContent)");check('Errands has its section pills',n[:3]==['Errands','Rounds','Pilgrimages'] and len(n)>=6,n)
        await pg.click('#page .subnav [data-sn="2"]');await pg.wait_for_timeout(1200)
        r=await pg.evaluate("(()=>{const h=[...document.querySelectorAll('#page h3')].find(h=>h.textContent.trim()=='Pilgrimages'),bar=document.querySelector('#page .subnav');return[Math.round(h.getBoundingClientRect().top-bar.getBoundingClientRect().bottom),document.querySelector('#page .subnav [aria-current=true]').textContent]})()")
        check('a section pill brings its section up under the pills',0<=r[0]<=40 and r[1]=='Pilgrimages',r)
        await pg.evaluate("(()=>{const sh=document.getElementById('sheet'),h=[...document.querySelectorAll('#page h3')].find(h=>h.textContent.trim()=='Relics near you');sh.scrollTop+=h.getBoundingClientRect().top-document.querySelector('#page .subnav').getBoundingClientRect().bottom-30})()");await pg.wait_for_timeout(500)
        r=await pg.evaluate("document.querySelector('#page .subnav [aria-current=true]').textContent");check('scrolling moves the pill to the section in view',r=='Relics',r)
        await pg.evaluate("document.getElementById('sheet').scrollTop=0");await pg.wait_for_timeout(400)
        r=await pg.evaluate("document.querySelector('#page .subnav [aria-current=true]').textContent");check('back at the top, the first pill',r=='Errands',r)
        await pg.click('[data-tab=walker]');await pg.wait_for_timeout(500);a=await pg.evaluate(L);check('the lens slides to Character',a[0]==a[1] and a[2]=='walker',a)
        await pg.click('[data-tab=rank]');await pg.wait_for_timeout(500)
        r=await pg.evaluate("(()=>{const b=document.querySelector('#page .subnav');return b?b.parentElement.id:null})()");check('Order\'s pills sit in the page, not the header',r=='page',r)
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300);r=await pg.evaluate("!!document.querySelector('#page .subnav')");check('a page with one section has no pills',not r)
        await pg.click('[data-courts]');await pg.wait_for_timeout(300);check('the reader opens with a Back pill',await pg.is_visible('#rback'))
        await pg.click('#rback');await pg.wait_for_timeout(300);check('Back closes it',await pg.evaluate("document.getElementById('read').hidden"))
        await pg.click('[data-tab=map]');await pg.wait_for_timeout(400);a=await pg.evaluate(L);check('back on the road, sheet shut, lens on Road',a[2]=='map' and a[0]==a[1] and await pg.evaluate("document.getElementById('sheet').hidden"),a)
        cb=await pg.evaluate("[document.getElementById('card').getBoundingClientRect().bottom,document.getElementById('tabs').getBoundingClientRect().top]");check('the road card clears the pill',cb[0]<=cb[1]-4,cb)
        check('no page errors',not errs,errs[:3]);await b.close();sys.exit(1 if fails else 0)
asyncio.run(main())
