# Walking navigation: routes worked out on the phone from the chart's own tiles (Road-reckoning), rerouted within seconds of
# leaving the way, chimes before turns, a landing spot for objectives no path reaches, the map turned by the walker's course
# rather than a compass alone, and the veil's own correction kept out of the map.
import sys
f=sys.argv[1];s=open(f).read()
RK=open('/home/claude/long-water/tools/nav/reckon.js').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

# --- the reckoner itself, ahead of everything that asks it the way
sub("/* Relics: 5 a day, laid on paths that a walker can reach */",RK+"\n/* Relics: 5 a day, laid on paths that a walker can reach */")
sub("const ways=async q=>NB?NB('route',{points:q.map(p=>({lat:p.lat,lng:p.lng}))}):null;",
 "const waysS=async q=>NB?NB('route',{points:q.map(p=>({lat:p.lat,lng:p.lng}))}):null;\n"
 "const ways=async q=>{try{let d=0;for(let i=1;i<q.length;i++){const r=await RK.route(q[i-1],q[i],{land:25});if(!r||r.gap>25)throw 0;d+=r.len}return{routes:[{distance:d}]}}catch{return waysS(q)}};\n"
 "const fetchT=async(u,ms)=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),ms);try{return await fetch(u,{signal:c.signal})}finally{clearTimeout(t)}};")
a=s.find("const snap=async(w,max)=>{");b=s.find("};",a)+2
old=s[a:b];assert old.count("fetch(API+")==1
s=s[:a]+old.replace("const snap=async(w,max)=>{","const snapS=async(w,max)=>{").replace("await(await fetch(API+","await(await fetchT(API+").replace("?number=1`)).json()","?number=1`,8000)).json()")+\
 "\nconst snap=async(w,max)=>{let q;try{q=await RK.snap(w,max,pos)}catch{return snapS(w,max)}return q};"+s[b:]

