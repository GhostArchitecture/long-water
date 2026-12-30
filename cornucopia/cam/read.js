/* The Cant: what a hand in the air means to the orb. Four shapes. Open plays, a fist holds, a pinch pins, a point calls.
   How far says how much, one still beat says you mean it, and turning away lets go. No camera in here and no page: it takes 21 points a hand and says turn, press, lift, let go.
   Everything is measured in metres and seconds, so it plays the same near or far. */
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),TAU=Math.PI*2,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),deg=Math.PI/180;
/* steady when the hand is slow, quick when it is quick */
const euro=(min,beta)=>{let x=null,p=0,v=0;return{get v(){return v},reset(){x=null;v=0},to(z,dt){if(x===null){x=p=z;v=0;return x}const a=c=>1-Math.exp(-dt*TAU*c);v+=((z-p)/dt-v)*a(5);p=z;x+=(z-x)*a(min+beta*Math.abs(v));return x}}};
/* an average hand, in metres. Only the ratios matter much */
const BONE=[[0,5,.1055],[0,9,.1025],[0,13,.0995],[0,17,.0913],[5,17,.0733]];
/* one hand, off the tracker: where it is, how far, which way it leans, and what shape it makes */
export function feel(lm,world,side,W,H,quarter=0){
  const f=.8*Math.max(W,H),c=[1,0,-1,0][quarter],s=[0,1,0,-1][quarter],P=lm.map(q=>{const u=q.x*W-W/2,v=q.y*H-H/2;return[u*c-v*s,u*s+v*c]}),d2=(a,b)=>Math.hypot(P[a][0]-P[b][0],P[a][1]-P[b][1]),d3=(a,b)=>Math.hypot(world[a].x-world[b].x,world[a].y-world[b].y,world[a].z-world[b].z);
  /* the two least foreshortened bones say how far away it is, so turning the wrist doesn't look like backing off */
  const k=BONE.map(([a,b,l])=>d2(a,b)/l).sort((a,b)=>b-a),z=f/Math.max(1,(k[0]+k[1])/2);
  let mx=0,my=0;for(const i of[0,5,9,13,17]){mx+=P[i][0]/5;my+=P[i][1]/5}
  const a=[P[5][0]-P[0][0],P[5][1]-P[0][1]],b=[P[17][0]-P[0][0],P[17][1]-P[0][1]],face=(side==='Right'?-1:1)*(a[0]*b[1]-a[1]*b[0])/Math.max(1,d2(0,9)**2);
  const e=[[8,6],[12,10],[16,14],[20,18]].map(([t,m])=>d3(t,0)/Math.max(1e-4,d3(m,0))),palm=(d3(0,5)+d3(0,9)+d3(0,13)+d3(0,17)+d3(5,17))/5;
  /* x and lean are turned round to match a mirror, which is how a person facing the screen thinks */
  const ew=Math.abs(quarter%2?my:mx)/(W/2),eh=Math.abs(quarter%2?mx:my)/(H/2);
  const tip=i=>Math.max(Math.abs(lm[i].x-.5),Math.abs(lm[i].y-.5))*2;
  const va=(i,j)=>[world[j].x-world[i].x,world[j].y-world[i].y,world[j].z-world[i].z],g1=va(0,5),g2=va(0,17),nx=g1[1]*g2[2]-g1[2]*g2[1],ny=g1[2]*g2[0]-g1[0]*g2[2],nz=g1[0]*g2[1]-g1[1]*g2[0],f1=va(5,8),f2=va(17,20),fan=Math.acos(clamp((f1[0]*f2[0]+f1[1]*f2[1]+f1[2]*f2[2])/Math.max(1e-9,Math.hypot(...f1)*Math.hypot(...f2)),-1,1));
  return{up:(side==='Right'?-1:1)*ny/(Math.hypot(nx,ny,nz)||1),fan,side,edge:Math.max(ew,eh),out:Math.max(tip(8),tip(12))>1,px:mx,py:my,size:d2(0,9),x:-mx*z/f,y:-my*z/f,z,a:-Math.atan2(P[9][0]-P[0][0],-(P[9][1]-P[0][1])),face,ix:e[0],pt:-Math.atan2(P[8][0]-P[5][0],-(P[8][1]-P[5][1])),ext:(e[0]+e[1]+e[2]+e[3])/4,ext3:(e[1]+e[2]+e[3])/3,pin:d3(4,8)/palm}}

