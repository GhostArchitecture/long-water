# Render gear through the game's own engine: one strip per piece, and outfits, every direction and frame.
import asyncio,json,os,base64,sys
from playwright.async_api import async_playwright
APP='/home/claude/blueblaze/app/'
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/gear'
os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
        c=await b.new_context(viewport={'width':402,'height':874})
        async def h(r):
            u=r.request.url
            if u.startswith('https://x.test/'):
                n=u.split('https://x.test/')[1].split('?')[0] or 'index.html';f=APP+n
                return await (r.fulfill(path=f,content_type='text/html' if n.endswith('html') else 'application/json') if os.path.exists(f) else r.abort())
            await r.abort()
        await c.route('**/*',h);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('https://x.test/');await pg.wait_for_timeout(1500)
        ids=await pg.evaluate("Object.keys(__lw.GEAR)")
        looks=[{'body':'1','skin':2,'hair':'crop','hairc':1,'eyes':0,'beard':'none','shirt':0,'legs':0},{'body':'2','skin':7,'hair':'locs','hairc':0,'eyes':2,'beard':'beard','shirt':3,'legs':1}]
        async def strip(name,look,worn,scale=4):
            d=await pg.evaluate("""([o,w,s])=>{const c=document.createElement('canvas'),N=48;c.width=N*20*s;c.height=N*s;const g=c.getContext('2d');g.fillStyle='#EADFC4';g.fillRect(0,0,c.width,c.height);g.imageSmoothingEnabled=false;const t=document.createElement('canvas');t.width=t.height=N;let n=0;for(const d of 'febw')for(let f=0;f<5;f++){t.getContext('2d').putImageData(__lw.avFrame(o,w,d,f),0,0);g.drawImage(t,n*N*s,0,N*s,N*s);n++}return c.toDataURL()}""",[look,worn,scale])
            open(f'{OUT}/{name}.png','wb').write(base64.b64decode(d.split(',')[1]))
        for i in (sys.argv[2].split(',') if len(sys.argv)>2 else ids):
            it=await pg.evaluate(f"__lw.GEAR['{i}']")
            await strip(i,looks[0],{it['slot']:i},3)
        full={'head':'c45','body':'c57','cloak':'c52','boots':'c46','weapon':'c65','trinket':'c56'}
        await strip('outfit1',looks[0],full,4);await strip('outfit2',looks[1],{**full,'weapon':'c55'},4)
        print('pieces',ids,'errors',errs);await b.close()
asyncio.run(main())
