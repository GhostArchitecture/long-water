import json
F='/home/claude/blueblaze/app/index.html';h=open(F).read()
def rep(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:90]);h=h.replace(a,b)
V=json.load(open('/home/claude/avatar/verdicts.json'))
# ---- data and rules, after the errands
CODE=r"""
/* ---------- The Courts and the Glut. Standing, one oath, and verdicts that stay made.
   Every errand ends with a verdict after its reading: no right answer, and no taking it back. Each choice leans on the compass,
   Hold or Release and Account or Mercy, and each Court keeps a quarter of it. A choice in a Court's quarter raises it; one in its rival's lowers it.
   Some choices feed the Glut: thread now, and a little less trust from every Court. All of it is fiction, about invented people and places */
const VERD=__VERD__;
const CQ={water:[1,1],razor:[-1,1],masks:[1,-1],air:[-1,-1]},RIVAL={water:'air',air:'water',masks:'razor',razor:'masks'},CK=['water','masks','air','razor'];
const CTIER=[[-Infinity,'Distrusted'],[0,'Stranger'],[60,'Known'],[160,'Trusted'],[300,'Honoured']];
const verdOf=id=>{const v=(S.verd||{})[id];return v&&VERD[id]?VERD[id].o[v.o]:null};
const glutN=()=>Object.keys(S.verd||{}).filter(id=>{const o=verdOf(id);return o&&o.g}).length;
const compass=()=>{let H=0,A=0,n=0;for(const id in S.verd||{}){const o=verdOf(id);if(o&&!o.g){H+=o.h;A+=o.a;n++}}return{H,A,n}};
function standing(c){let s=0;for(const x of STOPS)if(x.court===c&&lit(x.id))s+=25;for(const e of ERR)if(e.court===c&&S.done[e.id])s+=S.done[e.id].ok?40:10;
 for(const id in S.verd||{}){const o=verdOf(id);if(!o)continue;if(o.g){s-=10;continue}const k=o.h*CQ[c][0]+o.a*CQ[c][1];s+=k===2?30:k===-2?-15:0}
 if(S.oath&&S.oath.c===c)s+=20;const b=S.broke;if(b&&b.c===c)s-=b.pen;return s}
const crank=c=>{const s=standing(c);return CTIER.filter(t=>s>=t[0]).pop()[1]};
const sworn=c=>!!(S.oath&&S.oath.c===c),oathX=c=>sworn(c)?1.2:1;
function titleNow(){const{H,A,n}=compass();if(n<2)return'';const q=H>0&&A>0?'Ledger-Keeper':H<0&&A>0?'Pruner':H>0&&A<0?'Face-Keeper':H<0&&A<0?'Ferryman':!H&&A>0?'Reckoner':!H&&A<0?'Almoner':H>0?'Holdfast':H<0?'Releaser':'Level';return q}
function compassSVG(){const{H,A,n}=compass(),m=Math.max(4,Math.abs(H),Math.abs(A)),x=50+A/m*27,y=50-H/m*27;
 return`<svg viewBox="0 0 100 100" class="compass" role="img" aria-label="Your compass: ${n?(H>0?'Hold':H<0?'Release':'level on hold')+', '+(A>0?'Account':A<0?'Mercy':'level on account'):'no verdicts yet'}"><circle cx="50" cy="50" r="40" fill="none" stroke="currentColor" stroke-width="1.2" opacity=".5"/><path d="M50 8V92M8 50H92" stroke="currentColor" stroke-width="1" opacity=".5"/>
 <text x="50" y="6" text-anchor="middle">Hold</text><text x="50" y="99" text-anchor="middle">Release</text><text x="96" y="53" text-anchor="end">Account</text><text x="4" y="53">Mercy</text>
 <text x="80" y="22" text-anchor="middle" class="q">Water</text><text x="20" y="22" text-anchor="middle" class="q">Masks</text><text x="80" y="82" text-anchor="middle" class="q">Razor</text><text x="20" y="82" text-anchor="middle" class="q">Air</text>
 ${n?`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="5" fill="var(--paint)"/>`:''}</svg>`}
function verdBlock(id){const v=VERD[id];if(!v)return'';const o=verdOf(id);
 if(o)return`<div class="verdict"><h3>Your verdict</h3><p><b>${esc(o.t)}.</b></p><p class="lore">${esc(o.r)}</p></div>`;
 return`<div class="verdict"><h3>${esc(v.q)}</h3><p class="dim">A verdict stays made. There is no right answer, only who will trust you after.</p>${v.o.map((x,i)=>`<button class="vopt" data-verd="${id}:${i}">${esc(x.t)}</button>`).join('')}</div>`}
let verdPend='';function verdict(id,i){const v=VERD[id],e=ERR.find(x=>x.id===id);if(!v||!e||!S.done[id]||(S.verd||{})[id])return;
 if(verdPend!==id+':'+i){verdPend=id+':'+i;document.querySelectorAll('[data-verd]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.verd===id+':'+i));toast('Tap it again to make it your verdict. It cannot be undone');return}
 verdPend='';const o=v.o[i],before=CK.map(crank);S.verd=S.verd||{};S.verd[id]={o:i,d:dayKey()};if(o.g)addThr(30);
 jot('verdict',e.name+': '+o.t,null,{c:e.court,g:o.g?1:0});tone(...(o.g?[392,370,349]:[392,494,587]));save();
 const up=CK.filter((c,k)=>crank(c)!==before[k]).map(c=>COURTS[c]+" is now "+crank(c));
 reader(`${sigilSVG(id,2)}<h2>${e.name}</h2><div class="verdict"><h3>Your verdict</h3><p><b>${esc(o.t)}.</b></p><p class="lore">${esc(o.r)}</p></div>${o.g?`<p class="dim">The Glut has been fed. Thirty lengths of thread, and every Court trusts you a little less.</p>`:`<p class="dim">${COURTS[Object.keys(CQ).find(c=>CQ[c][0]===o.h&&CQ[c][1]===o.a)]} approves. ${COURTS[RIVAL[Object.keys(CQ).find(c=>CQ[c][0]===o.h&&CQ[c][1]===o.a)]]} does not.</p>`}${up.length?`<p class="tline">${up.join('. ')}.</p>`:''}<button data-courts="1" style="width:100%">The Courts</button>`)}
let oathPend='';function swear(c){if(S.oath)return;const b=S.broke;if(b&&b.s===season())return toast('You broke an oath this season. Another must wait');if(standing(c)<160)return toast(COURTS[c]+' does not trust you enough yet');
 if(oathPend!=='s'+c){oathPend='s'+c;return toast('Tap again to swear to '+COURTS[c]+'. You may only be sworn to one')}oathPend='';S.oath={c,d:dayKey()};bank('oath:'+c,'Sworn to '+COURTS[c]);jot('oath','Sworn to '+COURTS[c],null,{c});tone(392,494,587,784);save();readCourts()}
function unswear(){if(!S.oath)return;const c=S.oath.c;if(oathPend!=='u'+c){oathPend='u'+c;return toast('Tap again to break your oath. You lose all standing with '+COURTS[c]+', and may not swear again this season')}
 oathPend='';const pen=Math.max(0,standing(c)-20);S.oath=null;S.broke={c,s:season(),pen:((S.broke&&S.broke.c===c)?S.broke.pen:0)+pen,d:dayKey()};jot('oath','Oath to '+COURTS[c]+' broken',null,{c});tone(392,349);save();readCourts()}
function readCourts(){const G=glutN(),t=titleNow(),open=ERR.filter(e=>S.done[e.id]&&!(S.verd||{})[e.id]);
 reader(`<h2>The Courts</h2><p class="dim">Four Courts of the Order, each with a quarter of the compass and a rival across from it. Their seals, their errands and your verdicts decide how far each one trusts you. You may be sworn to one.</p>${compassSVG()}<p class="tline" style="text-align:center">${t?esc(t):'Make two verdicts to find your bearing'}${S.oath?'. Sworn to '+COURTS[S.oath.c]:''}</p>
 ${CK.map(c=>{const s=standing(c),k=crank(c),nx=CTIER.find(x=>x[0]>s);return`<div class="court"><h3>${COURTS[c]}${sworn(c)?' <small>Sworn</small>':''}</h3><p class="dim">${k}. ${s} standing${nx?', '+(nx[0]-s)+' to '+nx[1]:''}. Rival: ${COURTS[RIVAL[c]]}.</p><div class="bar"><i style="width:${Math.max(0,Math.min(100,s/3))}%"></i></div>${sworn(c)?`<button data-unswear="1">Break the oath</button>`:!S.oath&&s>=160?`<button data-swear="${c}">Swear to ${COURTS[c]}</button>`:''}</div>`}).join('')}
 <h3>The Glut</h3><p class="lore">Nobody founded the Glut. A keeper held one gate shut an hour past need, and something behind it liked the pressure.</p><p class="dim">${G?`You have fed it ${G===1?'once':G===2?'twice':G+' times'}.`:'You have not fed it.'} It offers every walker the same gift: one more.</p>
 ${open.length?`<h3>Verdicts waiting</h3>${open.map(e=>`<button class="item" data-tale="${e.id}"><span>${sigilSVG(e.id,S.done[e.id].ok?2:3)}</span><span><b>${e.name}</b><small>${COURTS[e.court]}. Walked, verdict not given</small></span><span class="x">Decide</span></button>`).join('')}`:''}`,'Close the book')}
"""
CODE=CODE.replace('__VERD__',json.dumps(V,ensure_ascii=False,separators=(',',':')))
rep("const FRAGS=[","/*@courts*/\nconst FRAGS=[")
h=h.replace("/*@courts*/\n",CODE.lstrip('\n'))
# ---- the verdict follows the reading, and waits in the tale
rep("${e.final?'<p class=\"lore\">The Long Water is level.</p>':''}`)}\n","${e.final?'<p class=\"lore\">The Long Water is level.</p>':''}${verdBlock(e.id)}`)}\n")
rep("""<h3>${e.ask}</h3><p class="lore">${k.ok?e.opts[e.ans]+'. '+e.right:e.wrong}</p>${S.err?'':`<button data-err="${e.id}" style="margin:18px 0">Walk it again</button>`}`,'Close the book')}""",
    """<h3>${e.ask}</h3><p class="lore">${k.ok?e.opts[e.ans]+'. '+e.right:e.wrong}</p>${verdBlock(e.id)}${S.err?'':`<button data-err="${e.id}" style="margin:18px 0">Walk it again</button>`}`,'Close the book')}""")
