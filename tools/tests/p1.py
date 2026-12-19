# Pilgrimages: the list, the reader, a bearing, entering quiet ground (camera down, no notices), the honour,
# the journal line written only after leaving, once a season; the mound's ring and no Climb; hours. Chrome or WebKit.
import asyncio,json,subprocess,sys,hashlib,os,math
from datetime import datetime,timezone,timedelta
from playwright.async_api import async_playwright
os.makedirs('/tmp/cache',exist_ok=True);ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome'
APP=os.environ.get('APP','/home/claude/blueblaze/app/')
PG=json.load(open(APP+'pilgrims.json'));SITE={s['id']:s for s in PG['sites']}
EST=timezone(timedelta(hours=-5))
def mv(lat,lng,m,b):return lat+math.degrees(m*math.cos(math.radians(b))/6371008),lng+math.degrees(m*math.sin(math.radians(b))/6371008/math.cos(math.radians(lat)))
def dist(a,b):
    e=math.radians(b[1]-a[1])*6371008*math.cos(math.radians(a[0]));n=math.radians(b[0]-a[0])*6371008;return math.hypot(e,n)
def brg(a,b):
    e=math.radians(b[1]-a[1])*math.cos(math.radians(a[0]));n=math.radians(b[0]-a[0]);return math.degrees(math.atan2(e,n))%360
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']));errs=[];fails=[]
        W=SITE['woodside'];start=mv(W['lat'],W['lng'],1300,200)   # outside the cemetery, to the south-west
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2,timezone_id='America/New_York')
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('/')[-1] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            if not u.startswith('http'):return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200') and 'routed-foot' not in u:open(t+'.h','w').write(x)
            else:x=open(t+'.h').read()
            x=x.split(' ',1)
            try:await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception:await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '')[:300]))
        # Saturday 19 December 2026, 2 pm in Ohio: every site but the churches' Sunday rule is open
        T0=datetime(2026,12,19,14,0,tzinfo=EST);await pg.clock.set_system_time(T0)
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read())
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:%f,longitude:%f,accuracy:6,altitude:null,altitudeAccuracy:null},timestamp:Date.now()});return 1};navigator.geolocation.getCurrentPosition=()=>{}"%start)
        await pg.add_init_script("window.__toasts=[];document.addEventListener('DOMContentLoaded',()=>new MutationObserver(()=>{const e=document.getElementById('toast');if(e&&e.style.opacity==='1')__toasts.push(e.textContent)}).observe(document.getElementById('toast'),{attributes:true,childList:true,characterData:true,subtree:true}))")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(600);await pg.click('#go');await pg.wait_for_timeout(2500)
        clock={'t':int(T0.timestamp()*1000),'at':start}
        async def walk(to,step=9,alt=None,acc=6):
            a=clock['at'];d=dist(a,to);n=max(1,math.ceil(d/step));bb=brg(a,to)
            for i in range(1,n+1):
                q=mv(a[0],a[1],d*i/n,bb);clock['t']+=6000
                await pg.evaluate("f=>__lw.onFix(f)",{'lat':q[0],'lng':q[1],'acc':acc,'t':clock['t'],'alt':(alt(i,n) if alt else None),'altAcc':(4 if alt else None)})
            clock['at']=to
            await pg.clock.set_system_time(datetime.fromtimestamp(clock['t']/1000,EST));await pg.wait_for_timeout(250)
        def check(name,ok,extra=''):
            print(('PASS ' if ok else 'FAIL ')+name,extra);
            if not ok:fails.append(name)
        st=lambda js:pg.evaluate(js)
        check('pilgrimages loaded',await st('__lw.PG&&__lw.PG.sites.length')==14)
        # the Errands page and the reader
        await pg.click('[data-tab=quests]');await pg.wait_for_timeout(400)
        await st("[...document.querySelectorAll('h3')].find(x=>x.textContent==='Pilgrimages').scrollIntoView()");await pg.screenshot(path=f'p_{ENG}_list.png')
        txt=await pg.inner_text('#page');check('Errands lists pilgrimages','Woodside Cemetery' in txt.split('Places chosen by hand')[1][:600],txt.split('Places chosen by hand')[1][:200].replace('\n',' | '))
        await pg.click('[data-pgall]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'p_{ENG}_all.png')
        allt=await pg.inner_text('#read');check('all fourteen, by category',all(k in allt for k in ['Garden cemeteries','Churches, from the street','Earthworks and village sites','Veterans']) and allt.count('Kept this season')==0)
        await pg.click('#close');await pg.click('[data-pg=woodside]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'p_{ENG}_read.png')
        rt=await pg.inner_text('#read');check('reader: frame, record, honour, hours, conduct','The Order claims nothing here' in rt and 'Earnshaw and Punshon' in rt and 'Soldiers Circle' in rt and 'Open now' in rt and 'Touch nothing' in rt,rt[:160].replace('\n',' | '))
        await pg.click('[data-go="pg-woodside"]');await pg.wait_for_timeout(500)
        check('bearing taken',await st('__lw.S.active')=='pg-woodside',await st("document.getElementById('qsub').textContent"))
        # the camera is allowed outside
        await pg.click('#arbtn');await pg.wait_for_timeout(400);check('camera opens outside the grounds',await st("!document.getElementById('ar').hidden"))
        # walk in by the south gate side, toward the Soldiers Circle
        g=W['grounds'];edge=min(g,key=lambda q:dist(start,(q[1],q[0])));inside=mv(edge[1],edge[0],60,brg((edge[1],edge[0]),(W['lat'],W['lng'])))
        await walk((edge[1],edge[0]));n0=len(await st('__toasts'));await walk(inside)
        hs=await st("[__lw.hush&&__lw.hush.id,document.body.classList.contains('hush'),document.getElementById('ar').hidden,document.getElementById('arbtn').disabled,document.getElementById('arbtn').textContent,document.getElementById('qname').textContent,document.getElementById('qsub').textContent,document.getElementById('turn').textContent]")
        check('quiet ground on entering',hs[0]=='woodside' and hs[1] and hs[2] and hs[3],str(hs))
        await pg.screenshot(path=f'p_{ENG}_quiet.png')
        xp0=await st('__lw.S.xp');cells0=await st("Object.keys(__lw.S.cells||{}).length")
        await walk((W['lat'],W['lng']+.0001))
        pend=await st('__lw.S.pgPend');check('honour taken in silence',bool(pend) and pend['id']=='woodside' and await st('__lw.S.active') is None,str(pend))
        check('no notices inside',len(await st('__toasts'))==n0,str((await st('__toasts'))[n0:]))
        check('no first-foot scoring inside',await st("Object.keys(__lw.S.cells||{}).length")==cells0)
        check('journal not yet written',not any(v['k']=='pilg' for v in await st('__lw.S.log||[]')))
        tt=await st("document.getElementById('turn').textContent");check('card says kept, written on leaving','written in the journal once you leave' in tt,tt)
        await pg.screenshot(path=f'p_{ENG}_kept.png')
        check('camera button disabled inside',await st("document.getElementById('arbtn').disabled&&document.getElementById('ar').hidden"))
        # leave
        await walk(start)
        lg=await st("[(__lw.S.pilg||{}).woodside,(__lw.S.log||[])[0],__lw.hush,__lw.S.pgPend]")
        check('journal written after leaving',lg[0] and lg[0]['s']=='2027-winter' and lg[1]['k']=='pilg' and lg[1]['w']=='Kept the quiet' and lg[2] is None and lg[3] is None,str(lg[:2]))
        tl=(await st('__toasts'))[n0:];check('one notice after leaving',any('Pilgrimage kept: Woodside' in x for x in tl),str(tl))
        # once a season
        await walk((W['lat'],W['lng']+.0001));check('not taken twice in a season',not await st('__lw.S.pgPend') and (await st('__lw.S.pilg.woodside'))['n']==1)
        await walk(start)
        # the mound: approach from Mound Road, nothing on the steps, no Climb in the park
        M=SITE['miamisburg'];r=M['ring'];south=mv(r[0],r[1],420,180)
        clock['t']+=3600_000;await pg.evaluate("f=>__lw.onFix(f)",{'lat':south[0],'lng':south[1],'acc':6,'t':clock['t']});clock['at']=south
        await walk(mv(r[0],r[1],170,180));await pg.wait_for_timeout(3000);await pg.screenshot(path=f'p_{ENG}_map.png')
        mk=await st("(()=>{const m=[...document.querySelectorAll('[aria-label^=\"Pilgrimage:\"]')];const e=m.find(x=>/Miamisburg/.test(x.getAttribute('aria-label')));const r=e&&e.getBoundingClientRect();return[m.length,e?[Math.round(r.x),Math.round(r.y),e.className]:null,__lw.map&&__lw.map.getZoom().toFixed(1),__lw.map&&JSON.stringify(__lw.map.getCenter())]})()")
        check('all fourteen marked on the map',mk[0]==14,str(mk))
        await st(f"__lw.map.jumpTo({{center:[{r[1]},{r[0]}],zoom:16.4,pitch:40}})");await pg.wait_for_timeout(3500);await pg.screenshot(path=f'p_{ENG}_mapm.png')
        await walk(mv(r[0],r[1],90,180))
        check('honour at the base ring',(await st('__lw.S.pgPend') or {}).get('id')=='miamisburg')
        cl0=await st('__lw.S.climb||0')
        await walk((r[0],r[1]),step=6,alt=lambda i,n:200+i*1.5)    # up the steps, gaining height
        top=await st("[__lw.hush&&__lw.hush.id,__lw.S.climb||0]")
        check('on the mound: quiet and no Climb',top[0]=='miamisburg' and abs(top[1]-cl0)<1e-6,str(top)+' climb before '+str(cl0))
        await walk(south)
        lg=await st("(__lw.S.log||[])[0]");check('mound journal line',lg['k']=='pilg' and lg['w']=='Kept the path',str(lg))
        await st("delete __lw.S.pilg.miamisburg");clock['t']+=600_000
        await pg.evaluate("f=>__lw.onFix(f)",{'lat':r[0],'lng':r[1],'acc':6,'t':clock['t']});clock['at']=(r[0],r[1])
        await walk(mv(r[0],r[1],30,90),step=10)
        check('only on the mound: no honour',await st('__lw.S.pgPend') is None,str(await st('[__lw.S.pgPend,__lw.hush&&__lw.hush.id]')))
        await walk(mv(r[0],r[1],420,0));await st("__lw.S.pilg.miamisburg={s:__lw.season(),d:'2026-12-19',n:1}")
        await pg.click('[data-tab=codex]');await pg.wait_for_timeout(300);await pg.click('[data-journal]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'p_{ENG}_journal.png')
        jt=await pg.inner_text('#read');check('journal shows pilgrimages','Pilgrimage. Kept the path' in jt and 'Pilgrimage. Kept the quiet' in jt,jt[:220].replace('\n',' | '))
        await pg.click('#close')
        # hours: a church on Sunday morning, and after dark
        J=SITE['jacobs'];far=mv(J['lat'],J['lng'],300,90)
        sun=datetime(2026,12,20,10,0,tzinfo=EST);clock['t']=int(sun.timestamp()*1000);await pg.clock.set_system_time(sun)
        await pg.evaluate("f=>__lw.onFix(f)",{'lat':far[0],'lng':far[1],'acc':6,'t':clock['t']});clock['at']=far
        await walk((J['lat']-.0002,J['lng']))
        ct=await st("[__lw.hush&&__lw.hush.id,__lw.S.pgPend,document.getElementById('turn').textContent]")
        check('church closed on Sunday morning',ct[0]=='jacobs' and ct[1] is None and 'Closed now' in ct[2],str(ct))
        await pg.screenshot(path=f'p_{ENG}_closed.png')
        await walk(far)
        nt=datetime(2026,12,21,21,0,tzinfo=EST);clock['t']=int(nt.timestamp()*1000);await pg.clock.set_system_time(nt)
        await walk((J['lat']-.0002,J['lng']));check('church closed after dark',await st('__lw.S.pgPend') is None);await walk(far)
        day=datetime(2026,12,22,13,0,tzinfo=EST);clock['t']=int(day.timestamp()*1000);await pg.clock.set_system_time(day)
        await walk((J['lat']-.0002,J['lng']));check('church open on a weekday afternoon',(await st('__lw.S.pgPend') or {}).get('id')=='jacobs')
        await walk(far)
        # opening times read correctly
        oh=await st("(()=>{const S=__lw.PG.sites,f=(id,iso)=>__lw.pgOpen(S.find(s=>s.id===id),Date.parse(iso)).open;return[f('fortancient','2026-12-21T12:00:00-05:00'),f('fortancient','2026-12-23T12:00:00-05:00'),f('woodland','2026-12-23T18:30:00-05:00'),f('woodland','2027-07-07T18:30:00-04:00'),f('sunwatch','2026-12-22T12:00:00-05:00'),f('sunwatch','2026-12-19T12:00:00-05:00'),f('springgrove','2026-12-19T07:30:00-05:00')]})()")
        check('hours: Fort Ancient Mon shut, Wed open; Woodland 6:30 pm winter shut, summer open; SunWatch Tue shut, Sat open; Spring Grove 7:30 shut',oh==[False,True,False,True,False,True,False],str(oh))
        print('season of 2026-12-18:',await st("__lw.season('2026-12-18')"),'| of 2027-03-01:',await st("__lw.season('2027-03-01')"))
        # nothing generated in the grounds: no Reach seal offered inside any of them
        ins=await st("__lw.PG.sites.flatMap(s=>__lw.RX.seals.filter(x=>Math.abs(x.lat-s.lat)<.05&&__lw.wild&&false))")
        bad=await st("(()=>{const PG=__lw.PG;const inside=(p,o)=>{let k=false;for(let i=0,j=o.length-1;i<o.length;j=i++){const[a,b]=o[i],[c,d]=o[j];if((b>p.lat)!==(d>p.lat)&&p.lng<(c-a)*(p.lat-b)/(d-b)+a)k=!k}return k};return __lw.RX.seals.concat(__lw.RX.relics).filter(x=>PG.sites.some(s=>Array.isArray(s.grounds)&&inside(x,s.grounds))).map(x=>x.name)})()")
        print('Reach seals or relics standing inside pilgrimage grounds (hidden in play):',bad)
        await pg.click('[data-tab=map]');await pg.wait_for_timeout(300);await pg.click('#keyb');await pg.wait_for_timeout(400)
        await st("[...document.querySelectorAll('#read h3')].find(x=>x.textContent==='Pilgrimages').scrollIntoView()");await pg.screenshot(path=f'p_{ENG}_key.png')
        check('key has pilgrimages','A pilgrimage, chosen by hand' in await pg.inner_text('#read'))
        await pg.click('#close')
        check('no page errors',not errs,str(errs[:3]))
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
