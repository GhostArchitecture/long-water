/* Teaching it your hand. Ten short moves, each one a word of the Cant, and each one measured while you make it.
   What it keeps is thirteen numbers. Never a picture. */
import{ANY}from'./read.js?v=12';
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),deg=Math.PI/180,mid=a=>a.slice().sort((x,y)=>x-y)[a.length>>1],wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
export const STEPS=[['open','Open hand','Hold up an open hand, fingers up. Keep it still.'],['floor','Floor','Raise it as high as feels easy, then bring it back.'],['voice','Voice','Move it side to side, as far as feels easy.'],['air','Air','Lean it left, then right, like a clock hand.'],['catch','Catch','Close your fist and hold it.'],['pin','Pin','Pinch your thumb and first finger. Leave the others up.'],['call','Call','Point straight up with one finger. Fold the others.'],['sink','Sink','Open hand again. Push it in, then come back.'],['hush','Hush','Hold still for a beat, then press in slowly and come back.'],['throw','Throw','Pull back fast, as if you were yanking a cord.']];
export class Lesson{
  constructor(){this.i=0;this.got={};this.side='';this.done=false;this.fresh()}
  fresh(){this.L=[];this.k=0;this.hold=[];this.t0=0;this.far=0;this.turns=0;this.dir=0;this.last=null;this.wait=0}
  get key(){return STEPS[this.i]?.[0]}
  next(){this.i++;this.fresh();if(this.i>=STEPS.length)this.done=true}
  skip(){this.next()}
  /* the fastest it has moved towards or away, over at least a fifteenth of a second */
  speed(s){const L=this.L;let v=0,p=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const w=L[j].t-L[i].t;if(w>.065){const q=(L[i].z-L[j].z)*s/w;if(q>v)v=q;break}}return v}
  /* a sweep there and back: how far it reached, and whether it has turned round enough */
  sweep(f,least,turns){const v=this.L.map(f),a=Math.min(...v),b=Math.max(...v),now=v.at(-1),R=b-a;if(this.last===null)this.last=now;const d=now-this.last;if(this.dir*d<0&&Math.abs(d)>Math.max(least*.25,R*.22)){this.turns++;this.dir=Math.sign(d);this.last=now}else if(!this.dir&&Math.abs(d)>least*.35){this.dir=Math.sign(d);this.last=now}else if(this.dir*d>0)this.last=now;
    this.k=clamp(R/least*.6+this.turns/turns*.4,0,1);const L=this.L,t=L.at(-1).t,q=L.filter(k=>t-k.t<.45).map(f),still=t-L[0].t>1.4&&Math.max(...q)-Math.min(...q)<least*.1;return R>=least&&(this.turns>=turns||still&&this.turns>=turns-1)?R:0}
  /* a shape held for w seconds */
  held(ok,v,w,t){if(!ok){this.hold=[];this.k=0;return 0}this.hold.push([t,v]);this.k=clamp((t-this.hold[0][0])/w,0,1);return this.k>=1?mid(this.hold.slice(this.hold.length>>2).map(q=>q[1])):0}
  /* one look at one hand */
  step(h,t){if(this.done||!h)return;if(!this.t0)this.t0=t;if(this.L.length&&t-this.L.at(-1).t>.6)this.fresh(),this.t0=t;const a0=this.L.at(-1)?.a??h.a;this.L.push({...h,t,a:a0+wrap(h.a-a0)});while(t-this.L[0].t>9)this.L.shift();
    const g=this.got,L=this.L,O=g.open||ANY.open;let r;
    /* let the last sign finish before looking for this one */
    if(t-this.t0<.25)return;
    if(this.key==='open'){const q=L.filter(k=>t-k.t<.5),w=f=>Math.max(...q.map(f))-Math.min(...q.map(f)),s=Math.max(w(k=>k.x),w(k=>k.y));if(r=this.held(h.ext>1.02&&h.face>.42&&s<.03,h.ext,1,t)){g.open=r;g.shake=s;g.wide=h.pin;this.next()}}
    else if(this.key==='floor'){if(r=this.sweep(k=>k.y,.09,1)){g.up=r;this.next()}}
    else if(this.key==='voice'){if(r=this.sweep(k=>k.x,.1,2)){g.across=r;this.next()}}
    else if(this.key==='air'){if(r=this.sweep(k=>k.a,24*deg,2)){g.lean=r;this.next()}}
    else if(this.key==='catch'){if(r=this.held(h.ext<O-.24&&h.ix<O-.2,h.ext,.45,t)){g.fist=r;this.next()}}
    else if(this.key==='pin'){if(r=this.held(h.pin<(g.wide||1)*.62&&h.ext3>(g.fist||ANY.fist)+.45*(O-(g.fist||ANY.fist)),h.pin,.4,t)){g.pin=r;this.next()}}
    else if(this.key==='call'){if((r=this.held(h.ix-h.ext3>.24&&Math.abs(h.pt)<50*deg,h.pt+9,.45,t))){g.plumb=r-9;this.next()}}
    else{const z=L.map(k=>k.z),near=Math.min(...z),i=z.indexOf(near),rest=mid(z.slice(0,Math.max(1,Math.min(i,8)))),now=z.at(-1);
      if(this.key==='throw'){const f=Math.max(...z),lo=Math.min(...z.slice(0,z.indexOf(f)+1)),d=f-lo;this.k=clamp(d/.09,0,1);if(d>=.07&&(now<f-.012||t-L[z.indexOf(f)].t>.12)){g.tug=d;g.yank=this.speed(-1);this.next()}}
      else{const p=rest-near;this.k=clamp(p/.08,0,1);if(p>=.055&&now>near+p*.5){g[this.key==='sink'?'push':'press']=p;g[this.key==='sink'?'quick':'slow']=this.speed(1);this.next()}}}}
  /* what was measured, turned into what the reader needs. Anything skipped or odd keeps the usual value */
  result(){const g=this.got,o={...ANY};if(g.open)o.open=clamp(g.open,1.05,1.5);if(g.fist)o.fist=clamp(g.fist,.5,o.open-.26);if(g.pin)o.pin=clamp(g.pin,.08,.62);
    const sh=g.shake||0;/* a short reach would magnify a shake, so a shaking hand keeps a longer one */if(g.up)o.up=clamp(Math.max(g.up*.8,sh*7),.1,.42);if(g.across)o.across=clamp(Math.max(g.across*.6,sh*7),.1,.42);if(g.lean)o.lean=clamp(g.lean*.85,26*deg,80*deg);if(g.push){o.under=clamp(Math.max(g.push*.3,sh*2.8),.038,.085);o.deep=clamp(g.push*.78,.07,.22)}
    /* the line between a slow press and a push sits between yours. If the two came out alike, it leans to Sink */
    if(g.quick&&g.slow)o.rush=g.slow<g.quick*.8?clamp(Math.sqrt(g.quick*g.slow),.2,.8):clamp(g.slow*.8,.2,.45);if(g.yank){o.yank=clamp(g.yank*.5,.34,1);o.tug=clamp(g.tug*.45,.05,.12)}if(sh)o.calm=clamp(sh/.012,1,1.9);if(g.plumb!==undefined)o.plumb=clamp(g.plumb,-25*deg,25*deg);
    for(const k in o)o[k]=+o[k].toFixed(4);return o}}
/* only a well formed hand is trusted */
export const sound=h=>!!h&&Object.keys(ANY).every(k=>Number.isFinite(h[k]))&&h.open-h.fist>.2&&h.up>.05&&h.across>.05&&h.lean>.3&&h.deep>.03;
