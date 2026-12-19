# Keepsakes of the Reaches: one small object per Reach. One cache in eight opened inside a Reach also holds that
# Reach's keepsake, fixed by the cache when it is laid. The collection log shows them by Water and subregion; a whole
# subregion earns a title, a whole Water a greater one. Alaska, Hawaii and the Caribbean keep none.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

# data, loaded beside the avatar
sub("dress();greet();boot();atlas();reaches();pilgrims();avatarLoad();","dress();greet();boot();atlas();reaches();pilgrims();avatarLoad();ksLoad();")
sub("async function avatarLoad(){",r"""let KS=null,KSI={};
async function ksLoad(){if(KS)return KS;try{KS=await(await fetch('keepsakes.json')).json();for(const x of KS.items)KSI[x[0]]=x}catch{}return KS}
const ksIt=id=>{const x=KSI[id];if(!x)return null;const[o,mt,g,l]=KS.obj[x[2]];return{id:x[0],r:x[1],o:x[2],nm:x[1].replace(/ Reach$/,'')+' '+o,mt,g,pal:KS.mat[mt][x[3]%KS.mat[mt].length],line:l[x[4]].replace('{reach}',x[1]),found:x[5]>=0?KS.found[x[5]].replace('{place}',x[6]):'',w:x[0].slice(0,2),h4:x[0].slice(0,4)}};
const ksNow=()=>{const W=wardNow();return W.ks=W.ks||{}};
const reachNow=(p=pos)=>{if(!p||!BAS)return'';const b=BAS.find(b=>p.lng>=b.x0&&p.lng<=b.x1&&p.lat>=b.y0&&p.lat<=b.y1&&inside(p,b.o));return b?b.id:''};
/* the cache decides: its id fixes whether it holds the keepsake of the Reach it is opened in */
function ksRoll(cid){if(!KS||!cid||rnd('ks'+cid)()>=1/8)return null;const h=reachNow(),it=ksIt(h),K=ksNow();if(!it||K[h])return null;K[h]={d:dayKey()};return it}
function ksIcon(cv,it,got){const g=cv.getContext('2d'),s=Math.max(1,Math.floor(Math.min(cv.width,cv.height)/16)),ox=Math.floor((cv.width-16*s)/2),oy=Math.floor((cv.height-16*s)/2),sh=C.idle||'#8E9C98';g.clearRect(0,0,cv.width,cv.height);
 it.g.forEach((row,y)=>[...row].forEach((ch,x)=>{if(ch==='.')return;if(got)g.fillStyle=it.pal['oabcd'.indexOf(ch)];else{g.fillStyle=sh;g.globalAlpha=ch==='o'?.55:.28}g.fillRect(ox+x*s,oy+y*s,s,s);g.globalAlpha=1}))}
const ksPaint=()=>document.querySelectorAll('#read canvas[data-ks]').forEach(c=>{const it=ksIt(c.dataset.ks);if(it)ksIcon(c,it,!!ksNow()[it.id])});
const ksBlock=it=>it?`<h3>Also in the cache</h3><div class="kso"><span class="ci got"><canvas width="44" height="44" data-ks="${it.id}" aria-hidden="true"></canvas></span><div><b>${esc(it.nm)}</b><small>The keepsake of the ${esc(it.r)}. ${esc(it.line)}</small></div></div>`:'';
/* sets: every keepsake of a subregion, or of a whole Water */
const ksOf=(k,v)=>KS?KS.items.filter(x=>x[0].startsWith(k)).map(x=>x[0]):[];
const ksDone=k=>{const l=ksOf(k),K=ksNow();return l.length>0&&l.every(h=>K[h])};
const ksTitle=k=>k.length===2?'Warden of '+WATERS[k].n.replace(/^The /,'the '):'Keeper of the '+KS.h4[k];
const ksTitles=()=>KS?[...new Set(Object.keys(ksNow()).flatMap(h=>[h.slice(0,4),h.slice(0,2)]))].filter(ksDone).map(ksTitle):[];
function bearTitle(t){const W=wardNow();W.title=t&&ksTitles().includes(t)?t:'';save();toast(W.title?'You bear the title '+W.title:'Title set aside')}
function readKsW(w){const K=ksNow(),all=ksOf(w),got=all.filter(h=>K[h]).length,wt=WATERS[w],h4s=[...new Set(all.map(h=>h.slice(0,4)))];
 reader(`<h2>${esc(wt.n)}</h2><p class="tline">${esc(wt.reg)}. ${got} of ${all.length} keepsakes found.</p><p class="dim">Every Reach of this Water keeps one keepsake. One cache in eight opened inside a Reach holds it. A whole subregion earns a title; the whole Water a greater one.</p>${ksDone(w)?`<p class="lore">Title earned: ${esc(ksTitle(w))}. <button data-kst="${esc(ksTitle(w))}">Bear it</button></p>`:''}
 ${h4s.map(k=>{const l=all.filter(h=>h.startsWith(k)),n=l.filter(h=>K[h]).length;return`<h3>${esc(KS.h4[k])} <small class="dim">${n} of ${l.length}</small></h3>${ksDone(k)?`<p class="lore">Title earned: ${esc(ksTitle(k))}. <button data-kst="${esc(ksTitle(k))}">Bear it</button></p>`:''}<div class="clog">${l.map(h=>`<button class="ci${K[h]?' got':''}" data-ksi="${h}" aria-label="${K[h]?esc(ksIt(h).nm):'Not yet found: the keepsake of the '+esc(KSI[h][1])}"><canvas width="44" height="44" data-ks="${h}"></canvas></button>`).join('')}</div>`}).join('')}<button id="kslog" style="width:100%">Back to the log</button>`,'Done');ksPaint();$('kslog').onclick=readLog}
function readKsI(h){const it=ksIt(h),v=ksNow()[h];if(!it)return;
 reader(`<div class="plinth small"><canvas width="64" height="64" data-ks="${h}" aria-hidden="true"></canvas></div><h2>${v?esc(it.nm):'Not yet found'}</h2><p class="tline">The keepsake of the ${esc(it.r)}. ${esc(KS.h4[it.h4])}, ${esc(WATERS[it.w].n)}.</p>${v?`<p class="lore">${esc(it.line)}${it.found?' '+esc(it.found):''}</p><p class="dim">Found ${esc(v.d)}. Order lore, not record.</p>`:`<p class="dim">One cache in eight opened inside the ${esc(it.r)} holds it.</p>`}<button id="kswb" style="width:100%">Back to ${esc(WATERS[it.w].n)}</button>`,'Done');ksPaint();$('kswb').onclick=()=>readKsW(it.w)}
async function avatarLoad(){""")