rep("""<small>${S.done[x.id].ok?'Read truly':'Misread'}</small>""","""<small>${S.done[x.id].ok?'Read truly':'Misread'}${verdOf(x.id)?'. '+esc(verdOf(x.id).t):VERD[x.id]?'. Verdict waiting':''}</small>""")
rep("else if(d.ans)answer(+d.ans);","else if(d.ans)answer(+d.ans);else if(d.verd){const[a,b]=d.verd.split(':');verdict(a,+b)}else if(d.courts)readCourts();else if(d.swear)swear(d.swear);else if(d.unswear)unswear();")
rep("const reader=(h,back='Return to the road')=>{$('read').firstElementChild.innerHTML=h+`<button class=\"${/data-ans|data-lay|data-take|data-walk/.test(h)?'':'main'}\"",
    "const reader=(h,back='Return to the road')=>{$('read').firstElementChild.innerHTML=h+`<button class=\"${/data-ans|data-lay|data-take|data-walk|data-verd=/.test(h)?'':'main'}\"")
# ---- the Codex door, the Character line, the journal
rep("""<span class="x">Read</span></button><button class="item" data-journal="1">""","""<span class="x">Read</span></button><button class="item" data-courts="1"><span class="kg">${glyphSVG('seal',{court:S.oath?S.oath.c:'masks'})}</span><span><b>The Courts</b><small>${S.oath?'Sworn to '+COURTS[S.oath.c]+'. ':''}${titleNow()||'Standing, your compass, and the Glut'}${ERR.some(e=>S.done[e.id]&&VERD[e.id]&&!(S.verd||{})[e.id])?'. A verdict is waiting':''}</small></span><span class="x">Read</span></button><button class="item" data-journal="1">""")
rep("""<p class="dim">Rank ${r}, ${degree(r)}. Tap the figure to turn it.</p>""","""<p class="dim">Rank ${r}, ${degree(r)}${titleNow()?', '+esc(titleNow()):''}${S.oath?'. Sworn to '+COURTS[S.oath.c]:''}. Tap the figure to turn it.</p>""")
rep("own:'Marked',pilg:'Pilgrimage',cache:'Cache opened'};","own:'Marked',pilg:'Pilgrimage',cache:'Cache opened',verdict:'Verdict',oath:'Oath'};")
rep("pilg:['pilg'],cache:['cache']}[v.k]","pilg:['pilg'],cache:['cache'],verdict:['seal',{court:v.c in G_COURT?v.c:'water'}],oath:['seal',{court:v.c in G_COURT?v.c:'water'}]}[v.k]")
# ---- a sworn Court pays more for its own seals and errands
rep("award((t.court==='own'?60:xp)+more,","award((t.court==='own'?60:xp*oathX(t.court))+more,")
rep("award((ok?250:120)*(old?.5:1)*(c&&c.dr?2:1)*(clean?1.5:1),","award((ok?250:120)*(old?.5:1)*(c&&c.dr?2:1)*(clean?1.5:1)*oathX(e.court),")
# ---- saves: a verdict is made once, so the earliest wins; an oath or a broken one, the latest
rep("wait:[0,1,2,3,4,5].map(","verd:(()=>{const v={...(b.verd||{})};for(const[k,x]of Object.entries(a.verd||{}))if(!v[k]||x.d<v[k].d)v[k]=x;return v})(),oath:[a,b].map(x=>x.oath).filter(Boolean).sort((x,y)=>x.d<y.d?1:-1)[0]||(a.broke||b.broke?null:null),broke:[a.broke,b.broke].filter(Boolean).sort((x,y)=>x.d<y.d?1:-1)[0]||null,wait:[0,1,2,3,4,5].map(")
CSS=""".verdict{border:1px solid color-mix(in srgb,var(--paint) 45%,transparent);border-radius:14px;padding:14px 16px;margin:18px 0}.verdict h3{margin-top:0}.vopt{display:block;width:100%;text-align:left;margin:8px 0}.vopt[aria-pressed=true]{border-color:var(--paint);box-shadow:0 0 0 1px var(--paint) inset}
.compass{width:220px;height:220px;display:block;margin:10px auto 0;color:var(--idle)}.compass text{font:600 7px 'Alegreya Sans',sans-serif;fill:currentColor}.compass .q{font-size:6px;opacity:.8}
.court{margin:16px 0}.court h3{margin:0 0 2px}.court h3 small{color:var(--paint);font-size:14px}.court .bar{height:6px;border-radius:3px;background:color-mix(in srgb,var(--idle) 25%,transparent);margin:6px 0 10px}.court .bar i{display:block;height:100%;border-radius:3px;background:var(--paint)}
"""
i=h.index('</style>');h=h[:i]+CSS+h[i:]
open(F,'w').write(h);print('patched')