# --- walking directions
a=s.find("let route=null,asking=0,astray=0;");b=s.find("/* ---------- Map ----------",a)
NEW=r"""let route=null,asking=0,askedAt=0,astray=0,cueAt=null;const navLog=[];
const offLim=()=>Math.max(28,Math.min(60,((pos&&pos.acc)||10)*1.5));
/* the way there: worked out here from the chart's own tiles; Apple Maps or the public server only where those have not loaded */
async function wayTo(p,t,was){
 try{const r=await RK.route(p,t,{acc:p.acc||15,keep:was&&was.edges});if(r)return{pts:r.pts,steps:r.steps,land:r.gap>8?r.land:null,gap:r.gap,edges:r.edges,src:'here'}}catch{}
 const j=await waysS([p,t])||await(await fetchT(API+`route/v1/foot/${p.lng.toFixed(5)},${p.lat.toFixed(5)};${t.lng},${t.lat}?overview=full&geometries=geojson&steps=true`,8000)).json(),q=j.routes[0];let s=0;
 const steps=q.legs[0].steps.map(x=>{const y={s,type:x.maneuver.type,mod:x.maneuver.modifier||'',name:x.name};s+=x.distance;return y});
 return{pts:q.geometry.coordinates.map(c=>({lng:c[0],lat:c[1]})),steps,src:'net'}}
/* asked again only when the walker has truly left the way: off by more than the fix can explain, twice running */
async function needRoute(t){if(t.leg!=null&&S.err&&S.err.dr){route=null;return}if(t.gate!=null){const w=ringWay(t);if(w){route=w;return}}
 if(route&&route.id===t.id){if(route.straight){if(Date.now()-route.at<12000)return}else{const a=along();if(a.off<=offLim()){astray=0;return}if(++astray<2||Date.now()-route.at<5000)return}}
 if(asking||Date.now()-askedAt<2500||!pos)return;asking=1;askedAt=Date.now();const p={...pos},was=route&&route.id===t.id&&!route.straight?route:null;
 if(!route||route.id!==t.id){route={id:t.id,at:Date.now(),straight:true,pts:[p,t],steps:[]};cum(route)}
 try{const w=await wayTo(p,t,was);if(goal()&&goal().id===t.id){route={id:t.id,at:Date.now(),...w};cum(route);astray=0;cueAt=null;if(was)rerouted();paint()}}
 catch{if(!route||route.id!==t.id){route={id:t.id,at:Date.now(),straight:true,pts:[p,t],steps:[]};cum(route)}else route.at=Date.now()}
 finally{asking=0}}
const cum=r=>{r.c=[0];for(let i=1;i<r.pts.length;i++)r.c.push(r.c[i-1]+dist(r.pts[i-1],r.pts[i]));r.len=r.c[r.c.length-1]};
/* where on the way the walker is: searched near the last place first, so a way that doubles back is not skipped ahead */
function along(){if(!route.c)cum(route);if(route._p===pos&&route._a)return route._a;const P=route.pts,n=P.length;let best={off:1e9,s:0,i:1};
 const scan=(i0,i1)=>{for(let i=Math.max(1,i0);i<Math.min(n,i1);i++){const a=off(pos,P[i-1]),b=off(pos,P[i]),dx=b.e-a.e,dy=b.n-a.n,L=dx*dx+dy*dy||1,u=clamp(-(a.e*dx+a.n*dy)/L,0,1),d=Math.hypot(a.e+u*dx,a.n+u*dy);if(d<best.off)best={off:d,s:route.c[i-1]+u*Math.sqrt(L),i}}};
 const k=route.k||1;scan(k-2,k+40);if(best.off>offLim())scan(1,n);route.k=best.i;route._p=pos;route._a=best;return best}
const nextStep=a=>route.steps.find(x=>x.s>a.s+6&&x.type!=='arrive');
/* a chime a few strides before each turn: rising for right, falling for left, level for straight on */
function cueTurn(){if(!route||route.straight||!route.steps||!pos||near)return;const a=along();if(a.off>offLim())return;const st=route.steps.find(x=>x.s>a.s-3&&x.type!=='arrive');if(!st)return;
 const to=st.s-a.s,key=route.at+':'+Math.round(st.s);if(to>28||cueAt===key)return;cueAt=key;const L=/left/.test(st.mod),R=/right/.test(st.mod);tone(...(L?[784,587]:R?[587,784]:[659,659]));if(NB&&!hush)NB('buzz').catch(()=>{});navLog.push({t:'cue',mod:st.mod,at:Date.now()})}
function rerouted(){tone(523,392,523);if(NB&&!hush)NB('buzz').catch(()=>{});navLog.push({t:'reroute',at:Date.now()});const w=turnText().replace(/<[^>]+>/g,'');if(w)toast('A new way. '+w)}
/* an objective no path reaches counts from the closest spot a walker can stand, if that is near enough to see it from */
const landed=t=>!!(route&&route.id===t.id&&route.land&&route.gap<=90&&pos&&dist(pos,route.land)<=18+Math.min(20,pos.acc||0));
const turnWord=m=>/left/.test(m)?(/sharp/.test(m)?'Sharp left':/slight/.test(m)?'Bear left':'Left'):/right/.test(m)?(/sharp/.test(m)?'Sharp right':/slight/.test(m)?'Bear right':'Right'):'Straight on';
const turnText=()=>{const t=goal();if(!t||!pos)return'';const d=dist(pos,t);if(!route||route.straight)return`Head ${card8(bear(pos,t))}. <span>${say(d)} in a straight line</span>`;
 const a=along(),left=Math.max(0,route.len-a.s),min=Math.max(1,Math.round(left/80));if(a.off>offLim())return`Off the way. <span>Finding a new one</span>`;
 if(route.land&&left<25)return`The path ends here. <span>${esc(t.name||'It')} is ${say(route.gap)} ${card8(bear(route.land,t))}, and counts from this spot</span>`;
 const st=nextStep(a),w=st?turnWord(st.mod)+(st.name?' on '+esc(st.name):'')+' in '+say(st.s-a.s):route.trail?'Follow '+(/^the /i.test(route.trail)?'':'the ')+esc(route.trail):'Straight ahead';return`${w}. <span>${say(left)}, ${min} min</span>`};

"""
s=s[:a]+NEW+s[b:]

sub("filter(t=>t&&dist(pos,t)<=reach(t))","filter(t=>t&&(dist(pos,t)<=reach(t)||landed(t)))")
sub("const t=goal();if(t&&pos)needRoute(t)}","const t=goal();if(t&&pos){needRoute(t);cueTurn()}}")

