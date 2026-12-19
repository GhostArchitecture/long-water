# Water sets in the game: worn pieces fall only in caches opened inside their Water; the badge is given when every
# keepsake of that Water is found (now, or as soon as its art arrives). The sets live on each Water's page in the log.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
sub("const pool=Object.values(GEAR).filter(i=>(i.tier||0)===t),fresh=pool.filter(i=>!W.have[i.id]);","const ww=waterNow(),pool=Object.values(GEAR).filter(i=>(i.tier||0)===t&&!i.earn&&(!i.w||i.w===ww)),fresh=pool.filter(i=>!W.have[i.id]);")
sub("if(pool.length<CAT_N()[t]){S.wait","if(pool.filter(i=>!i.w).length<CAT_N()[t]){S.wait")
sub("const f=Object.values(GEAR).filter(i=>(i.tier||0)===t&&!wardNow().have[i.id]);","const f=Object.values(GEAR).filter(i=>(i.tier||0)===t&&!i.w&&!i.earn&&!wardNow().have[i.id]);")
# badges
sub("function ksRoll(cid){","function ksBadge(){if(!KS||!AV)return[];const W=wardNow(),got=Object.values(GEAR).filter(i=>i.earn&&i.w&&!W.have[i.id]&&ksDone(i.w));for(const i of got)W.have[i.id]={n:1,d:dayKey()};if(got.length)save();return got}\nfunction ksRoll(cid){")
sub("if(!it||K[h])return null;K[h]={d:dayKey()};return it}","if(!it||K[h])return null;K[h]={d:dayKey()};it.badges=ksBadge();return it}")
sub("KS=await(await fetch('keepsakes.json')).json();for(const x of KS.items)KSI[x[0]]=x}catch{}","KS=await(await fetch('keepsakes.json')).json();for(const x of KS.items)KSI[x[0]]=x;ksBadge()}catch{}")
sub("GEAR=Object.fromEntries((AV.items||[]).map(i=>[i.id,i]));waits();","GEAR=Object.fromEntries((AV.items||[]).map(i=>[i.id,i]));waits();ksBadge();")
sub("<small>The keepsake of the ${esc(it.r)}. ${esc(it.line)}</small></div></div>`:'';","<small>The keepsake of the ${esc(it.r)}. ${esc(it.line)}</small></div></div>${(it.badges||[]).map(b=>`<p class=\"lore\">Every keepsake of ${esc(WATERS[b.w].n.replace(/^The /,'the '))} is found. You are given ${esc(/^(A|The) /.test(b.n)?b.n.replace(/^(A|The) /,m=>m.toLowerCase()):'the '+b.n[0].toLowerCase()+b.n.slice(1))}, and the title ${esc(ksTitle(b.w))}.</p>`).join('')}`:'';")
# the main log counts the original sets only; the Water sets sit on their Water's page
sub("const W=wardNow(),A=AV.catalog||{sets:[]},items=Object.values(GEAR),","const W=wardNow(),A=AV.catalog||{sets:[]},items=Object.values(GEAR).filter(i=>!i.w),")
sub("${Object.keys(W.have).filter(k=>GEAR[k]&&(GEAR[k].tier||0)===i).length} of ${CAT_N()[i]}","${Object.keys(W.have).filter(k=>GEAR[k]&&!GEAR[k].w&&(GEAR[k].tier||0)===i).length} of ${CAT_N()[i]}")
sub("A whole subregion earns a title; the whole Water a greater one.</p>${ksDone(w)?","A whole subregion earns a title; the whole Water a greater one.</p>${(()=>{const ws=AV&&(AV.catalog.wsets||[]).find(x=>x[0]===w);if(!ws)return'';const H=wardNow().have,l=Object.values(GEAR).filter(i=>i.w===w),k=l.filter(i=>H[i.id]).length;return`<h3>${esc(ws[1])} <small class=\"dim\">${k} of ${ws[2]}</small></h3><p class=\"dim\">Its worn pieces fall only in caches opened inside this Water. The badge is given for every keepsake.</p><div class=\"clog\">${l.map(i=>`<button class=\"ci${H[i.id]?' got':''}\" data-logit=\"${i.id}\" aria-label=\"${H[i.id]?esc(i.n):'Not yet found: '+(i.earn?'the badge':i.slot)}\"><canvas width=\"44\" height=\"44\" data-ic=\"${i.id}\"></canvas></button>`).join('')}${ws[2]>l.length?`<span class=\"cmore\">${ws[2]-l.length} still being drawn</span>`:''}</div>`})()}${ksDone(w)?")
sub("ksPaint();$('kslog').onclick=readLog}","ksPaint();if(AV)document.querySelectorAll('#read canvas[data-ic]').forEach(c=>pieceIcon(c,GEAR[c.dataset.ic],!!wardNow().have[c.dataset.ic]));$('kslog').onclick=readLog}")
# where a piece comes from
old="${tn} ${sl.toLowerCase()}. ${esc(it.set||'')}. One cache in ${od.toLocaleString()} holds a ${tn.toLowerCase()} piece.</p>"
sub(old,"${pieceFrom(it)}</p>",2)
sub("function readLogIt(id){","const pieceFrom=it=>{const[tn,od]=TIERS[it.tier||0],sl=WSLOT.find(s=>s[0]===it.slot)[1],wn=it.w&&WATERS[it.w]?WATERS[it.w].n.replace(/^The /,'the '):'';return it.earn?`Badge. ${esc(it.set||'')}. Given for finding every keepsake of ${esc(wn)}.`:`${tn} ${it.w&&it.slot==='weapon'?'tool':sl.toLowerCase()}. ${esc(it.set||'')}. One cache in ${od.toLocaleString()} holds a ${tn.toLowerCase()} piece${wn?`; this one only in caches opened inside ${esc(wn)}`:''}.`};\nfunction readLogIt(id){")
s=s.replace("holds a ${tn.toLowerCase()} piece","holds ${/^U/.test(tn)?'an':'a'} ${tn.toLowerCase()} piece").replace("A ${tn.toLowerCase()} one","${/^U/.test(tn)?'An':'A'} ${tn.toLowerCase()} one")
sub("ksTitles,bearTitle,","ksTitles,bearTitle,ksBadge,pieceFrom,")
open(f,'w').write(s);print('patched')
