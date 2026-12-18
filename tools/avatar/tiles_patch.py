F='/home/claude/blueblaze/app/index.html';h=open(F).read()
def rep(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:80]);h=h.replace(a,b)
# ---- the Reach data: a base file, plus river-basin tiles loaded around you; seals from tiles are checked live before they show
rep("async function reaches(){try{RX=await(await fetch('reaches.json')).json();const nm=Object.fromEntries(RX.reaches.map(r=>[r.id,r.name]));BAS=",
"""/* Reach tiles: the country is cut by river basin (HUC4). Tiles near you load on the way; their seals are checked live
   against the walking network before they show, and the result is kept on this phone */
let TIX=null,TLOAD={},SNAPC={};try{SNAPC=JSON.parse(localStorage.getItem('longwater.snap')||'{}')}catch{}
const SLIM={'covered bridge':60,bridge:45,lock:150,mill:150,dam:200,falls:250,spring:250,preserve:2000,park:2000,district:150};
async function tiles(){if(!pos)return;try{if(!TIX)TIX=await(await fetch('packs/index.json')).json()}catch{return}
 const near=TIX.filter(([id,x0,y0,x1,y1])=>!TLOAD[id]&&pos.lng>x0-1.2&&pos.lng<x1+1.2&&pos.lat>y0-.9&&pos.lat<y1+.9);if(!near.length)return;
 for(const[id]of near)TLOAD[id]='…';const got=await Promise.all(near.map(([id])=>fetch('packs/'+id+'.json').then(r=>r.json()).catch(()=>null)));
 let n=0;for(let i=0;i<near.length;i++){const t=got[i];if(!t){delete TLOAD[near[i][0]];continue}TLOAD[near[i][0]]=1;n++;const has=new Set(RX.seals.map(s=>s.id)),hr=new Set(RX.reaches.map(r=>r.id)),hb=new Set(RX.basins.map(b=>b.id));
  for(const s of t.seals)if(!has.has(s.id))RX.seals.push({...s,u:1});for(const r of t.reaches)if(!hr.has(r.id))RX.reaches.push(r);for(const b of t.basins)if(!hb.has(b.id))RX.basins.push(b)}
 if(n)rebuild()}
let checking=false;async function checkNear(){if(checking||!pos||fast||!RX)return;const L=has('Long Sight'),q=WILD.filter(s=>s.u&&!(s.id in SNAPC)&&dist(pos,s)<(L?4.5:2.5)*MI).sort((a,b)=>dist(pos,a)-dist(pos,b)).slice(0,6);if(!q.length)return;checking=true;let ch=0;
 for(const s of q){try{const lim=SLIM[s.sort]||80,p=await snap({lat:s.lat,lng:s.lng},lim);SNAPC[s.id]=p?[+p.lat.toFixed(5),+p.lng.toFixed(5)]:0;if(p){s.lat=SNAPC[s.id][0];s.lng=SNAPC[s.id][1]}ch=1}catch{break}await nap(1100)}
 checking=false;if(ch){try{localStorage.setItem('longwater.snap',JSON.stringify(SNAPC))}catch{}target();paint()}}
async function reaches(){try{RX=await(await fetch('reaches.json')).json();rebuild();tiles()}catch{}}
function rebuild(){const nm=Object.fromEntries([...RX.basins.map(b=>[b.id,b.name]),...RX.reaches.map(r=>[r.id,r.name])]);BAS=""")
rep("PL=(RX.places||[]).map(([q,n,role,lat,lng])=>({q,n,role,lat,lng}));chartReaches();WILD=[...RX.seals.map(x=>({...x,court:'reach',",
    "PL=(RX.places||[]).map(([q,n,role,lat,lng])=>({q,n,role,lat,lng}));chartReaches();WILD=[...RX.seals.map(x=>({...x,...(x.u&&SNAPC[x.id]?{lat:SNAPC[x.id][0],lng:SNAPC[x.id][1]}:{}),court:'reach',")
rep("...RX.relics.map(x=>({...x,court:'relic',rel:1,sub:nm[x.reach]+', relic of the Reach'}))];target();paint()}catch{}}",
    "...RX.relics.map(x=>({...x,court:'relic',rel:1,sub:nm[x.reach]+', relic of the Reach'}))];farAt=null;target();paint()}")
rep("const wild=()=>{if(!pos)return[];const L=has('Long Sight');return WILD.filter(s=>!lit(s.id)&&",
    "const wild=()=>{if(!pos)return[];const L=has('Long Sight');return WILD.filter(s=>(!s.u||SNAPC[s.id])&&!lit(s.id)&&")
# ---- every seal within 60 miles drawn small on the chart, at any zoom
rep("chartReaches();chartFrame();map.on('zoom',chartFrame);",
    "map.addSource('far',{type:'geojson',data:{type:'FeatureCollection',features:[]}});map.addLayer({id:'far',type:'circle',source:'far',paint:{'circle-radius':['interpolate',['linear'],['zoom'],5,1.6,9,2.6,13,4],'circle-color':['case',['==',['get','lit'],1],C.flame,['==',['get','u'],1],CH_DAY.ink,CH_DAY.ink],'circle-opacity':['case',['==',['get','u'],1],.45,.85],'circle-stroke-color':CH_DAY.paper,'circle-stroke-width':.8}});map.on('click','far',e=>{const f=e.features&&e.features[0];if(!f)return;const p=f.properties;toast(p.n+'. '+(p.s||'')+(pos?'. '+say(dist(pos,{lat:e.lngLat.lat,lng:e.lngLat.lng})):''))});chartReaches();chartFrame();map.on('zoom',chartFrame);")
rep(" netPaint();\n if(follow)map.easeTo(",
    " netPaint();farPaint(want);\n if(follow)map.easeTo(")
rep("/* With no map tiles: a tracker with you at the center, heading up */",
"""let farAt=null;function farPaint(want){if(!mapOK||!pos||!map.getSource('far'))return;if(farAt&&dist(farAt,pos)<400&&farAt.n===Object.keys(S.found).length)return;farAt={...pos,n:Object.keys(S.found).length};
 const f=[];for(const s of [...STOPS,...WILD])if(!want[s.id]&&dist(pos,s)<60*MI)f.push({type:'Feature',properties:{n:s.name,s:s.sub||COURTS[s.court]||'',lit:lit(s.id)?1:0,u:s.u&&!SNAPC[s.id]?1:0},geometry:{type:'Point',coordinates:[s.lng,s.lat]}});
 map.getSource('far').setData({type:'FeatureCollection',features:f})}
/* With no map tiles: a tracker with you at the center, heading up */""")
# ---- the Codex lists the nearest Reaches, not every one loaded
rep("return pos?[...RX.reaches].sort((a,b)=>(inside(pos,b.outline)-inside(pos,a.outline))||dist(pos,c(a))-dist(pos,c(b))):RX.reaches})().map(r=>{",
    "return(pos?[...RX.reaches].sort((a,b)=>(inside(pos,b.outline)-inside(pos,a.outline))||dist(pos,c(a))-dist(pos,c(b))):RX.reaches).slice(0,12)})().map(r=>{")
h=h.replace("window.__lw={wild,","window.__lw={tiles,checkNear,get SNAPC(){return SNAPC},get TLOAD(){return TLOAD},wild,",1)
open(F,'w').write(h);print('patched')
