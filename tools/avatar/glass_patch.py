# Floating glass pills: the tab bar becomes a floating capsule with a sliding lens; long pages get a sticky row of
# section pills that follows the scroll; every reader gets a floating Back pill. Colors, type and layout otherwise unchanged.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
CSS=r"""
/* ---------- Glass pills ---------- */
.glass{position:relative;isolation:isolate;
 background:linear-gradient(180deg,color-mix(in srgb,var(--slab) 66%,transparent),color-mix(in srgb,var(--deep) 80%,transparent));
 -webkit-backdrop-filter:blur(22px) saturate(175%);backdrop-filter:blur(22px) saturate(175%);
 border:1px solid color-mix(in srgb,var(--bone) 15%,transparent);border-radius:999px;
 box-shadow:inset 0 1px 1px color-mix(in srgb,var(--bone) 30%,transparent),inset 0 -1px 1px rgba(0,0,0,.28),0 12px 32px rgba(0,0,0,.42),0 2px 6px rgba(0,0,0,.28)}
.glass::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:-1;
 background:linear-gradient(180deg,rgba(255,255,255,.13),rgba(255,255,255,0) 44%,rgba(255,255,255,0) 72%,rgba(255,255,255,.05))}
.glass .lens{position:absolute;left:0;top:5px;bottom:5px;width:var(--w,0);transform:translateX(var(--x,0));border-radius:999px;pointer-events:none;z-index:-1;opacity:0;
 background:radial-gradient(120% 150% at 50% 0%,color-mix(in srgb,var(--paint) 30%,transparent),color-mix(in srgb,var(--paint) 11%,transparent) 70%);
 border:1px solid color-mix(in srgb,var(--paint) 42%,transparent);
 box-shadow:inset 0 1px 1px rgba(255,255,255,.34),inset 0 -1px 2px rgba(0,0,0,.18),0 0 16px color-mix(in srgb,var(--paint) 22%,transparent);
 transition:transform .5s cubic-bezier(.34,1.45,.55,1),width .5s cubic-bezier(.34,1.45,.55,1),opacity .2s}
.glass .lens.on{opacity:1}
.glass .lens.squish{transform:translateX(var(--x,0)) scale(1.07,.8)}
.glass button{-webkit-tap-highlight-color:transparent;transition:transform .18s cubic-bezier(.3,1.6,.5,1),color .2s}
.glass button:active{transform:scale(.93)}
#tabs{inset:auto 12px calc(10px + var(--b) - var(--gap));left:50%;right:auto;width:min(calc(100% - 24px),460px);transform:translateX(-50%);padding:0 5px;border-top:1px solid color-mix(in srgb,var(--bone) 15%,transparent)}
#tabs button{min-height:58px;font-size:15px;background:none;border:0;border-radius:999px;box-shadow:none}
#tabs button[aria-current=true]{color:var(--bone);box-shadow:none}
#sheet{inset:0 0 calc(0px - var(--gap));padding-bottom:calc(98px + var(--b))}
#card{bottom:calc(82px + var(--b) - var(--gap))}
#wake{bottom:calc(88px + var(--b) - var(--gap))}
.subnav{position:sticky;top:4px;z-index:5;margin:6px 0 18px;padding:0 5px;display:flex;overflow-x:auto;scrollbar-width:none;overscroll-behavior-x:contain;scroll-snap-type:x proximity}
.subnav::-webkit-scrollbar{display:none}
.subnav button{flex:0 0 auto;min-height:44px;padding:0 15px;font-size:15px;color:var(--dim);background:none;border:0;border-radius:999px;scroll-snap-align:center}
.subnav button[aria-current=true]{color:var(--bone)}
.subnav .lens{top:5px;bottom:5px}
#rback{position:fixed;left:14px;top:calc(14px + var(--t));min-height:44px;padding:0 18px 0 13px;font-size:15px;color:var(--bone);gap:5px;z-index:6}
#rback svg{width:16px!important;height:16px!important;margin:0!important;display:block}
@media (prefers-reduced-motion:reduce){.glass .lens,.glass button{transition:none}}
@media (prefers-reduced-transparency:reduce){.glass{-webkit-backdrop-filter:none;backdrop-filter:none;background:var(--deep)}}
"""
sub("</style>",CSS+"</style>")
sub('<nav id="tabs" hidden>\n  <button data-tab="map">','<nav id="tabs" class="glass" hidden><i class="lens" aria-hidden="true"></i>\n  <button data-tab="map">')
sub('<section id="read" hidden><div></div></section>','<section id="read" hidden><div></div><button id="rback" class="glass" aria-label="Back"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 3 5 8l5 5"/></svg>Back</button></section>')
sub("function tab(n){cur=n;for(const b of $('tabs').children)b.setAttribute('aria-current',b.dataset.tab===n);",
    "function tab(n){cur=n;for(const b of $('tabs').querySelectorAll('[data-tab]'))b.setAttribute('aria-current',b.dataset.tab===n);lensTo($('tabs'),$('tabs').querySelector(`[data-tab=${n}]`));")
