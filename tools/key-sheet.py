# A proposed map key: one silhouette per kind, state by fill. Drawn as the key cartouche it would become in the game.
import math,asyncio
from playwright.async_api import async_playwright
def scallop(r1,r2,n=16,cx=24,cy=24):
    p=[]
    for i in range(n*2):
        a=math.pi*i/n;r=r1 if i%2==0 else r2;p.append(f'{cx+r*math.sin(a):.2f},{cy-r*math.cos(a):.2f}')
    return 'M'+' L'.join(p)+'Z'
SEAL=scallop(17,15.2);RSEAL=scallop(14,12.6,14)
G={ # inner court marks for written seals
 'water':'<path d="M16 21q4-3 8 0t8 0M16 26q4-3 8 0t8 0" class="i" fill="none"/>',
 'masks':'<path d="M15.5 22q4.5-4 8.5 0q4-4 8.5 0q-4.25 6-8.5 1.5q-4.25 4.5-8.5-1.5Z" class="i"/>',
 'air':'<path d="M24 14q7 6 0 20q-7-14 0-20Z M24 18V32" class="i" fill="none"/>'}
def glyph(kind,state='open',court='water',n=''):
    f={'open':'pp','lit':'pa','on':'pa'}.get(state,'pp');halo='<circle cx="24" cy="24" r="22" class="halo"/>' if state=='on' else ''
    if kind=='seal':s=f'<path d="{SEAL}" class="{f}"/><circle cx="24" cy="24" r="11.5" class="o"/>'+G[court]
    elif kind=='rseal':s=f'<path d="{RSEAL}" class="{f}"/><circle cx="24" cy="24" r="7.5" class="o"/><circle cx="24" cy="24" r="2" class="k"/>'
    elif kind=='rrec':s=f'<path d="{RSEAL}" class="{f} dash"/><circle cx="24" cy="24" r="2" class="k"/>'
    elif kind=='relic':
        k=int(n or 1);s=f'<path d="M24 6L38 24L24 42L10 24Z" class="{f}"/>'+['','<path d="M24 6V42" class="o"/>','<path d="M24 6V42M10 24H38" class="o"/>','<path d="M24 6V42M10 24H38" class="o"/><path d="M24 15L31 24L24 33L17 24Z" class="o"/>'][k]
    elif kind=='rrelic':s=f'<path d="M24 12L37 28L24 44L11 28Z" class="{f}"/><path d="M15 12L18.5 4.5L24 9.5L29.5 4.5L33 12Z" class="k"/><path d="M24 20L30 28L24 36L18 28Z" class="o"/>'
    elif kind=='leg':s=f'<path d="M15 41V18a9 9 0 0 1 18 0V41Z" class="{f}"/><path d="M11 41.5H37" class="o"/><text x="24" y="32" class="t">{n}</text>'
    elif kind=='gate':s=f'<path d="M11 41V19Q24 6 37 19V41H31V22Q24 14 17 22V41Z" class="{f}"/><text x="24" y="37" class="t s">{n}</text>'
    elif kind=='take':s=f'<path d="M17.5 19Q12 41 24 41Q36 41 30.5 19Z" class="{f}"/><path d="M18 19H30M20.5 14L24 19L27.5 14" class="o"/>'
    elif kind=='give':s=f'<path d="M17.5 23Q12 43 24 43Q36 43 30.5 23Z" class="{f}"/><path d="M18 23H30" class="o"/><path d="M24 4V15M19 10.5L24 15.5L29 10.5" class="o"/>'
    elif kind=='cairn':s=f'<ellipse cx="24" cy="38" rx="12" ry="4.5" class="{f}"/><ellipse cx="24" cy="29.5" rx="9" ry="4" class="{f}"/><ellipse cx="24" cy="22" rx="6.5" ry="3.4" class="{f}"/><ellipse cx="24" cy="15.5" rx="4" ry="2.6" class="{f}"/>'
    elif kind=='you':s='<circle cx="24" cy="24" r="9" class="pp"/><path d="M24 2L30 17H18Z" class="k"/><circle cx="24" cy="24" r="3.2" class="k"/>'
    elif kind=='metro':s='<circle cx="24" cy="24" r="13" class="pa"/><circle cx="24" cy="21" r="5" class="i2"/><path d="M24 26V31" class="i2" fill="none"/>'
    elif kind=='state':s='<circle cx="24" cy="24" r="13" class="pr"/><path d="M18 18H30V25Q30 31 24 33Q18 31 18 25Z" class="i2"/>'
    elif kind=='nation':s='<circle cx="24" cy="24" r="13" class="pb"/><path d="M24 15.5L26.2 21.6L32.6 21.8L27.5 25.7L29.3 31.9L24 28.2L18.7 31.9L20.5 25.7L15.4 21.8L21.8 21.6Z" class="i3"/>'
    if state in('lit','on'):s=s.replace('class="o"','class="od"').replace('class="i"','class="id"').replace('class="t','class="td').replace('class="k"','class="kd"')
    return f'<svg viewBox="0 0 48 48" width="44" height="44">{halo}{s}</svg>'