# both ways of opening a cache roll for the keepsake
sub("const res=openRoll(t);tone(...ctone(res));cjot(res,'walked');","const res=openRoll(t);res.ks=ksRoll(t.id);tone(...ctone(res));cjot(res,'walked');")
sub("const res=openRoll(v);tone(...ctone(res));cjot(res,v.why);","const res=openRoll(v);res.ks=ksRoll('e'+k);tone(...ctone(res));cjot(res,v.why);")
a=s.find("function readCache(res,head){");b=s.find("function cacheBox(){",a)
body=s[a:b];assert body.count(",'Walk on')")==3
body=body.replace(",'Walk on')","+ksBlock(res.ks),'Walk on');ksPaint()")
s=s[:a]+body+s[b:]

# the log: a line per Water
sub("""<span class="cmore">${c-l.length} still being drawn</span>`:''}</div>`}).join('')}`,'Done');""","""<span class="cmore">${c-l.length} still being drawn</span>`:''}</div>`}).join('')}${KS?`<h3>Keepsakes of the Reaches <small class="dim">${Object.keys(ksNow()).length.toLocaleString()} of ${KS.items.length.toLocaleString()}</small></h3><p class="dim">One for every Reach. One cache in eight opened inside a Reach holds its keepsake.</p>${Object.keys(WATERS).sort().filter(w=>ksOf(w).length).map(w=>{const l=ksOf(w),n=l.filter(h=>ksNow()[h]).length;return`<button class="item" data-ksw="${w}"><span><b>${esc(WATERS[w].n)}</b><small>${esc(WATERS[w].reg)}. ${n} of ${l.length}${ksDone(w)?'. Complete':''}</small></span><span class="x">Open</span></button>`}).join('')}${ksTitles().length?`<p class="dim">Titles earned: ${ksTitles().map(t=>`<button data-kst="${esc(t)}">${esc(t)}</button>`).join(' ')}${wardNow().title?` <button data-kst="">Set aside ${esc(wardNow().title)}</button>`:''}</p>`:''}`:''}`,'Done');""")
sub("else if(d.logit)readLogIt(d.logit);","else if(d.logit)readLogIt(d.logit);else if(d.ksw)readKsW(d.ksw);else if(d.ksi)readKsI(d.ksi);else if(d.kst!==undefined)bearTitle(d.kst);")

# the borne title on the Character page
sub("${titleNow()?', '+esc(titleNow()):''}${S.oath?'. Sworn to '+COURTS[S.oath.c]:''}. Tap the figure to turn it.","${titleNow()?', '+esc(titleNow()):''}${W.title?'. '+esc(W.title):''}${S.oath?'. Sworn to '+COURTS[S.oath.c]:''}. Tap the figure to turn it.")

# saves on two phones keep every keepsake found on either
sub("return{have,worn:{...a.worn,...b.worn},dye:{...a.dye,...b.dye},dyes}};","const ks={...a.ks};for(const[k,v]of Object.entries(b.ks||{}))ks[k]=ks[k]&&ks[k].d<v.d?ks[k]:v;return{have,worn:{...a.worn,...b.worn},dye:{...a.dye,...b.dye},dyes,ks,title:b.title!==undefined?b.title:a.title}};")

sub(".cmore{font-size:13px;color:var(--idle);padding:0 6px}",".cmore{font-size:13px;color:var(--idle);padding:0 6px}\n.kso{display:flex;gap:12px;align-items:center;margin:6px 0 10px}.kso b{display:block}.kso small{color:var(--idle);font-size:14px;line-height:1.35}")
sub("compass,titleNow,glutN,","compass,titleNow,glutN,ksLoad,ksRoll,ksIt,reachNow,readKsW,readKsI,ksTitles,bearTitle,get KS(){return KS},")
open(f,'w').write(s);print('patched')