JS=r"""
/* ---------- Glass pills: the sliding lens, section pills on long pages, a Back pill on readers ---------- */
function lensTo(bar,b){if(!bar||!b)return;const l=bar.querySelector('.lens');if(!l)return;if(!b.offsetWidth){requestAnimationFrame(()=>lensTo(bar,b));return}
 const was=l.style.getPropertyValue('--x'),x=b.offsetLeft+'px';l.style.setProperty('--x',x);l.style.setProperty('--w',b.offsetWidth+'px');
 if(was&&was!==x&&l.classList.contains('on')){l.classList.add('squish');clearTimeout(l._q);l._q=setTimeout(()=>l.classList.remove('squish'),170)}l.classList.add('on')}
const SUBN={'Rounds near you':'Rounds','Pilgrimages':'Pilgrimages','The satchel':'Satchel','Carry work near you':'Carry','Rites of the day':'Rites','Relics near you':'Relics','Seals':'Seals','Worn':'Worn','Caches':'Caches','Wardrobe':'Wardrobe','Body':'Body','Ground':'Ground','Order':'Order','Abilities':'Abilities','Ledger':'Ledger','Miles, last 14 days':'Miles','Backup and quest packs':'Backup','The Reaches':'Reaches'};
const SUBTOP={quests:'Errands',walker:'Figure',rank:'Rank',codex:'Codex'};
let subT=null,subGo=0;
function subnav(){const p=$('page');if(!p||p.querySelector('.subnav'))return;const hs=[...p.querySelectorAll('h3')].filter(h=>SUBN[h.textContent.trim()]);if(hs.length<2)return;
 const h2=p.querySelector('h2'),bar=document.createElement('div');bar.className='subnav glass';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','Sections');
 const T=[h2||p.firstElementChild,...hs];bar.innerHTML='<i class="lens" aria-hidden="true"></i>'+T.map((h,i)=>`<button type="button" data-sn="${i}">${i?SUBN[h.textContent.trim()]:SUBTOP[cur]||'Top'}</button>`).join('');
 bar._t=T;let at=h2||p.firstElementChild;while(at.parentElement!==p)at=at.parentElement;at.after(bar);
 bar.addEventListener('click',e=>{const b=e.target.closest('[data-sn]');if(!b)return;e.stopPropagation();const i=+b.dataset.sn,sh=$('sheet');subGo=Date.now()+700;subMark(bar,i);
  sh.scrollTo({top:i?sh.scrollTop+T[i].getBoundingClientRect().top-sh.getBoundingClientRect().top-parseFloat(getComputedStyle(sh).paddingTop)-bar.offsetHeight-18:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});
 subMark(bar,0)}
function subMark(bar,i){const bs=bar.querySelectorAll('[data-sn]'),b=bs[i];if(!b||b.getAttribute('aria-current')==='true')return;bs.forEach(x=>x.setAttribute('aria-current',x===b));lensTo(bar,b);
 const L=b.offsetLeft-bar.clientWidth/2+b.offsetWidth/2;bar.scrollTo({left:Math.max(0,L),behavior:'smooth'})}
function subSpy(){const bar=$('page')&&$('page').querySelector('.subnav');if(!bar||Date.now()<subGo)return;const sh=$('sheet'),lim=bar.getBoundingClientRect().bottom+48;let k=0;bar._t.forEach((h,i)=>{if(i&&h.getBoundingClientRect().top<lim)k=i});
 if(sh.scrollTop+sh.clientHeight>=sh.scrollHeight-4)k=bar._t.length-1;subMark(bar,k)}
new MutationObserver(()=>subnav()).observe($('page'),{childList:true});
$('sheet').addEventListener('scroll',()=>{if(subT)return;subT=requestAnimationFrame(()=>{subT=null;subSpy()})},{passive:true});
$('rback').addEventListener('click',e=>{e.stopPropagation();const c=$('close');if(c)c.click();else $('read').hidden=true});
addEventListener('resize',()=>{lensTo($('tabs'),$('tabs').querySelector('[aria-current=true]'));const bar=$('page').querySelector('.subnav');if(bar)lensTo(bar,bar.querySelector('[aria-current=true]'))});
"""
sub("let cur='map';","let cur='map';"+JS)
open(f,'w').write(s);print('patched')
