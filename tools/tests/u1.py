# Audit: standing holds when a tile is not loaded; each Court keeps its own broken-oath cost; merged saves keep both
import asyncio,sys,os
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[];fails=[]
        c=await b.new_context(viewport={'width':402,'height':874})
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:39.7589,longitude:-84.1916,accuracy:6},timestamp:Date.now()});return 1}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(1500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        r=await pg.evaluate("""(()=>{const L=__lw,S=L.S,d=S.day,st=()=>['water','masks','air','razor'].map(L.standing);S.verd={};S.oath=null;S.broke=null;delete S.pens;S.fct={};
          const a=st();S.found['w-QFAR']=d;S.fct['w-QFAR']='a';const b=st();
          for(const id of ['gate','crate','sound','last','under','pell'])S.done[id]={d,ok:true};
          const hi=['water','masks','air','razor'].map((c,i)=>[c,st()[i]]).sort((x,y)=>y[1]-x[1]);const[c1,c2]=[hi[0][0],hi[1][0]];
          S.oath={c:c1,d};L.unswear();L.unswear();const s1=L.standing(c1);S.oath={c:c2,d};L.unswear();L.unswear();
          const m=L.merge({at:1,found:{},fct:{x:'w'},broke:{c:'air',s:'s',pen:50,d:'2026-01-01'}},{at:2,found:{},fct:{y:'m'},pens:{water:70,air:20}});
          return{air:b[2]-a[2],c1,c2,s1,after:[L.standing(c1),L.standing(c2)],pens:S.pens,oath:S.oath,m:[m.fct,m.pens]}})()""")
        check('a seal lit in a tile that is not loaded still counts',r['air']==10,r['air'])
        check('breaking a second oath leaves the first cost standing',r['after'][0]==r['s1'] and r['s1']<=0 and r['after'][1]<=0 and len(r['pens'])==2,r)
        check('merged saves keep both Courts and the larger cost',r['m']==[{'x':'w','y':'m'},{'air':50,'water':70}],r['m'])
        check('no page errors',not errs,errs);await b.close();sys.exit(1 if fails else 0)
asyncio.run(main())
