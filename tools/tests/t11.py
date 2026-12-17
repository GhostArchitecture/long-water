# The recording, replayed in Safari's engine: an old save with a target and relics in another town
import asyncio,json,time,re
from playwright.async_api import async_playwright
AT=(39.40,-84.28)   # an arbitrary point about ten miles from the seals
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); errs=[]; hits=[]
        async def mk(save,geo,installed=False,h=812):
            c=await b.new_context(viewport={'width':402,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,geolocation={'latitude':geo[0],'longitude':geo[1],'accuracy':6},permissions=['geolocation'])
            async def r_(r):
                u=r.request.url
                if u.startswith('https://x.test/'): return await r.fulfill(path='/home/claude/blueblaze/app/index.html',content_type='text/html')
                if '/nearest/' in u:
                    hits.append(u); q=u.split('/foot/')[1].split('?')[0].split(','); return await r.fulfill(json={'waypoints':[{'distance':10,'location':[float(q[0]),float(q[1])]}]},headers={'access-control-allow-origin':'*'})
                if '/route/' in u:
                    L=[list(map(float,x.split(','))) for x in u.split('/foot/')[1].split('?')[0].split(';')]; return await r.fulfill(json={'routes':[{'distance':1700,'geometry':{'coordinates':L},'legs':[{'steps':[]}]}]},headers={'access-control-allow-origin':'*'})
                await r.abort()
            await c.route('**/*',r_); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
            if installed: await pg.add_init_script("Object.defineProperty(navigator,'standalone',{get:()=>true});Object.defineProperty(screen,'height',{get:()=>874})")
            await pg.add_init_script("if(!localStorage.getItem('longwater.v1'))localStorage.setItem('longwater.v1',%s)"%json.dumps(json.dumps(save)))
            await pg.goto('https://x.test/'); await pg.wait_for_timeout(300); return c,pg
        base=json.loads(open('/home/claude/blueblaze/starter.txt').read()); base['look']={'dye':'obsidian','set':{},'light':False,'map':'sun','face':'serif','form':'vee','lamp':True,'name':'A Walker'}
        d=await (await b.new_page()).evaluate("new Date(Date.now()-5*36e5).toLocaleDateString('en-CA')")
        base['day']=d; base['drops']=[{'id':f'r{d}{i}','kind':0,'name':'The Old One','lat':39.51+i*.001,'lng':-84.40} for i in range(5)]; base['active']='quiet'
        rid='road'
        base['active']=rid; c,pg=await mk(base,AT)
        await pg.click('#go'); await pg.wait_for_timeout(700); print('card after launch:',(await pg.inner_text('#card')).replace('\n',' | ')); await pg.screenshot(path='n_road.png')
        await pg.click('[data-tab=quests]'); await pg.wait_for_timeout(200); print('while laying:',await pg.evaluate("document.getElementById('page').innerText.includes('Being laid here now')"))
        await pg.wait_for_timeout(9000); await pg.click('[data-tab=map]'); await pg.click('[data-tab=quests]')
        print('relics now at:',await pg.evaluate("__lw.S.drops.map(d=>d.name+' '+(Math.hypot((d.lat-__lw.pos.lat)*69.1,(d.lng-__lw.pos.lng)*53.3)).toFixed(2)+' mi')")); n=len(hits)
        await pg.evaluate("document.getElementById('sheet').scrollTop=420"); await pg.screenshot(path='n_relics.png'); await pg.click('[data-tab=map]'); await pg.wait_for_timeout(300); print('card then:',(await pg.inner_text('#card')).replace('\n',' | ')); await pg.screenshot(path='n_road2.png')
        # take all five: they must not come back
        await pg.evaluate("__lw.S.drops.length=0"); await c.set_geolocation({'latitude':AT[0]+.0004,'longitude':AT[1],'accuracy':6}); await pg.wait_for_timeout(4000); print('laid again after taking all:',len(hits)-n)
        # drive past at 30 mph: nothing is laid on the way
        for k in range(1,12): await c.set_geolocation({'latitude':AT[0]+.0004+k*.004,'longitude':AT[1],'accuracy':6}); await pg.wait_for_timeout(350)
        print('laid from a moving car:',len(hits)-n); await pg.wait_for_timeout(21000); await c.set_geolocation({'latitude':AT[0]+.0445,'longitude':AT[1],'accuracy':6}); await pg.wait_for_timeout(2500); print('fix time minus clock, s:',await pg.evaluate('Math.round((__lw.pos.t-Date.now())/1000)'),'laid once stopped 3 miles on:',len(hits)-n>0); await c.close()
        # errand in hand, laid ten miles off
        s2={**base,'active':'leg1','err':{'id':'razor','leg':1,'pts':[{'lat':39.51,'lng':-84.40},{'lat':39.512,'lng':-84.40},{'lat':39.51,'lng':-84.402}]}}
        c,pg=await mk(s2,AT); await pg.click('#go'); await pg.wait_for_timeout(500); await pg.click('[data-tab=quests]'); await pg.wait_for_timeout(200); await pg.screenshot(path='n_far.png')
        await pg.click('#page [data-err=razor]'); await pg.click('[data-lay=razor]'); await pg.wait_for_selector('[data-take]',timeout=15000); await pg.click('[data-take]'); await pg.wait_for_timeout(500)
        print('re-laid, part kept:',await pg.evaluate("JSON.stringify([__lw.S.err.id,__lw.S.err.leg])"),'|',(await pg.inner_text('#card')).replace('\n',' | ')); await c.close()
        # installed: while iOS is still short, and once it has grown
        for hh in(812,874):
            c,pg=await mk(base,AT,True,hh); await pg.click('#go'); await pg.wait_for_timeout(500)
            print('installed',hh,await pg.evaluate("({page:document.documentElement.getBoundingClientRect().height,scroll:document.scrollingElement.scrollHeight-innerHeight,gap:getComputedStyle(document.documentElement).getPropertyValue('--gap'),tabsTop:Math.round(document.getElementById('tabs').getBoundingClientRect().top),tabsBottom:Math.round(document.getElementById('tabs').getBoundingClientRect().bottom)})"))
            if hh==812:
                await pg.set_viewport_size({'width':402,'height':874}); await pg.wait_for_timeout(300); print('  grown:',await pg.evaluate("({gap:getComputedStyle(document.documentElement).getPropertyValue('--gap'),tabsBottom:Math.round(document.getElementById('tabs').getBoundingClientRect().bottom),canvas:document.getElementById('radar').height/devicePixelRatio})"))
            await c.close()
        print('errors',errs); await b.close()
asyncio.run(main())
