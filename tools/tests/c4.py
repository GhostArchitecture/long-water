# Caches: walked caches laid with the relics and opened by walking to them (five a day); earned caches banked for first-time deeds
# (three opened a day); the drop table, new pieces first, sealed caches for pieces still being drawn; thread and dyes; the collection log;
# merging saves. Chrome or WebKit.
import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome';APP='/home/claude/blueblaze/app/'
HOME=(39.7589,-84.1916)
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];fails=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            m=re.search(r'routed-foot/nearest/v1/foot/(-?[\d.]+),(-?[\d.]+)',u)
            if m:return await r.fulfill(status=200,content_type='application/json',body=json.dumps({'waypoints':[{'distance':4,'location':[float(m.group(1)),float(m.group(2))]}]}))
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(f"navigator.geolocation.watchPosition=(ok)=>{{ok({{coords:{{latitude:{HOME[0]},longitude:{HOME[1]},accuracy:6}},timestamp:Date.now()}});return 1}}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(1500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        # --- the table: one cache in three holds gear, by tier
        fr=await pg.evaluate("(()=>{const n=[0,0,0,0,0,0,0];for(let i=0;i<2e6;i++){const t=__lw.ctier(Math.random());n[t<0?6:t]++}return n.map(v=>v/2e6)})()")
        want=[1/4,1/16,1/64,1/256,1/1024,1/4096]
        check('tier odds match the table',all(abs(fr[i]-want[i])<max(0.004,want[i]*0.25) for i in range(6)) and abs(fr[6]-(1-sum(want)))<0.005,[round(x,5) for x in fr])
        # --- new pieces first; a full tier gives duplicates and thread
        await pg.evaluate("(()=>{const S=__lw.S;S.ward={have:{},worn:{}};S.thr={e:0,s:0};S.wait=[0,0,0,0,0,0]})()")
        got=await pg.evaluate("(()=>{const o=[];for(let i=0;i<60;i++){const r=__lw.openRoll({x:.2,u:Math.random(),th:7});o.push(r.it&&r.it.id)}return o})()")
        check('sixty commons, no repeats',len(set(got))==60 and all(got),len(set(got)))
        d=await pg.evaluate("(()=>{const r=__lw.openRoll({x:.2,u:.5,th:7});return{dup:r.dup,th:r.th,thr:__lw.thr(),n:__lw.S.ward.have[r.it.id].n}})()")
        check('a common after the set is whole is a duplicate, for thread',d=={'dup':1,'th':20,'thr':20,'n':2},d)
        u=await pg.evaluate("(()=>{const w=__lw.waterNow(),pool=Object.values(__lw.GEAR).filter(i=>(i.tier||0)===1&&!i.earn&&(!i.w||i.w===w)).map(i=>i.id).sort(),r=pool.map(()=>{const a=__lw.openRoll({x:.05,u:.5,th:7});return a.it&&a.it.id}).sort(),full=Object.values(__lw.GEAR).filter(i=>(i.tier||0)===1&&!i.w&&!i.earn).length>=45,b=__lw.openRoll({x:.05,u:.5,th:7});return[r,pool,b.wait,(__lw.S.wait||{})[1],w,full,!!b.th]})()")
        check('every drawn uncommon first (the First Water set too, here in Ohio), then a sealed cache, or thread once every uncommon is drawn',u[0]==u[1] and len(u[1])>=18 and u[4]=='05' and ((u[5] and not u[2] and u[6]) or (not u[5] and u[2]==1 and u[3]==1)),u[2:])
        t=await pg.evaluate("(()=>{const t0=__lw.thr(),r=__lw.openRoll({x:.9,u:.5,th:11});return[r.th,!!r.it,__lw.thr()-t0]})()")
        check('two in three hold thread',t==[11,False,11],t)
        # --- walked caches, laid with the relics on walkable ways
        await pg.evaluate("(()=>{const S=__lw.S;S.ward={have:{},worn:{}};S.thr={e:0,s:0};S.wait=[0,0,0,0,0,0];S.cday=null;S.caches=[];S.drops=[];S.laid=null;__lw.makeDrops()})()")
        for _ in range(40):
            await pg.wait_for_timeout(1000)
            if await pg.evaluate("(__lw.S.caches||[]).length>=3"):break
        cs=await pg.evaluate("__lw.S.caches")
        check('three caches laid',len(cs)==3,len(cs))
        far=await pg.evaluate("(()=>{const d=(a,b)=>{const R=6371008,r=x=>x*Math.PI/180,dl=r(b.lat-a.lat),dg=r(b.lng-a.lng),q=Math.sin(dl/2)**2+Math.cos(r(a.lat))*Math.cos(r(b.lat))*Math.sin(dg/2)**2;return 2*R*Math.asin(Math.sqrt(q))};const S=__lw.S,all=[...S.drops,...S.caches];let m=1e9;for(const a of all)for(const b of all)if(a!==b)m=Math.min(m,d(a,b));return[m,S.caches.every(c=>c.x>=0&&c.x<1&&c.th>=6&&c.th<=14)]})()")
        check('apart from relics and each other, rolls fixed',far[0]>90 and far[1],far)
        await pg.click('[data-tab=quests]');await pg.wait_for_timeout(300);txt=await pg.inner_text('#page')
        check('listed as caches near you','Caches near you' in txt and '0 of 5 opened today' in txt)
        await pg.click('#close') if await pg.is_visible('#close') else None
        # walk to one and open it
        c0=cs[0];x0=c0['x']
        await pg.evaluate(f"__lw.onFix({{lat:{c0['lat']},lng:{c0['lng']},acc:6,t:Date.now()+60000}})");await pg.wait_for_timeout(300)
        nr=await pg.evaluate("__lw.near&&__lw.near.id");check('in reach of the cache',nr==c0['id'],nr)
        await pg.evaluate("__lw.claimNear()");await pg.wait_for_timeout(400)
        st=await pg.evaluate("[__lw.S.cday,(__lw.S.caches||[]).length,(__lw.S.log||[])[0]]")
        check('opened: counted, gone from the map, in the journal',st[0]['n']==1 and st[1]==2 and st[2]['k']=='cache',st)
        rt=await pg.inner_text('#read');await pg.screenshot(path=f'c4_{ENG}_open.png')
        tier=await pg.evaluate(f"__lw.ctier({x0})")
        check('the reveal matches the roll',('Thread' in rt) if tier<0 else ('New to your wardrobe' in rt or 'sealed' in rt),rt[:90].replace('\n',' | '))
        await pg.click('#close')
        # the fifth of the day clears the rest
        await pg.evaluate("(()=>{const S=__lw.S;S.cday={d:S.day,n:4}})()");c1=cs[1]
        await pg.evaluate(f"__lw.onFix({{lat:{c1['lat']},lng:{c1['lng']},acc:6,t:Date.now()+120000}})");await pg.wait_for_timeout(300);await pg.evaluate("__lw.claimNear()");await pg.wait_for_timeout(300)
        check('five a day, then none',await pg.evaluate("[__lw.S.cday.n,(__lw.S.caches||[]).length]")==[5,0])
        await pg.click('#close')
        # --- earned caches: banked for first-time deeds, opened three a day
        await pg.evaluate("(()=>{const S=__lw.S;S.bank={};S.earned={};S.eday=null;const x=S.xp,r=Math.floor(Math.sqrt(x/100))+1;__lw.award((r*r*100-x)+(2*r+1)*100+5)})()")
        bk=await pg.evaluate("Object.keys(__lw.S.bank)");check('a rank up banks one per rank',len(bk)==2 and all(k.startswith('rank') for k in bk),bk)
        await pg.evaluate("__lw.bank(bk0=Object.keys(__lw.S.bank)[0],'again')");check('the same deed banks once',len(await pg.evaluate("Object.keys(__lw.S.bank)"))==2)
        await pg.evaluate("for(let i=0;i<3;i++)__lw.bank('test'+i,'A test deed '+i)")
        await pg.click('[data-tab=walker]');await pg.wait_for_timeout(500);txt=await pg.inner_text('#page')
        check('the tab shows the bank','5 banked' in txt and '3 can be opened today' in txt,txt[txt.find('Caches'):txt.find('Caches')+200].replace('\n',' | '))
        await pg.screenshot(path=f'c4_{ENG}_tab.png',full_page=True)
        for i in range(3):
            await pg.click('#wopen');await pg.wait_for_timeout(300);rt=await pg.inner_text('#read')
            if i==0:check('the reveal names the deed','Earned: Rank' in rt,rt[:80].replace('\n',' | '));await pg.screenshot(path=f'c4_{ENG}_earned.png')
            await pg.click('#close');await pg.wait_for_timeout(200)
        st=await pg.evaluate("[__lw.S.eday.n,Object.keys(__lw.S.bank).length,Object.keys(__lw.S.earned).length]")
        check('three opened, two kept',st==[3,2,3],st)
        check('the button rests until 5 am',await pg.evaluate("document.getElementById('wopen').disabled"))
        await pg.evaluate("__lw.bank(Object.keys(__lw.S.earned)[0],'opened before')");check('an opened deed never banks again',len(await pg.evaluate("Object.keys(__lw.S.bank)"))==2)
        # --- dyes, paid for in thread, two taps to buy
        await pg.evaluate("(()=>{const S=__lw.S;S.ward.have.c1={n:1,d:S.day};S.ward.worn.body='c1';S.thr={e:100,s:0}})()")
        await pg.click('[data-tab=quests]');await pg.click('[data-tab=walker]');await pg.wait_for_timeout(300)
        await pg.click('.slot[data-slot=body]');await pg.wait_for_timeout(300)
        await pg.click('[data-dye=madder]');await pg.wait_for_timeout(150)
        check('one tap does not spend',await pg.evaluate("__lw.S.thr.s")==0)
        await pg.click('[data-dye=madder]');await pg.wait_for_timeout(300)
        st=await pg.evaluate("[__lw.S.thr.s,__lw.S.ward.dye.c1,__lw.S.ward.dyes.c1]");check('dyed for 40 thread',st==[40,'madder',['madder']],st)
        await pg.screenshot(path=f'c4_{ENG}_dye.png')
        px=await pg.evaluate("(()=>{const o=__lw.S.walker||{body:'1',skin:2,hair:'crop',hairc:1,eyes:0,beard:'none',shirt:0,legs:0},a=__lw.avFrame(o,{body:'c1'},'f',0).data,b=__lw.avFrame(o,{body:'c1:madder'},'f',0).data;let n=0;for(let i=0;i<a.length;i+=4)if(a[i]!==b[i]||a[i+1]!==b[i+1])n++;return n})()")
        check('the dye changes the pixels',px>60,px)
        await pg.click('[data-dye=""]');await pg.wait_for_timeout(200);await pg.click('[data-dye=madder]');await pg.wait_for_timeout(200)
        check('an owned dye is free to change back',await pg.evaluate("[__lw.S.thr.s,__lw.S.ward.dye.c1]")==[40,'madder'])
        await pg.click('#close');await pg.wait_for_timeout(200)
        # --- the collection log
        await pg.click('#wlog');await pg.wait_for_timeout(600)
        n=await pg.evaluate("[document.querySelectorAll('#read .ci').length,document.querySelectorAll('#read .ci.got').length,Object.keys(__lw.S.ward.have).filter(k=>__lw.GEAR[k]).length]")
        NG=await pg.evaluate("Object.values(__lw.GEAR).filter(i=>!i.w).length");check('every drawn piece in the log, found ones lit',n[0]==NG and NG>=77 and n[1]==n[2],[n,NG])
        ink=await pg.evaluate("(()=>{let k=0;for(const c of document.querySelectorAll('#read canvas[data-ic]')){const d=c.getContext('2d').getImageData(0,0,44,44).data;let m=0;for(let i=3;i<d.length;i+=4)if(d[i])m++;if(m>6)k++}return k})()")
        check('each piece has an icon',ink==NG,[ink,NG])
        lt=await pg.inner_text('#read');check('sets and counts','The Canal' in lt and 'still being drawn' in lt and 'of 175 pieces found' in lt)
        await pg.screenshot(path=f'c4_{ENG}_log.png',full_page=True)
        await pg.click('.ci.got');await pg.wait_for_timeout(300);await pg.screenshot(path=f'c4_{ENG}_logit.png')
        await pg.click('#wlogb');await pg.wait_for_timeout(300);await pg.click('.ci:not(.got)');await pg.wait_for_timeout(300)
        check('an unfound piece keeps its name',(await pg.inner_text('#read')).startswith('Not yet found'))
        await pg.click('#close')
        # --- merge: an opened deed on one phone stays opened
        m=await pg.evaluate("""__lw.merge({at:2,xp:1,miles:{},bank:{a:{d:'x'},b:{d:'x'}},earned:{},thr:{e:50,s:10},cday:{d:'2026-12-18',n:2},ward:{have:{c1:{n:1,d:'2026-12-18'}},worn:{},dyes:{c1:['weld']}}},
          {at:1,xp:1,miles:{},bank:{c:{d:'y'}},earned:{a:'2026-12-18'},thr:{e:40,s:20},cday:{d:'2026-12-18',n:4},ward:{have:{c2:{n:2,d:'2026-12-17'}},worn:{},dyes:{c1:['madder']}}})""")
        check('merge: banks, thread, day counts, dyes',sorted(m['bank'])==['b','c'] and m['thr']=={'e':50,'s':20} and m['cday']['n']==4 and sorted(m['ward']['dyes']['c1'])==['madder','weld'] and set(m['ward']['have'])=={'c1','c2'},
              [sorted(m['bank']),m['thr'],m['cday'],m['ward']['dyes']])
        # --- kept after reload, and the key shows the mark
        await pg.reload();await pg.wait_for_timeout(800);sv=await pg.evaluate("JSON.parse(localStorage.getItem('longwater.v1'))")
        check('kept after reload',sv['ward']['dye']['c1']=='madder' and sv['eday']['n']==3 and len(sv['bank'])==2 and sv['thr']['s']==40)
        await pg.evaluate("__lw.page&&0");k=await pg.evaluate("document.body.innerHTML.length>0")
        check('no page errors',not errs,errs[:3])
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