# --- which way the map turns: the walker's course while walking, the compass only when standing; the veil's nudge stays in the veil
sub("heading=Math.abs(f[2])>.75?mod(-ori.a,360):mod(deg(Math.atan2(f[0],f[1])),360)}","heading=mod((Math.abs(f[2])>.75?-ori.a:deg(Math.atan2(f[0],f[1])))+nudge,360)}")
sub("function onFix(p){\n const first=!pos;let gone=0;pos=p;","let trk=[],cog=null;\nfunction course(p){if(!p||p.acc>30)return;const now=p.t||Date.now();trk.push({lat:p.lat,lng:p.lng,t:now});trk=trk.filter(q=>now-q.t<12000);const o=trk.find(q=>dist(q,p)>=8);if(!o)return;const v=dist(o,p)/Math.max(1,(now-o.t)/1000);if(v>=.6&&v<=3.5)cog={b:bear(o,p),t:now}}\nconst mapHead=()=>cog&&pos&&(pos.t||Date.now())-cog.t<6000?cog.b:heading;\nfunction onFix(p){\n const first=!pos;let gone=0;pos=p;course(p);")
sub("meMark.setLngLat([pos.lng,pos.lat]);if(heading!=null)meMark.setRotation(heading);","meMark.setLngLat([pos.lng,pos.lat]);if(mapHead()!=null)meMark.setRotation(mapHead());")
sub("bearing:heading??map.getBearing()","bearing:mapHead()??map.getBearing()")

# --- the map: the landing spot, the last stretch off the path, and the next turn
sub("map.getSource('route').setData(rt);map.getSource('casing').setData(rt)}",
 "map.getSource('route').setData(rt);map.getSource('casing').setData(rt);const gl=goal(),L=[];if(route&&gl&&route.id===gl.id&&!route.straight){if(route.land){L.push({type:'Feature',properties:{k:'land'},geometry:{type:'Point',coordinates:[route.land.lng,route.land.lat]}},{type:'Feature',properties:{k:'gap'},geometry:{type:'LineString',coordinates:[[route.land.lng,route.land.lat],[gl.lng,gl.lat]]}})}const st=route.steps&&nextStep(along());if(st&&st.at)L.push({type:'Feature',properties:{k:'turn'},geometry:{type:'Point',coordinates:[st.at.lng,st.at.lat]}})}if(map.getSource('land'))map.getSource('land').setData({type:'FeatureCollection',features:L})}")
sub("try{map.addSource('far'","map.addSource('land',{type:'geojson',data:{type:'FeatureCollection',features:[]}});map.addLayer({id:'land-gap',type:'line',source:'land',filter:['==',['geometry-type'],'LineString'],layout:{'line-cap':'round'},paint:{'line-color':MLINE.route,'line-width':3,'line-opacity':.9,'line-dasharray':[.6,1.8]}});map.addLayer({id:'land-p',type:'circle',source:'land',filter:['==',['geometry-type'],'Point'],paint:{'circle-radius':['match',['get','k'],'turn',5,8],'circle-color':['match',['get','k'],'turn',MLINE.route,'rgba(0,0,0,0)'],'circle-stroke-color':['match',['get','k'],'turn',MP.obs,MLINE.route],'circle-stroke-width':['match',['get','k'],'turn',2,3]}});try{map.addSource('far'")
# footways and tracks read at walking zooms, where routes run on them
sub("'line-color':INK,'line-width':.8,'line-dasharray':[2,2],'line-opacity':.45}","'line-color':INK,'line-width':Z(13,.8,17,2.2),'line-dasharray':[2,1.5],'line-opacity':Z(13,.45,16,.8)}")

# --- the veil: a post at the next turn, its arrow pointing the way
sub("run+=L}g.globalAlpha=1}",r"""run+=L}g.globalAlpha=1;
  if(!route.straight&&route.steps){const a=along(),st=nextStep(a);if(st&&st.at&&st.s-a.s<80){const o=off(pos,st.at),q=pr(o.e,o.n,-1.5);if(q){const h=clamp(f*1.6/Math.max(q[2],4),46,170),x=q[0],y=q[1],cy=y-h,z=h*.2,L=/left/.test(st.mod),Rr=/right/.test(st.mod);
   g.lineCap='round';g.lineJoin='round';for(const[w,c]of[[7,C.deep],[3.5,P]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x,cy);g.stroke()}
   for(const[w,c]of[[10,C.deep],[5,P]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();if(L||Rr){const d=L?-1:1;g.moveTo(x-d*z*.7,cy-z*.8);g.lineTo(x+d*z*.7,cy);g.lineTo(x-d*z*.7,cy+z*.8)}else{g.moveTo(x-z*.8,cy+z*.6);g.lineTo(x,cy-z*.6);g.lineTo(x+z*.8,cy+z*.6)}g.stroke()}}}}}""")

sub("get route(){return route},","get route(){return route},RK,navLog,mapHead,landed,along:()=>along(),get cog(){return cog},")
open(f,'w').write(s);print('patched')