ROWS=[('Seals',[('seal','open','water','','Seal of a court, not yet lit'),('seal','lit','masks','','Lit'),('seal','on','air','','Your bearing now')]),
 ('Seals of the Reach',[('rseal','open','','','With a myth'),('rrec','open','','','Record only'),('rseal','lit','','','Lit')]),
 ('Relics',[('relic','open','','1','Lesser'),('relic','open','','2','Greater'),('relic','open','','3','Rare'),('rrelic','open','','','Relic of the Reach')]),
 ('Errands and Rounds',[('leg','open','','I','Errand leg'),('leg','lit','','II','Leg walked'),('gate','open','','3','Round gate'),('gate','lit','','4','Gate passed')]),
 ('Carry work',[('take','open','','','Take it up'),('give','open','','','Hand it over')]),
 ('Grounds and you',[('metro','','','','Metro park'),('state','','','','State ground'),('nation','','','','National ground'),('cairn','open','','','Your own mark'),('you','','','','You')])]
def sheet(night,dye='#C6F33F'):
    ink,paper,rub,deep=('#D8CBAA','#17151A','#3FB59A','#0B0A10') if night else ('#3A2E22','#EADFC4','#2C8C74','#0B0A10')
    css=f"""body{{margin:0;background:{paper};font-family:'Fell SC';color:{ink}}}
@font-face{{font-family:'Fell SC';src:url(file:///home/claude/blueblaze/app/fonts/IMFeENsc28P.ttf)}}@font-face{{font-family:'Fell It';src:url(file:///home/claude/blueblaze/app/fonts/IMFeENit28P.ttf)}}
.k{{fill:{ink};stroke:none}}.o{{fill:none;stroke:{ink};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}}.i{{fill:{ink};stroke:{ink};stroke-width:1.6;stroke-linecap:round}}
.pp{{fill:{paper};stroke:{ink};stroke-width:1.8;stroke-linejoin:round}}.pa{{fill:{dye};stroke:{ink};stroke-width:1.8;stroke-linejoin:round}}.pr{{fill:{rub};stroke:{ink};stroke-width:1.8}}.pb{{fill:{ink};stroke:{ink};stroke-width:1.8}}
.i2{{fill:{deep};stroke:{deep};stroke-width:1.6;stroke-linecap:round}}.i3{{fill:{paper}}}.dash{{stroke-dasharray:2.2 2}}.halo{{fill:none;stroke:{dye};stroke-width:2.4;stroke-dasharray:3 2.5}}
.t{{font:15px 'Fell SC';fill:{ink};text-anchor:middle}}.t.s{{font-size:12px}}
.od{{fill:none;stroke:{deep};stroke-width:1.6;stroke-linecap:round}}.id{{fill:{deep};stroke:{deep};stroke-width:1.6;stroke-linecap:round}}.kd{{fill:{deep}}}.td{{font:15px 'Fell SC';fill:{deep};text-anchor:middle}}.td.s{{font-size:12px}}
.key{{margin:22px;border:1.5px solid {ink};outline:1px solid {ink};outline-offset:4px;padding:18px 18px 10px}}
h1{{font-weight:400;text-align:center;letter-spacing:.32em;font-size:22px;margin:2px 0 2px}}.sub{{text-align:center;font:italic 14px 'Fell It';margin-bottom:10px}}
h2{{font-weight:400;font-size:13px;letter-spacing:.2em;margin:14px 0 4px;border-bottom:1px solid {ink}40;padding-bottom:3px}}
.row{{display:flex;flex-wrap:wrap;gap:4px 10px}}.it{{display:flex;align-items:center;gap:6px;width:46%;font:italic 14px 'Fell It'}}"""
    body=''.join(f'<h2>{h.upper()}</h2><div class="row">'+''.join(f'<div class="it">{glyph(k,s,c,n)}<span>{t}</span></div>' for k,s,c,n,t in r)+'</div>' for h,r in ROWS)
    return f'<html><head><style>{css}</style></head><body><div class="key"><h1>THE KEY</h1><div class="sub">to the marks of the Long Water</div>{body}</div></body></html>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':402,'height':900},device_scale_factor=2)
        for n in(0,1):
            open(f'/home/claude/blueblaze/key{n}.html','w').write(sheet(n));await pg.goto(f'file:///home/claude/blueblaze/key{n}.html');await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/home/claude/blueblaze/key{n}.png',full_page=True)
        await b.close()
asyncio.run(main())
