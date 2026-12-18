# The chart inside the game: walking zoom, town zoom and region zoom, by day, at dusk and by night
import asyncio,json,subprocess,hashlib,os,sys
from playwright.async_api import async_playwright
import os;APP=os.environ.get('APP','/home/claude/blueblaze/app/');AT=(39.7589,-84.1916)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);errs=[]
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=2)
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=__import__('urllib.parse').parse.unquote(u.split('https://x.test/')[1].split('#')[0].split('?')[0]) or 'index.html';f=APP+n
                ct='text/html' if f.endswith('html') else 'application/x-protobuf' if f.endswith('pbf') else 'font/ttf' if f.endswith('ttf') else 'application/json'
                return await (r.fulfill(path=f,content_type=ct) if os.path.exists(f) else r.fulfill(status=404,body=''))
            if not u.startswith('http'):return await r.continue_()
            t='/tmp/cache/'+hashlib.md5(u.encode()).hexdigest()
            if not os.path.exists(t+'.h'):
                x=(await (await asyncio.create_subprocess_exec('curl','-s','-L','--max-time','25','-o',t,'-w','%{http_code} %{content_type}',u,stdout=subprocess.PIPE)).communicate())[0].decode()
                if x.startswith('200'):open(t+'.h','w').write(x)
            else:x=open(t+'.h').read()
            x=x.split(' ',1)
            try:await r.fulfill(status=int(x[0]) or 502,body=open(t,'rb').read(),headers={'content-type':x[1],'access-control-allow-origin':'*'})
            except Exception:await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('console',lambda m:m.type=='error' and 'Failed to load resource' not in m.text and errs.append(m.text[:200]))
        save=json.loads(open('/home/claude/blueblaze/backup-1217.txt').read())
        await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
        await pg.add_init_script("navigator.geolocation.watchPosition=(ok)=>{ok({coords:{latitude:%f,longitude:%f,accuracy:6,heading:null,speed:null},timestamp:Date.now()});return 1};navigator.geolocation.getCurrentPosition=(ok)=>ok({coords:{latitude:%f,longitude:%f,accuracy:6},timestamp:Date.now()})"%(AT+AT))
        await pg.goto('https://x.test/');await pg.wait_for_timeout(500);await pg.click('#go');await pg.wait_for_timeout(9000)
        await pg.evaluate("__lw.chartTint(1)");await pg.wait_for_timeout(2000);await pg.screenshot(path='r_0.png')
        await pg.click('#fold');await pg.wait_for_timeout(500);print('folded',await pg.evaluate("document.body.classList.contains('fold')+' saved '+__lw.S.fold"));await pg.screenshot(path='r_1.png')
        await pg.click('#restb');await pg.wait_for_timeout(1500);print('rest',await pg.evaluate("[document.body.classList.contains('rest'),getComputedStyle(document.getElementById('card')).display,getComputedStyle(document.getElementById('hud')).display,getComputedStyle(document.getElementById('wake')).display,__lw.map.getPitch()]"))
        await pg.evaluate("__lw.map.jumpTo({zoom:13.5})");await pg.wait_for_timeout(2500);await pg.screenshot(path='r_2.png')
        await pg.evaluate("document.querySelectorAll('.mk')[2]&&document.querySelectorAll('.mk')[2].click()");await pg.wait_for_timeout(800);print('picked in rest, still resting',await pg.evaluate("document.body.classList.contains('rest')"))
        print('gliding at the tap:',await pg.evaluate("(()=>{__lw.map.panBy([0,300],{duration:2500});const m=__lw.map.isMoving();document.getElementById('wake').click();return m})()"))
        for i in range(4):await pg.evaluate("__lw.onFix({lat:39.7590,lng:-84.1917,acc:6,t:Date.now()+%d})"%(9000+i*400));await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(600);print('back',await pg.evaluate("[document.body.classList.contains('rest'),getComputedStyle(document.getElementById('card')).display,Math.round(__lw.map.getPitch()),Math.round(__lw.map.getZoom()*10)/10,Math.round(__lw.map.project([__lw.pos.lng,__lw.pos.lat]).y)]"));await pg.screenshot(path='r_3.png')
        await pg.click('#fold');await pg.wait_for_timeout(300);print('unfolded',await pg.evaluate("document.body.classList.contains('fold')"))
        print('errors',errs[:8]);await b.close()
asyncio.run(main())