/* what the tracker sees, minus what it only thinks it sees: a hand sliding off the edge, and the same hand twice */
export function sift(hs){const o=hs.filter(h=>h.edge<.93);if(o.length>1&&Math.hypot(o[0].px-o[1].px,o[0].py-o[1].py)<1.2*Math.max(o[0].size,o[1].size))o.splice(o[0].size>=o[1].size?1:0,1);
  if(o.length>1&&o[0].side===o[1].side){const[a,b]=o[0].x<o[1].x?o:[o[1],o[0]];a.side='Left';b.side='Right'}return o}

/* the hand it expects until it has been taught yours. open and fist are how long the fingers look, pin how close a pinch comes,
   up and across how far a whole turn is, lean how far a whole twist is, under and deep the push, rush the line between a slow press and a push,
   yank and tug how fast and how far a throw pulls, calm how much a still hand shakes, plumb which way your finger points when it points up */
export const ANY={open:1.31,fist:.69,pin:.37,up:.24,across:.24,lean:50*deg,under:.06,deep:.15,rush:.45,yank:.62,tug:.085,calm:1,plumb:0};
const BANDS=['low','mid','high'],GONE=.24;
const m0=m=>m.on.low||m.on.mid||m.on.high;
export class Reader{
  constructor(out,me){this.out=out;this.me={...ANY,...me};this.H={Left:null,Right:null};this.t=0;this.reset()}
  reset(){this.hist=[];this.slow=0;this.lead='';this.m=null;this.mode='';this.modeEnd=-9;this.thrown=-9;this.lock='';this.fist=null;this.pend={low:0,mid:0,high:0};this.held={};this.ready=0;this.lost=0;this.seen=false;this.bye=0;this.wait={low:0,mid:0,high:0};this.snap=null;this.calm=-9;this.gone=0;this.ran=-9;this.before=null;this.call=null;this.under=null}
  /* let go of everything, leaving the orb where its leader wants it */
  release(keep){this.bye=0;if(!(keep&&this.H[this.under]?.shape==='fist'))this.surface();for(const b of BANDS)if(this.held[b]){this.flush(b,1);this.out.free(b)}this.held={};this.end();if(this.fist){this.out.lift('catch');this.fist=null}this.pend={low:0,mid:0,high:0};this.m=null;this.lock='';this.ready=0}
  /* a hand dropping out of sight drags the orb with it. Put back what it did since it was last slow, then let go */
  leave(){const was=this.t-this.ran<.6&&this.before||this.t-this.calm<1.6&&this.gone>.75&&this.snap;this.end();this.surface();if(this.fist){this.out.lift('catch');this.fist=null}for(const b of BANDS){this.wait[b]=0;if(this.held[b])this.pend[b]=was?was[b]-this.out.at(b):0}this.m=null;this.lock='';this.ready=0;this.bye=this.t+.22}
  undo(){const was=this.t-this.calm<1.2&&this.snap;for(const b of BANDS){this.wait[b]=0;if(this.held[b])this.pend[b]=was?was[b]-this.out.at(b):0}this.end();this.m=null;this.ready=0;this.bye=this.t+.2}
  /* a phrase has begun in the hand that was playing. What the hand did to the orb since then was the phrase, not the playing */
  back(t0,lead){const was=lead==='you'&&this.hist.find(q=>q[0]>=t0);for(const b of BANDS){this.wait[b]=0;if(this.held[b])this.pend[b]=was?was[{low:1,mid:2,high:3}[b]]-this.out.at(b):0}this.end();this.m=null;this.ready=0;this.bye=this.t+.2}
  /* a fist that takes its time to open is letting go slowly. Eight tenths of a second for the whole way is about one tenth for the middle of it, which is the part the camera can time */
  unroll(h){const L=h.ops,n=L.length;if(n<4)return false;let lo=9;for(const q of L)if(q[1]<lo)lo=q[1];const now=L[n-1],at=lo+.10*(1-lo);let i=n-1;while(i>0&&L[i-1][1]>at)i--;if(!i)return false;const a=L[i-1],b=L[i],t0=a[0]+(b[0]-a[0])*clamp((at-a[1])/Math.max(1e-6,b[1]-a[1]),0,1);return now[0]-t0>.1}
  /* a fist closed while under stays under. What the fist holds goes when the fist does, all at once or slowly */
  surface(slow){if(this.under){this.under=null;this.modeEnd=this.t;this.out.lift('sink',slow)}}
  end(){if(this.mode){this.out.lift(this.mode);this.mode='';this.modeEnd=this.t}}
  flush(b,k){const d=this.pend[b]*k;if(d){this.pend[b]-=d;this.out.turn(b,d)}}
  /* called every drawn frame, so the orb moves between the tracker's looks instead of in steps */
  glide(dt,t){if(this.bye&&t>this.bye)return this.release(true);for(const b of BANDS)if(this.held[b]&&Math.abs(this.pend[b])>1e-5)this.flush(b,1-Math.exp(-dt*(b==='high'?70:28)))}
  see(hands,t){for(const f of hands){let h=this.H[f.side];/* a hand can't cross the room between two looks */if(h&&t-h.t<.12&&(h.odd||0)<3&&Math.hypot(f.x-h.rx,f.y-h.ry,(f.z-h.rz)*.7)>.16+4*(t-h.t)){h.odd=(h.odd||0)+1;continue}
      if(!h||t-h.t>GONE)h=this.H[f.side]={side:f.side,t:t-.033,born:t,shape:'',since:t,fx:euro(1.4,20),fy:euro(1.4,20),fz:euro(1.1,14),fa:euro(1.5,10),a:f.a,log:[],ops:[]};
      const dt=clamp(t-h.t,.008,.2);h.t=t;h.dt=dt;h.odd=0;h.px=h.x??f.x;h.py=h.y??f.y;h.pa=h.a;const ra=h.pa+wrap(f.a-h.pa);h.x=h.fx.to(f.x,dt);h.y=h.fy.to(f.y,dt);h.z=h.fz.to(f.z,dt);h.a=h.fa.to(ra,dt);h.face=f.face;h.ext=f.ext;h.edge=f.edge;h.rz=f.z;h.rx=f.x;h.ry=f.y;
      h.log.push([t,h.x,h.y,h.z,h.a,f.z,f.x,f.y]);while(h.log.length>2&&t-h.log[0][0]>1.6)h.log.shift();
      const was=h.shape,M=this.me,o=v=>(v-M.fist)/(M.open-M.fist),all=o(f.ext),ix=o(f.ix),rest=o(f.ext3),P0=M.pin,fist=all<(was==='fist'?.565:.37)&&ix<.62,point=!fist&&(ix>(was==='point'?.55:.7)&&rest<(was==='point'?.52:.4)||f.face<-.25&&ix>.75&&ix-rest>(was==='point'?.3:.4)&&rest<.75),pin=!fist&&!point&&f.pin<P0+(1-P0)*(was==='pinch'?.365:.143)&&rest>.5,away=f.face<(was==='away'?.42:.3),open=all>(was==='open'?.63:.71)&&f.face>(was==='open'?.43:.5);h.pt=f.pt;h.ops.push([t,all]);while(t-h.ops[0][0]>1.8)h.ops.shift();
      const now=f.out&&was!=='fist'&&(fist||point||pin)?was==='open'?'soft':was:fist?'fist':point?'point':pin?'pinch':away?'away':open?'open':was==='open'||was==='soft'?'soft':'';if(now!==was){h.shape=now;h.since=t}}
    for(const s in this.H)if(this.H[s]&&t-this.H[s].t>GONE)this.H[s]=null}
  /* how much it has wandered over the last w seconds */
  roam(h,w){const L=h.log,t0=h.t-w;let a=[9,9,9,9],b=[-9,-9,-9,-9],n=0;if(L[0][0]>t0+.05)return null;for(let i=L.length-1;i>=0&&L[i][0]>=t0-.02;i--){n++;for(let j=0;j<4;j++){a[j]=Math.min(a[j],L[i][j+1]);b[j]=Math.max(b[j],L[i][j+1])}}return n>2?b.map((v,j)=>v-a[j]):null}
  /* the fastest it has come closer since then, taken from the raw looks so nothing is smoothed away */
  rush(h,since){const L=h.log;let v=0,i=L.findIndex(q=>q[0]>=since);for(i=Math.max(0,i-1);i<L.length;i++)for(let j=i+1;j<L.length;j++){const w=L[j][0]-L[i][0];if(w>.065){v=Math.max(v,(L[i][5]-L[j][5])/w);break}}return v}
  anchor(h){const m=this.m;m.x=h.x;m.y=h.y;m.a=h.a}
  take(h,pair){for(const b of BANDS)if(this.held[b]){this.flush(b,1);this.out.free(b,this.slow)}this.held={};this.pend={low:0,mid:0,high:0};this.end();this.ready=0;this.wait={low:0,mid:0,high:0};this.mark();this.m=h?{side:pair?'both':h.side,x:h.x,y:h.y,a:h.a,rest:h.z,on:{},near:0,since:this.t,settle:!pair&&this.lead!=='it'}:null}
  /* one look. c: who leads, how long a beat is, and whether a finger is already on the orb */
  step(hands,t,c){this.t=t;this.see(hands,t);const busy=c.baton?c.baton.look(this,hands,t,c):{};this.hist.push([t,this.out.at('low'),this.out.at('mid'),this.out.at('high')]);while(t-this.hist[0][0]>9)this.hist.shift();const L=this.H.Left,R=this.H.Right,all=[L,R].filter(Boolean);
    if(c.lead!==this.lead){this.release();this.lead=c.lead}
    if(c.touch){if(this.m||this.fist)this.release();this.lost=0;return}
    if(!all.length){if(this.seen){this.leave();this.seen=false;this.lost=t}return}if(this.bye&&(t>this.bye||!this.seen))this.release(true);this.seen=true;this.lost=0;
    const firm=(h,s,w)=>h&&h.shape===s&&t-h.since>=w&&!busy[h.side],pl=firm(L,'pinch',.08),pr=firm(R,'pinch',.08);
    const lock=pl&&pr?'mid':pl&&R?'low':pr&&L?'high':'';if(lock!==this.lock){this.lock=lock;if(this.m)this.take(null)}
    {const h=this.m&&(this.m.side==='both'?this.H[busy.Left?'Left':'Right']:this.H[this.m.side]);if(h&&busy[h.side]&&!this.bye)this.back(busy[h.side],c.lead)}
    {const h=this.m&&this.m.side!=='both'&&this.H[this.m.side];if(h&&(h.shape==='point'||h.shape==='fist'&&c.lead!=='it')&&!this.bye){if(h.shape==='fist'&&this.mode==='sink'){this.under=h.side;this.mode=''}this.undo()}}
    /* a fist is a grab. When the orb leads, it is how you take hold against its turn; otherwise it catches */
    const it=c.lead==='it',fist=[R,L].find(h=>h&&h.shape==='fist'&&!busy[h.side]);
    if(!it){if(fist&&!this.fist){this.fist={side:fist.side,y:fist.y,t,sure:false};this.out.hold()}
      if(this.fist){const h=this.H[this.fist.side];if(!h||busy[h.side]||h.shape!=='fist'&&h.shape!==''){const slow=!!h&&!busy[h.side]&&this.fist.sure&&this.unroll(h);this.out.lift('catch',slow);this.surface(slow);this.fist=null}else if(!this.fist.sure){if(t-this.fist.t>.14){this.fist.sure=true;this.fist.y=h.y;this.out.sure()}}else this.out.press('catch',clamp(.5+(h.y-this.fist.y-.015)/(this.me.up*1.08),.5,1))}}
    if(!c.baton?.nodding(t))this.calls([R,L].find(h=>h&&h.shape==='point'&&!busy[h.side]),c);
    if(this.bye)return;
    /* who is playing: the open hand, or the fist when the orb leads, or both hands when both pinch */
    if(lock==='mid'&&pl&&pr){const h={side:'both',t,dt:Math.max(L.dt,R.dt),x:0,y:(L.y+R.y)/2,z:(L.z+R.z)/2,a:Math.atan2(L.y-R.y,Math.max(.05,R.x-L.x))},o=this.both;h.px=0;h.py=o&&t-o.t<GONE?o.y:h.y;h.pa=o&&t-o.t<GONE?o.a:h.a;this.both=h;if(this.m?.side!=='both')this.take(h,true);return this.axes(h,c,true)}
    this.both=null;/* the tracker takes a moment to settle on a hand it has just found */
    const good=h=>h&&!busy[h.side]&&t-h.born>.2&&(it?h.shape==='fist':h.shape==='open'||h.shape==='soft'&&this.m?.side===h.side&&t-h.since<.6)&&!(lock&&h.shape==='pinch');
    let h=this.m&&this.m.side!=='both'?this.H[this.m.side]:null;if(h&&good(h)&&!this.mode&&!m0(this.m)){const k=h===R?L:R,rk=k&&good(k)&&k.shape!=='soft'&&this.roam(k,.35),rh=this.roam(h,.35);if(rk&&rh&&Math.max(rk[0],rk[1],rk[2]*.8)>.03&&Math.max(rh[0],rh[1],rh[2])<.015){const was=k.log.find(q=>t-q[0]<.4);this.take(k);this.m.x=was[1];this.m.y=was[2];this.m.a=was[4];this.m.rest=was[3];this.m.since=t-.3;this.m.settle=false;h=k}}
    if(!good(h)){const o=[R,L].filter(k=>good(k)&&k.shape!=='soft').sort((a,b)=>Math.hypot(b.fx.v,b.fy.v)-Math.hypot(a.fx.v,a.fy.v))[0];if(this.m||o){if(it&&h&&h.shape!=='fist'&&this.m)this.slow=this.unroll(h);this.take(o||null);this.slow=0}h=o;if(h&&it)for(const b of BANDS){this.held[b]=true;this.m.on[b]=true;this.out.turn(b,0)}}
    if(!h)return;if(h.shape==='soft'){this.anchorIfIdle(h);return}
    if(!it&&!lock)this.depth(h,c,all);this.axes(h,c,false)}
  /* a pointed finger calls. Towards the new song lets it in, towards the old one sends it off, straight up passes the lead. Held for one still beat */
  calls(h,c){const t=this.t;if(!h||t-h.since<.12){if(this.call&&(!h||this.call.side!==h.side))this.call=null;return}
    const a=wrap(h.pt-this.me.plumb),q=Math.abs(a),k=this.call,to=q<(k?.to==='up'?25:19)*deg?'up':q>(k&&k.to!=='up'?26:31)*deg&&q<125*deg?a>0?'new':'old':'';
    if(!k||k.side!==h.side||k.to!==to){this.call={side:h.side,to,t,x:h.x,y:h.y,k:0,done:!!k&&k.side===h.side&&k.done};return}
    if(k.done||!to)return;if(Math.hypot(h.x-k.x,h.y-k.y)>.05){k.t=t;k.x=h.x;k.y=h.y}k.k=clamp((t-k.t)/(Math.max(.5,c.beat)*(to==='up'?1.6:1)),0,1);if(k.k>=1){k.done=true;this.out.call(to)}}
  anchorIfIdle(h){const m=this.m;for(const k of['x','y','a'])if(!m.on[k==='x'?'mid':k==='y'?'low':'high'])m[k]=h[k]}
  /* near and far: push to sink, pull back hard to throw, wait a beat and press slowly to hush */
  depth(h,c,all){const M=this.me,m=this.m,t=this.t,p=m.rest-h.z,vz=h.fz.v,lat=Math.hypot(h.fx.v,h.fy.v),L=h.log;
    if(t-m.since<.18){m.rest=h.z;return}
    if(this.mode){const v=this.mode==='sink'?clamp(.14+(p-M.under)/M.deep*.86,.14,1):clamp(.04+(p-M.under*.85)/(M.deep*1.13),.04,1);if(p<M.under*.58)this.end();else this.out.press(this.mode,v);return}
    /* a throw: far and fast, straight back, with the hand still open, and never on the way up from under */
    const o=L.find(q=>t-q[0]<=.21);if(o&&t-this.modeEnd>.45&&t-this.thrown>.9){const dz=h.rz-o[5],dl=Math.hypot(h.rx-o[6],h.ry-o[7]),w=t-o[0],v=w>.05?dz/w:0;
      if(h.edge>.72)m.pull=null;else if(m.pull?h.shape==='open'||h.shape==='soft':dz>M.tug&&v>M.yank&&dl<dz*.6&&lat<v*.6&&h.shape==='open'&&h.face>.45){const g=m.pull||(m.pull={t,v,x:h.x-L[0][1],y:h.y-L[0][2]});if(v>=g.v&&t-g.t<.12){g.v=v;return}this.thrown=t;this.ready=0;m.pull=null;this.out.throw(clamp(.55+(g.v-M.yank)/(M.yank*1.77)*.45,.55,1),g.x,g.y);this.anchor(h);return}m.pull=null}
    /* one still beat gets Hush ready. It takes a slow press as well, so resting your hand and then sinking can't set it off */
    const other=all.some(k=>k!==h&&Math.hypot(k.fx.v,k.fy.v)>.08),r=this.roam(h,c.beat),still=r&&r[0]<.012*M.calm&&r[1]<.012*M.calm&&r[2]<.018*M.calm&&r[3]<5*deg*M.calm;
    if(m.spent&&(Math.hypot(h.x-m.hx,h.y-m.hy)>.04||Math.abs(h.a-m.ha)>12*deg))m.spent=false;
    if(this.ready&&!m.near&&t-this.ready>Math.max(1.6,c.beat*2.5)){this.ready=0;m.spent=true}
    if(!this.ready&&!m.spent&&still&&!other&&t-m.since>c.beat){this.ready=t;m.hx=h.x;m.hy=h.y;m.ha=h.a;m.rest=h.z}else if(this.ready&&(Math.hypot(h.x-m.hx,h.y-m.hy)>.04||Math.abs(h.a-m.ha)>12*deg||other))this.ready=0;
    if(p>M.under*.34){if(!m.near)m.near=t}else if(p<M.under*.13)m.near=0;
    if(p>M.under&&lat>.55*clamp(M.up/.24,.5,1)&&lat>vz*-1)m.rest=h.z;else if(p>M.under&&this.ready&&t-m.near>M.under/.04){m.rest=h.z;this.ready=0;m.spent=true}else if(p>M.under){/* when in doubt it is Sink */const quick=t-m.near<.13||this.rush(h,m.near-.1)>M.rush;if(this.ready&&!quick&&!(m.sure&&t-m.sure>.05&&t-m.sure<.4)){m.sure=m.sure&&t-m.sure<.4?m.sure:t;return}m.sure=0;this.mode=this.ready&&!quick?'hush':'sink';this.ready=0;this.anchor(h);m.slack=true;return}
    /* where the hand rests creeps after it, so leaning in your chair isn't a push. After a throw it waits for the hand to come home */
    const crawl=m.near&&!this.ready&&t-m.near>.35;if(Math.abs(p)<M.under*.75||crawl||p<0&&t-this.thrown>1.4){const T=p<-.045?.7:this.ready?4:crawl?.5:1.8;m.rest+=(h.z-m.rest)*(1-Math.exp(-h.dt/T))}
    const o3=L.find(q=>t-q[0]<=.26)||h.log[0],gz=Math.abs(h.z-o3[3]);if(gz>.022&&gz>1.3*Math.hypot(h.x-o3[1],h.y-o3[2]))this.anchorIfIdle(h)}
  /* across is the voice, up is the floor, leaning is the air. A second way of turning joins only once it is clearly asked for */
  axes(h,c,pair){const m=this.m,t=this.t;if(m.settle){if(t-m.since>.7||Math.hypot(h.fx.v,h.fy.v)<.2&&Math.abs(h.fa.v)<.9)m.settle=false;this.anchor(h);m.rest=h.z;this.mark();return}
    const X=h.x-m.x,Y=h.y-m.y,A=h.a-m.a,tx=Math.abs(X),ty=Math.abs(Y),ta=Math.abs(A),on=m.on,was={...on},S_=clamp(Math.min(this.me.up,this.me.across)/.24,.55,1.3)*this.me.calm,k=(m.slack||this.mode?.045:.02)*S_,far=.055*S_;
    if(this.lead==='it'){if(!pair){this.move('low',(h.y-h.py)/this.me.up);this.move('mid',(h.x-h.px)/this.me.across);this.move('high',Math.abs(h.x-h.px)<.2*Math.abs(h.a-h.pa)+.0006?(h.a-h.pa)/this.me.lean:0)}return}
    if(!on.low&&ty>k&&(was.mid?ty>Math.max(far,tx*.36):ty>=tx*.36)&&(!was.high||ty>far+.1*ta))on.low=1;
    if(!pair&&!on.mid&&tx>k+.16*ta&&(was.low?tx>Math.max(far,ty*.36):tx>=ty*.36)&&(!was.high||Math.abs(X-.085*Math.sin(A))>far))on.mid=1;
    /* an arm that swings from the elbow leans as it travels. Only a hand that turns about itself is asking for the air */
    if(!on.high&&c.twist&&(pair?ta>7*deg&&(!was.low||ta>14*deg):ta>10*deg&&tx<.2*ta+.02&&(!(was.low||was.mid)||ta>17*deg+Math.max(tx,ty)/.35)))on.high=1;
    const sp=pair?0:Math.hypot(h.fx.v,h.fy.v),run=sp>(this.fast?.7:1);if(run){if(!this.fast&&t-this.ran>.6)this.before=this.snap;this.ran=t}this.fast=run;this.gone=Math.max(sp,this.gone*.8);if(sp<.16&&Math.abs(h.fa?.v||0)<.8)this.mark();if(!run)for(const b of BANDS)if(this.wait[b]){const w=this.wait[b];this.wait[b]=0;this.pend[b]+=w}
    const d={low:(h.y-h.py)/this.me.up,mid:(h.x-h.px)/this.me.across,high:(h.a-h.pa)/this.me.lean};if(on.high&&!on.mid)d.mid=0;
    for(const b of BANDS)if(on[b]&&b!==this.lock&&(b!=='high'||c.twist)){if(!was[b]&&!this.held[b]){this.held[b]=true;this.out.turn(b,0)}this.move(b,d[b],run)}
    /* a hand that stops has let go of that part: with Together it drifts home, and with You lead it simply stays */
    if(!pair){const r=this.roam(h,1.3);if(r){const q={mid:r[0]<.006,low:r[1]<.006,high:r[3]<2.6*deg};for(const b of BANDS)if(on[b]&&q[b]){on[b]=0;m[{mid:'x',low:'y',high:'a'}[b]]=h[{mid:'x',low:'y',high:'a'}[b]];if(this.held[b]){this.flush(b,1);this.held[b]=false;this.out.free(b)}}if(!on.low&&!on.mid&&!on.high&&!this.mode)m.slack=false}}}
  move(b,d,run){if(!d)return;if(run)this.wait[b]+=d;else this.pend[b]+=d}
  /* where the orb stood when the hand was last slow */
  mark(){this.calm=this.t;this.snap={};for(const b of BANDS)this.snap[b]=this.out.at(b)+this.pend[b]}
  /* how close a still hand is to getting Hush ready, 0 to 1 */
  hushing(beat){const h=this.m&&this.m.side!=='both'&&this.H[this.m.side];if(!h||this.mode||this.lead==='it')return 0;if(this.ready)return 1;for(let k=.9;k>=.25;k-=.13){const r=this.roam(h,beat*k),q=this.me.calm;if(r&&r[0]<.012*q&&r[1]<.012*q&&r[2]<.018*q&&r[3]<5*deg*q)return k}return 0}
}
