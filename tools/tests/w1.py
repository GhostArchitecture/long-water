# The Character tab: the walker draws, turns and walks; appearance changes and persists; gear layers by slot and anchor. Chrome or WebKit.
import asyncio,json,sys,os
from playwright.async_api import async_playwright
ENG=sys.argv[1] if len(sys.argv)>1 else 'chrome';APP='/home/claude/blueblaze/app/'
# trial gear, for the engine only: a hat on the head, a cloak on the body (behind in front view), a staff in the hand
HAT={'id':'t-hat','n':'Trial hat','slot':'head','tier':2,'pal':{'1':'#2A1A10','2':'#6E4A2A','3':'#9A6E40','4':'#C8A060'},'layers':{
 'f':[0,-3,["....11111111111.....","...1333333333331....","...1322222222231....","11111111111111111111","12222222222222222221","11111111111111111111"],'h'],
 'b':[0,-3,["....11111111111.....","...1333333333331....","...1222222222221....","11111111111111111111","12222222222222222221","11111111111111111111"],'h'],
 's':[0,-3,["......111111111.....",".....13333333331....",".....12222222221....","..111111111111111111","..122222222222222221","..111111111111111111"],'h']}}
CAPE={'id':'t-cape','n':'Trial cloak','slot':'cloak','tier':4,'pal':{'1':'#200C14','2':'#5A1E36','3':'#8A2E52','4':'#C9A040'},'layers':{
 'f':[1,0,["..1111111111111111111...",".133333333333333333331..",".1322222222222222222231.","1322222222222222222222231","1222222222222222222222221"][:4]+["1"+"2"*22+"1"]*14+["1"*24],'u'],
 'b':[1,0,["..1111111111111111111...",".133333333333333333331..",".1322222222222222222231."]+["1"+"2"*22+"1"]*16+["1"*24],'o'],
 's':[2,0,["....11111111..........",".....13333331........."]+["...1222222221........."]*14+["...1111111111........."],'u']}}
for k in ('f','b'):CAPE['layers'][k][2]=[r[:24].ljust(24,'.') for r in CAPE['layers'][k][2]]
STAFF={'id':'t-staff','n':'Trial staff','slot':'weapon','tier':5,'pal':{'1':'#1A1006','2':'#6A4A22','3':'#A07838','4':'#E8E0F0','5':'#9A70E0'},'layers':{
 'f':[-1,-16,[".141.","14541",".141.","..1..",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".131.",".121.",".121.",".121.",".121.",".121.","..1.."],'h'],
 's':[-1,-16,[".141.","14541",".141.","..1..",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".131.",".121.",".121.",".121.",".121.",".121.","..1.."],'h'],
 'b':[-1,-16,[".141.","14541",".141.","..1..",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".121.",".131.",".121.",".121.",".121.",".121.",".121.","..1.."],'u']}}
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if ENG=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome'));errs=[];fails=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:39.515,longitude:-84.405,accuracy:6},timestamp:Date.now()});return 1}")
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(1500)
        def check(n,ok,x=''):
            print(('PASS ' if ok else 'FAIL ')+n,x)
            if not ok:fails.append(n)
        check('five tabs',await pg.evaluate("document.querySelectorAll('#tabs button').length")==5)
        await pg.click('[data-tab=walker]');await pg.wait_for_timeout(700);await pg.screenshot(path=f'w_{ENG}_tab.png')
        t=await pg.inner_text('#page');check('tab shows walker, slots, wardrobe',all(k in t for k in ['Change appearance','Head','Body','Cloak','Boots','Weapon','Trinket','Mythic','1 in 4,096']),t[:120].replace('\n',' | '))
        drawn=await pg.evaluate("(()=>{const c=document.getElementById('wcan'),d=c.getContext('2d').getImageData(0,0,48,48).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n})()")
        check('the figure is drawn',drawn>500,drawn)
        a=await pg.evaluate("document.getElementById('wcan').toDataURL()");await pg.wait_for_timeout(300);b2=await pg.evaluate("document.getElementById('wcan').toDataURL()")
        check('it walks',a!=b2)
        await pg.click('#wcan');await pg.wait_for_timeout(50);await pg.click('#wstep');await pg.wait_for_timeout(300);check('turns and stands still',await pg.evaluate("document.getElementById('wstep').textContent")=='Walk')
        await pg.click('#wlook');await pg.wait_for_timeout(400);await pg.screenshot(path=f'w_{ENG}_look.png')
        for k,v in [('hair','locs'),('skin','8'),('hairc','9'),('beard','goatee'),('body','2'),('shirt','5')]:
            await pg.click(f'[data-wk="{k}"][data-wv="{v}"]');await pg.wait_for_timeout(120)
        W=await pg.evaluate("__lw.S.walker");check('appearance changes',W=={'body':'2','skin':8,'hair':'locs','hairc':9,'eyes':0,'beard':'goatee','shirt':5,'legs':0},W)
        await pg.screenshot(path=f'w_{ENG}_look2.png');await pg.click('#close');await pg.wait_for_timeout(200)
        # trial gear through the real slots and wardrobe
        await pg.evaluate("g=>{for(const it of g)__lw.GEAR[it.id]=it;const S=__lw.S;S.ward={have:{'t-hat':{n:2,d:'2026-12-18'},'t-cape':{n:1,d:'2026-12-18'},'t-staff':{n:1,d:'2026-12-18'}},worn:{}}}",[HAT,CAPE,STAFF])
        await pg.click('[data-tab=quests]');await pg.click('[data-tab=walker]');await pg.wait_for_timeout(300)
        for slot,iid in [('head','t-hat'),('cloak','t-cape'),('weapon','t-staff')]:
            await pg.click(f'.slot[data-slot={slot}]');await pg.wait_for_timeout(250);await pg.click(f'[data-wear="{iid}"]');await pg.wait_for_timeout(200)
            if slot=='weapon':await pg.screenshot(path=f'w_{ENG}_slot.png')
            await pg.click('#close');await pg.wait_for_timeout(150)
        check('gear worn',await pg.evaluate("__lw.S.ward.worn")=={'head':'t-hat','cloak':'t-cape','weapon':'t-staff'})
        await pg.click('#wstep');await pg.wait_for_timeout(500);await pg.screenshot(path=f'w_{ENG}_geared.png')
        # draw every direction and frame with gear, to a strip for the eye
        await pg.evaluate("""(()=>{const c=document.createElement('canvas');c.width=48*20;c.height=48;const g=c.getContext('2d');let n=0;for(const d of 'fbew')for(let f=0;f<5;f++){g.putImageData(__lw.avFrame(__lw.S.walker,__lw.S.ward.worn,d,f),n*48,0);n++}window.__strip=c.toDataURL()})()""")
        import base64;open(f'w_{ENG}_strip.png','wb').write(base64.b64decode((await pg.evaluate('__strip')).split(',')[1]))
        await pg.click('.slot[data-slot=head]');await pg.wait_for_timeout(200);await pg.click('[data-wear=""]');await pg.wait_for_timeout(200);await pg.click('#close')
        check('taken off','head' not in await pg.evaluate("__lw.S.ward.worn"))
        await pg.reload();await pg.wait_for_timeout(600);sv=await pg.evaluate("JSON.parse(localStorage.getItem('longwater.v1'))")
        check('kept after reload',sv['walker']['hair']=='locs' and sv['ward']['worn'].get('cloak')=='t-cape' and sv['ward']['have']['t-hat']['n']==2)
        check('no page errors',not errs,errs[:3])
        print('RESULT',ENG,'fails:',fails);await b.close()
asyncio.run(main())
