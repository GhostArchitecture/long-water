/* ---------- Road-reckoning: walking routes worked out on the phone, from the same map tiles the chart is drawn from ----------
   The walkable ways of each z14 tile become a graph; a route is an A* search from every way within reach of the walker to every
   way near the objective, so it starts on the path you are actually beside and lands at the closest spot a walker can reach.
   No outside server: reroutes are instant and work wherever the map itself has loaded. */
const RK=(()=>{
 const Z=14,TIL=new Map(),R=6371008,rd=x=>x*Math.PI/180;
 let tmpl=null;
 /* --- the smallest vector-tile reader that will do: two layers, lines only --- */
 function pbf(buf){let p=0;const b=buf,
  v=()=>{let r=0,s=0,c;do{c=b[p++];r+=(c&127)*Math.pow(2,s);s+=7}while(c>=128);return r},
  skip=t=>{if(t===0)v();else if(t===1)p+=8;else if(t===2){const l=v();p+=l}else if(t===5)p+=4},
  str=(e)=>{let s='';const d=new TextDecoder();s=d.decode(b.subarray(p,e));p=e;return s};
  return{get p(){return p},set p(x){p=x},v,skip,str,b}}
 function value(r,end){let out=null;while(r.p<end){const k=r.v(),f=k>>3,t=k&7;
  if(f===1&&t===2){const l=r.v();out=r.str(r.p+l)}else if(f===2&&t===5){out=new DataView(r.b.buffer,r.b.byteOffset+r.p,4).getFloat32(0,true);r.p+=4}
  else if(f===3&&t===1){out=new DataView(r.b.buffer,r.b.byteOffset+r.p,8).getFloat64(0,true);r.p+=8}
  else if(f===4||f===5){out=r.v()}else if(f===6){const n=r.v();out=n%2?-(n+1)/2:n/2}else if(f===7){out=!!r.v()}else r.skip(t)}return out}
 function layer(r,end,want){let name='',ext=4096;const keys=[],vals=[],feats=[];
  while(r.p<end){const k=r.v(),f=k>>3,t=k&7;
   if(f===1&&t===2){const l=r.v();name=r.str(r.p+l);if(!want.includes(name)){r.p=end;return null}}
   else if(f===2&&t===2){const l=r.v(),e=r.p+l;let tags=[],geom=[],type=0;
    while(r.p<e){const k2=r.v(),f2=k2>>3,t2=k2&7;
     if(f2===2&&t2===2){const l2=r.v(),e2=r.p+l2;while(r.p<e2)tags.push(r.v())}
     else if(f2===3)type=r.v();
     else if(f2===4&&t2===2){const l2=r.v(),e2=r.p+l2;while(r.p<e2)geom.push(r.v())}
     else r.skip(t2)}
    feats.push({tags,geom,type})}
   else if(f===3&&t===2){const l=r.v();keys.push(r.str(r.p+l))}
   else if(f===4&&t===2){const l=r.v();vals.push(value(r,r.p+l))}
   else if(f===5)ext=r.v();else r.skip(t)}
  return{name,ext,feats:feats.map(q=>{const pr={};for(let i=0;i<q.tags.length;i+=2)pr[keys[q.tags[i]]]=vals[q.tags[i+1]];return{type:q.type,pr,geom:q.geom}})}}
 function decode(buf,want){const r=pbf(buf),out={};while(r.p<buf.length){const k=r.v(),f=k>>3,t=k&7;if(f===3&&t===2){const l=r.v(),e=r.p+l,L=layer(r,e,want);r.p=e;if(L)out[L.name]=L}else r.skip(t)}return out}
 function lines(g){const out=[];let x=0,y=0,cur=null;for(let i=0;i<g.length;){const c=g[i++],id=c&7,n=c>>3;
  if(id===1||id===2){for(let j=0;j<n;j++){const dx=g[i++],dy=g[i++];x+=dx%2?-(dx+1)/2:dx/2;y+=dy%2?-(dy+1)/2:dy/2;if(id===1){cur=[];out.push(cur)}cur.push([x,y])}}}return out}
 /* --- what a walker may use, and how willingly. Driveways lead to homes: a last resort only --- */
 const BAN=new Set(['motorway','raceway','rail','transit','bus_guideway','ferry','aerialway','busway']);
 function cost(pr){const c=pr.class||'';if(BAN.has(c)||/_construction$/.test(c)||pr.ramp===1&&/motorway|trunk/.test(c)||pr.expressway===1||pr.indoor===1)return 0;
  if(pr.foot==='no'||(pr.access==='no'&&!/yes|designated|permissive/.test(pr.foot||'')))return 0;
  const s=pr.subclass||'',sv=pr.service||'';if(s==='platform'||s==='corridor'||s==='elevator')return 0;
  if(c==='path')return s==='steps'?1.3:s==='cycleway'?1.1:s==='bridleway'?1.2:1;
  if(c==='track')return 1.05;if(c==='minor')return 1;if(c==='service')return sv==='driveway'?3:sv==='parking_aisle'?1.15:sv==='drive-through'?4:1.08;
  if(c==='tertiary')return 1.05;if(c==='secondary')return 1.12;if(c==='primary')return 1.25;if(c==='trunk')return 2.2;return 1.2}
 const NAMED=new Set(['minor','tertiary','secondary','primary','trunk','service','path','track']);
 /* --- tile coordinates --- */
 const tileOf=(lat,lng)=>{const n=1<<Z;return[Math.floor((lng+180)/360*n),Math.floor((1-Math.log(Math.tan(rd(lat))+1/Math.cos(rd(lat)))/Math.PI)/2*n)]};
 const ll=(X,Y,E)=>{const n=(1<<Z)*E,lng=X/n*360-180,lat=Math.atan(Math.sinh(Math.PI*(1-2*Y/n)))*180/Math.PI;return{lat,lng}};
 async function url(){if(tmpl)return tmpl;const j=await(await fetch('https://tiles.openfreemap.org/planet')).json();tmpl=j.tiles[0];return tmpl}
 /* one tile: its walkable segments in global integer coordinates, and the names along them */
 async function tile(x,y){const k=x+'/'+y;if(TIL.has(k))return TIL.get(k);const p=(async()=>{const u=(await url()).replace('{z}',Z).replace('{x}',x).replace('{y}',y);
  const ctl=new AbortController(),tm=setTimeout(()=>ctl.abort(),9000);let buf;try{buf=new Uint8Array(await(await fetch(u,{signal:ctl.signal})).arrayBuffer())}finally{clearTimeout(tm)}
  const L=decode(buf,['transportation','transportation_name']),T=L.transportation,N=L.transportation_name,segs=[],names=[];if(!T)return{segs,names,E:4096};const E=T.ext,ox=x*E,oy=y*E;
  if(N)for(const f of N.feats){const nm=f.pr.name||f.pr.ref;if(!nm||f.type!==2)continue;for(const l of lines(f.geom))for(let i=1;i<l.length;i++)names.push([ox+l[i-1][0],oy+l[i-1][1],ox+l[i][0],oy+l[i][1],nm])}
  for(const f of T.feats){if(f.type!==2)continue;const w=cost(f.pr);if(!w)continue;const lay=(f.pr.layer||0)+(f.pr.brunnel?100:0);
   for(const l of lines(f.geom))for(let i=1;i<l.length;i++){const a=l[i-1],b=l[i];if(a[0]===b[0]&&a[1]===b[1])continue;segs.push([ox+a[0],oy+a[1],ox+b[0],oy+b[1],w,lay,f.pr.class])}}
  return{segs,names,E}})();TIL.set(k,p);p.catch(()=>TIL.delete(k));return p}
 /* --- the graph over a set of tiles: shared vertices join, and ways that end on another way are joined to it --- */
 function graph(tiles){const E=tiles[0].E,node=new Map(),adj=new Map(),seen=new Set(),names=new Map(),segs=[];
  const id=(X,Y)=>{const k=X*1e8+Y;if(!node.has(k)){node.set(k,[X,Y]);adj.set(k,[])}return k};
  const nseg=[];for(const t of tiles){nseg.push(...t.names);for(const s of t.segs){const a=s[0]*1e8+s[1],b=s[2]*1e8+s[3],key=a<b?a+'|'+b:b+'|'+a;if(seen.has(key))continue;seen.add(key);segs.push(s)}}
  /* a way that ends on the middle of another (its shared point thinned away by the tiles) is joined there */
  const C=24,grid=new Map(),cell=(X,Y)=>Math.floor(X/C)+':'+Math.floor(Y/C);
  segs.forEach((s,i)=>{const x0=Math.min(s[0],s[2]),x1=Math.max(s[0],s[2]),y0=Math.min(s[1],s[3]),y1=Math.max(s[1],s[3]);for(let gx=Math.floor(x0/C);gx<=Math.floor(x1/C);gx++)for(let gy=Math.floor(y0/C);gy<=Math.floor(y1/C);gy++){const k=gx+':'+gy;if(!grid.has(k))grid.set(k,[]);grid.get(k).push(i)}});
  const deg=new Map();for(const s of segs)for(const k of[s[0]*1e8+s[1],s[2]*1e8+s[3]])deg.set(k,(deg.get(k)||0)+1);
  const cuts=new Map();/* segment index -> points to split at */
  for(const[k,d]of deg){if(d!==1)continue;const X=Math.floor(k/1e8),Y=k-X*1e8,c=grid.get(cell(X,Y))||[];let best=null;
   for(const i of c){const s=segs[i];if((s[0]===X&&s[1]===Y)||(s[2]===X&&s[3]===Y))continue;const dx=s[2]-s[0],dy=s[3]-s[1],L=dx*dx+dy*dy,u=((X-s[0])*dx+(Y-s[1])*dy)/L;if(u<=0.02||u>=0.98)continue;const px=s[0]+u*dx,py=s[1]+u*dy,d2=(px-X)**2+(py-Y)**2;if(d2<=9&&(!best||d2<best[1]))best=[i,d2,u]}
   if(best){if(!cuts.has(best[0]))cuts.set(best[0],[]);cuts.get(best[0]).push([best[2],X,Y])}}
  const add=(a,b,w,c)=>{const A=node.get(a),B=node.get(b),m=metres(A,B,E);adj.get(a).push([b,m*w,m,c]);adj.get(b).push([a,m*w,m,c])};
  segs.forEach((s,i)=>{const pts=[[0,s[0],s[1]],...(cuts.get(i)||[]).sort((p,q)=>p[0]-q[0]),[1,s[2],s[3]]];for(let j=1;j<pts.length;j++){const a=id(pts[j-1][1],pts[j-1][2]),b=id(pts[j][1],pts[j][2]);if(a!==b)add(a,b,s[4],s[6])}});
  const ngrid=new Map();nseg.forEach((s,i)=>{for(const[X,Y]of[[s[0],s[1]],[(s[0]+s[2])/2,(s[1]+s[3])/2],[s[2],s[3]]]){const k=cell(X,Y);if(!ngrid.has(k))ngrid.set(k,[]);const a=ngrid.get(k);if(a[a.length-1]!==i)a.push(i)}});
  return{E,node,adj,names,grid,segs,C,cell,nseg,ngrid}}
 const metres=(A,B,E)=>{const a=ll(A[0],A[1],E),b=ll(B[0],B[1],E);return hav(a,b)};
 const hav=(a,b)=>{const dLa=rd(b.lat-a.lat),dLo=rd(b.lng-a.lng),h=Math.sin(dLa/2)**2+Math.cos(rd(a.lat))*Math.cos(rd(b.lat))*Math.sin(dLo/2)**2;return 2*R*Math.asin(Math.sqrt(h))};
 const glob=(p,E)=>{const n=(1<<Z)*E;return[(p.lng+180)/360*n,(1-Math.log(Math.tan(rd(p.lat))+1/Math.cos(rd(p.lat)))/Math.PI)/2*n]};
 /* the ways within r metres of p: where on each the walker would step on */
 function near(G,p,r,max){const[X,Y]=glob(p,G.E),u=hav(p,ll(X+1,Y,G.E)),ru=r/u,out=[],seen=new Set();
  for(let gx=Math.floor((X-ru)/G.C);gx<=Math.floor((X+ru)/G.C);gx++)for(let gy=Math.floor((Y-ru)/G.C);gy<=Math.floor((Y+ru)/G.C);gy++)for(const i of G.grid.get(gx+':'+gy)||[]){if(seen.has(i))continue;seen.add(i);
   const s=G.segs[i],dx=s[2]-s[0],dy=s[3]-s[1],L=dx*dx+dy*dy,t=Math.max(0,Math.min(1,((X-s[0])*dx+(Y-s[1])*dy)/L)),px=s[0]+t*dx,py=s[1]+t*dy,d=Math.hypot(px-X,py-Y)*u;
   if(d<=r)out.push({i,t,d,at:ll(px,py,G.E),a:s[0]*1e8+s[1],b:s[2]*1e8+s[3],w:s[4]})}
  return out.sort((x,y)=>x.d-y.d).slice(0,max)}
 /* A* from the walker's candidate entries to the objective's candidate landings. Old route edges cost a little less, so a reroute keeps to it */
 function search(G,from,to,opt={}){const S=near(G,from,opt.r||Math.max(25,Math.min(70,(opt.acc||10)*1.6)),10),T=near(G,to,opt.land||70,10);if(!S.length||!T.length)return null;
  const keep=opt.keep||new Set(),off=opt.off||1.6,offT=opt.offT||2.5,goalN=new Map();
  for(const c of T){const A=G.node.get(c.a),B=G.node.get(c.b),la=hav(ll(A[0],A[1],G.E),c.at),lb=hav(ll(B[0],B[1],G.E),c.at),fin=c.d*offT;
   for(const[k,m]of[[c.a,la],[c.b,lb]]){const v=m*c.w+fin;if(!goalN.has(k)||goalN.get(k).v>v)goalN.set(k,{v,c,m})}}
  const g=new Map(),prev=new Map(),open=new Heap(),ends=[...goalN.keys()].map(k=>{const N=G.node.get(k);return ll(N[0],N[1],G.E)}),
   h=k=>{const N=G.node.get(k),q=ll(N[0],N[1],G.E);let m=1e12;for(const e of ends)m=Math.min(m,hav(q,e));return m};
  for(const c of S){const A=G.node.get(c.a),B=G.node.get(c.b),la=hav(ll(A[0],A[1],G.E),c.at),lb=hav(ll(B[0],B[1],G.E),c.at),on=c.d*off;
   for(const[k,m]of[[c.a,la],[c.b,lb]]){const v=on+m*c.w;if(!g.has(k)||g.get(k)>v){g.set(k,v);prev.set(k,{s:c});open.push(k,v+h(k))}}}
  let best=null,bestV=1e18;
  /* landing on the very way the walker stands on */
  for(const c of S)for(const t of T)if(c.i===t.i){const s=G.segs[c.i],L=metres([s[0],s[1]],[s[2],s[3]],G.E),v=c.d*off+Math.abs(c.t-t.t)*L*c.w+t.d*offT;if(v<bestV){bestV=v;best={same:[c,t]}}}
  const done=new Set();let n=0;
  while(open.size){const[k,f]=open.pop();if(done.has(k))continue;done.add(k);if(f>=bestV)break;if(++n>400000)break;const gk=g.get(k);
   if(goalN.has(k)){const v=gk+goalN.get(k).v;if(v<bestV){bestV=v;best={k}}}
   for(const[o,w,m]of G.adj.get(k)){const v=gk+(keep.has(k<o?k+'|'+o:o+'|'+k)?w*.85:w);if(!g.has(o)||v<g.get(o)){g.set(o,v);prev.set(o,{k});open.push(o,v+h(o))}}}
  if(!best)return null;
  if(best.same){const[c,t]=best.same;return{pts:[from,c.at,t.at],keys:[],land:t.at,gap:t.d,entry:c.at,cost:bestV}}
  const keys=[];let k=best.k;while(prev.get(k)&&prev.get(k).k!=null){keys.push(k);k=prev.get(k).k}keys.push(k);keys.reverse();const s=prev.get(keys[0]).s,t=goalN.get(best.k).c;
  const pts=[from,s.at,...keys.map(k=>{const N=G.node.get(k);return ll(N[0],N[1],G.E)}),t.at];return{pts,keys,land:t.at,gap:t.d,entry:s.at,cost:bestV}}
 class Heap{constructor(){this.a=[]}get size(){return this.a.length}push(k,v){const a=this.a;a.push([k,v]);let i=a.length-1;while(i){const p=(i-1)>>1;if(a[p][1]<=a[i][1])break;[a[p],a[i]]=[a[i],a[p]];i=p}}
  pop(){const a=this.a,top=a[0],last=a.pop();if(a.length){a[0]=last;let i=0;for(;;){const l=2*i+1,r=l+1;let m=i;if(l<a.length&&a[l][1]<a[m][1])m=l;if(r<a.length&&a[r][1]<a[m][1])m=r;if(m===i)break;[a[m],a[i]]=[a[i],a[m]];i=m}}return top}}
 /* turns: only where ways meet, or the name changes, and the bend is real */
 function steps(G,r){const P=r.pts,keys=r.keys,out=[];let s=0;const brg=(a,b)=>{const y=Math.sin(rd(b.lng-a.lng))*Math.cos(rd(b.lat)),x=Math.cos(rd(a.lat))*Math.sin(rd(b.lat))-Math.sin(rd(a.lat))*Math.cos(rd(b.lat))*Math.cos(rd(b.lng-a.lng));return(Math.atan2(y,x)*180/Math.PI+360)%360};
  const nameAt=i=>{if(i<1||i>=P.length-1)return'';let j=i+1,run=0;while(j<P.length-1&&run+hav(P[j-1],P[j])<20){run+=hav(P[j-1],P[j]);j++}const L=hav(P[j-1],P[j])||1,w=Math.min(1,Math.max(0,(20-run)/L)),m={lat:P[j-1].lat+(P[j].lat-P[j-1].lat)*w,lng:P[j-1].lng+(P[j].lng-P[j-1].lng)*w},[X,Y]=glob(m,G.E),u=hav(m,ll(X+1,Y,G.E)),wb=brg(P[i],m),ru=13/u,cr=Math.ceil(ru/G.C);let best=null,bd=ru*ru;
   for(let gx=Math.floor(X/G.C)-cr;gx<=Math.floor(X/G.C)+cr;gx++)for(let gy=Math.floor(Y/G.C)-cr;gy<=Math.floor(Y/G.C)+cr;gy++)for(const n of G.ngrid.get(gx+':'+gy)||[]){const s=G.nseg[n],dx=s[2]-s[0],dy=s[3]-s[1],L=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((X-s[0])*dx+(Y-s[1])*dy)/L)),d=(s[0]+t*dx-X)**2+(s[1]+t*dy-Y)**2;if(d>=bd)continue;
    const sa=Math.atan2(dx,-dy)*180/Math.PI,dd=Math.abs(((sa-wb)%180+270)%180-90);if(dd<25){bd=d;best=s[4]}}return best||''};
  const cum=[0];for(let i=1;i<P.length;i++)cum.push(cum[i-1]+hav(P[i-1],P[i]));
  for(let i=2;i<P.length-1;i++){const k=keys[i-2];if(k==null)continue;const d=(G.adj.get(k)||[]).length;let j=i+1;while(j<P.length-1&&hav(P[i],P[j])<8)j++;let q=i-1;while(q>0&&hav(P[q],P[i])<8)q--;
   const a=brg(P[q],P[i]),b=brg(P[i],P[j]),t=((b-a+540)%360)-180,nIn=nameAt(i-1),nOut=nameAt(i);if(Math.abs(t)<30)continue;if(d<3&&Math.abs(t)<60)continue;
   const mod=Math.abs(t)<30?'straight':Math.abs(t)<60?(t>0?'slight right':'slight left'):Math.abs(t)<135?(t>0?'right':'left'):(t>0?'sharp right':'sharp left');
   if(out.length&&cum[i]-out[out.length-1].s<10)continue;out.push({s:cum[i],type:'turn',mod,name:nOut,at:P[i]})}
  out.push({s:cum[cum.length-1],type:'arrive',mod:'',name:'',at:P[P.length-1]});return out}
 /* the public face: a route from p to t, with the tiles that cover both and a margin */
 async function route(p,t,opt={}){const pad=opt.pad||350,la=[p.lat,t.lat],ln=[p.lng,t.lng],dLa=pad/111195,dLo=pad/(111195*Math.cos(rd(p.lat)));
  const[x0,y1]=tileOf(Math.min(...la)-dLa,Math.min(...ln)-dLo),[x1,y0]=tileOf(Math.max(...la)+dLa,Math.max(...ln)+dLo);if((x1-x0+1)*(y1-y0+1)>16)return null;
  const ts=[];for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)ts.push(tile(x,y));const tiles=await Promise.all(ts),key=`${x0},${y0},${x1},${y1}`;
  if(!route.G||route.key!==key){route.G=graph(tiles);route.key=key}const G=route.G,r=search(G,p,t,opt);if(!r)return null;r.steps=steps(G,r);r.edges=new Set();for(let i=1;i<r.keys.length;i++){const a=r.keys[i-1],b=r.keys[i];r.edges.add(a<b?a+'|'+b:b+'|'+a)}r.len=0;for(let i=1;i<r.pts.length;i++)r.len+=hav(r.pts[i-1],r.pts[i]);return r}
 /* where to lay a mark near p: the closest point on a footway, street or track (never a driveway or a parking aisle), and one a walker at 'from' can reach */
 async function snap(p,max,from){const dLa=(max+80)/111195,dLo=(max+80)/(111195*Math.cos(rd(p.lat))),[x0,y1]=tileOf(p.lat-dLa,p.lng-dLo),[x1,y0]=tileOf(p.lat+dLa,p.lng+dLo),ts=[];for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)ts.push(tile(x,y));
  const G=graph(await Promise.all(ts)),c=near(G,p,max,40).filter(c=>c.w<=1.12)[0];if(!c)return null;
  if(from){const r=await route(from,c.at,{land:12});if(!r||r.gap>15||r.len>2.6*hav(from,c.at)+400)return null}return{lat:c.at.lat,lng:c.at.lng,distance:c.d}}
 return{route,snap,tile,decode,lines,graph,search,near,steps,hav,TIL,set url(u){tmpl=u}}})();
