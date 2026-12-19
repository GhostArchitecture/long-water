# The lore in the game: relics from the tiles (checked live like seals), park lines on grounds and their first Round,
# the 48 Court errands (offered only near a place of their kind, and laid past it), and the 21 Water chapters in the Codex.
import sys,json
sys.path.insert(0,'/home/claude/long-water/tools/lore')
from court_errands import E
from waters import W
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# relics from the tiles
sub("for(const s of t.seals)if(!has.has(s.id))RX.seals.push({...s,u:1});","for(const s of t.seals)if(!has.has(s.id))RX.seals.push({...s,u:1});for(const x of t.relics||[])if(!RX.relics.some(y=>y.id===x.id))RX.relics.push({...x,u:1});")
sub("...RX.relics.map(x=>({...x,court:'relic',rel:1,sub:nm[x.reach]+', relic of the Reach'}))","...RX.relics.map(x=>({...x,...(x.u&&SNAPC[x.id]?{lat:SNAPC[x.id][0],lng:SNAPC[x.id][1]}:{}),court:'relic',rel:1,sub:nm[x.reach]+', relic of the Reach'}))")
# park lines
sub("'The water was carried here by hand, one cup at a time. A ring was walked around each cup until the earth held it.'","g.m?esc(g.m):'The water was carried here by hand, one cup at a time. A ring was walked around each cup until the earth held it.'")
sub("if(G&&!i)return G[0];","if(G&&!i)return G[0];if(g.m&&!i)return esc(g.m);")
# Court errands and the Waters
CE=[{k:e[k] for k in('id','court','name','open','legs','ask','opts','ans','right','wrong','k','nm','at')}|{'cx':1} for e in E]
CV={e['id']:e['verd'] for e in E}
WA={n:{'n':name,'reg':reg,'c':ch} for n,name,reg,ch in W}
REC=json.load(open('/home/claude/water_rec.json'))
for n in WA:
    r=REC.get(n)
    if r and r[1]:WA[n]['rec']=[r[1].replace(' Source','').strip(),r[2]]
JS="""/* ---------- Court errands: written once, laid anywhere beside a place of their Court's kind, never twice ---------- */
const CERR=%s;ERR.push(...CERR);Object.assign(VERD,%s);
const courtSpot=(e,o,far=900)=>{const re=e.nm?new RegExp(e.nm,'i'):null;return WILD.filter(s=>(!s.u||SNAPC[s.id])&&e.k.includes(s.sort)&&(!re||re.test(s.name))&&dist(o,s)<far&&dist(o,s)>120).sort((a,b)=>dist(o,a)-dist(o,b))[0]||null};
/* ---------- The 21 Waters ---------- */
const WATERS=%s;
const readWater=c=>{const w=WATERS[c];if(!w)return;reader(`<h2>${esc(w.c?w.n:w.reg)}</h2><p class="dim">${esc(w.reg)}. ${w.c?'One of the 21 Waters of the Long Water':'Held: record only, no Order myth, until written with the communities whose waters these are'}.</p>${w.c?`<p class="lore">${esc(w.c)}</p>`:''}${w.rec?`<div class="record"><strong>On record</strong><p>${esc(w.rec[0])}</p><a href="${esc(w.rec[1])}" target="_blank" rel="noopener">Source</a></div>`:''}${w.c?hear(w.c):''}`)};
""" % (json.dumps(CE,ensure_ascii=False),json.dumps(CV,ensure_ascii=False),json.dumps(WA,ensure_ascii=False))
sub("const waterNow=",JS+"const waterNow=")
sub("const offered=()=>{const a=arcNext(),l=ERR.filter(e=>!e.final&&!e.w&&!S.done[e.id]);return a?[a,...l.slice(0,2)]:l.length?l.slice(0,3):ERR.filter(e=>e.final&&!S.done[e.id])};",
    "const offered=()=>{const a=arcNext(),l=ERR.filter(e=>!e.final&&!e.w&&!e.cx&&!S.done[e.id]),c=pos?CERR.filter(e=>!S.done[e.id]&&courtSpot(e,pos)):[],m=[...l.slice(0,2),...c.slice(0,1),...l.slice(2),...c.slice(1)];return a?[a,...m.slice(0,2)]:m.length?m.slice(0,3):ERR.filter(e=>e.final&&!S.done[e.id])};")
sub("const b=b0+k*97,raw=[move(o,R,b-35),move(o,R*1.1,b+35)];","const b=b0+k*97,raw=[move(o,R,b-35),move(o,R*1.1,b+35)];{const E=ERR.find(x=>x.id===id),an=E&&E.cx&&!k?courtSpot(E,o,R*1.6):null;if(an)raw[0]={lat:an.lat,lng:an.lng}}")
sub("else if(d.courts)readCourts();","else if(d.courts)readCourts();else if(d.water)readWater(d.water);")
sub('<button class="item" data-journal="1">','${(()=>{const w=WATERS[waterNow()];return w?`<button class="item" data-water="${waterNow()}"><span class="kg">${glyphSVG(\'rseal\')}</span><span><b>${esc(w.c?w.n:w.reg)}</b><small>The Water you stand in${w.c?\'\':\', held\'}</small></span><span class="x">Read</span></button>`:\'\'})()}<button class="item" data-journal="1">')
sub('window.__lw={tiles,','window.__lw={tiles,CERR,courtSpot,readWater,WATERS,get WILD(){return WILD},')
open(f,'w').write(s);print('patched')
