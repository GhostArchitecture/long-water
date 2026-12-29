/* Strikes: a hand landing on the lap, the chest, the other forearm, or the other hand. It takes two senses or it did not happen:
   the camera must see the hand stop dead at the place, and the microphone must hear the slap, within 40 ms of each other.
   No camera, no microphone and no page in here. It takes a body's points and the times of slaps, and says what landed. */
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),hy=Math.hypot;
export const NEAR=.040;
/* how far a point is from a line between two others */
const seg=(p,a,b)=>{const u=b[0]-a[0],v=b[1]-a[1],k=clamp(((p[0]-a[0])*u+(p[1]-a[1])*v)/Math.max(1e-9,u*u+v*v),0,1);return hy(p[0]-a[0]-u*k,p[1]-a[1]-v*k)};
/* one body, off the tracker, in metres: a back from hip to shoulder is taken as 48 cm. Sides are the performer's own */
export function stand(lm,W,H,quarter=0,w=null){if(!lm)return null;const c=[1,0,-1,0][quarter],s=[0,1,0,-1][quarter],P=lm.map(q=>{const u=(q[0]-.5)*W,v=(q[1]-.5)*H;return[u*c-v*s,u*s+v*c]}),ok=i=>lm[i][3]>.5&&lm[i][0]>-.02&&lm[i][0]<1.02&&lm[i][1]>-.02&&lm[i][1]<1.02,mid=(a,b)=>[(P[a][0]+P[b][0])/2,(P[a][1]+P[b][1])/2];
  const S=mid(11,12),Q=mid(23,24),sh=hy(P[11][0]-P[12][0],P[11][1]-P[12][1]),back=hy(S[0]-Q[0],S[1]-Q[1]),hips=ok(23)&&ok(24),k=.48/Math.max(1,hips?Math.max(back,sh*1.1):sh*1.45),M=p=>[-p[0]*k,-p[1]*k];if(!ok(11)||!ok(12))return null;
  const hand=(w,i,l)=>ok(w)?M([(P[w][0]+P[i][0]+P[l][0])/3,(P[w][1]+P[i][1]+P[l][1])/3]):null;
  /* the hands again, in depth. A pat on the chest comes straight back at you, and flat it barely moves */
  const deep=(a,i,l)=>w&&ok(a)?[0,1,2].map(j=>(w[a][j]+w[i][j]+w[l][j])/3*(j===2?1.8:1)):null;
  return{L3:deep(15,19,17),R3:deep(16,20,18),L:hand(15,19,17),R:hand(16,20,18),lapL:hips&&lm[25][3]>.5?[M(P[23]),M(P[25])]:null,lapR:hips&&lm[26][3]>.5?[M(P[24]),M(P[26])]:null,chest:M([S[0]+(Q[0]-S[0])*(hips?.26:0),S[1]+(hips?(Q[1]-S[1])*.26:.13/k)]),armL:ok(13)&&ok(15)?[M(P[13]),M(P[15])]:null,armR:ok(14)&&ok(16)?[M(P[14]),M(P[16])]:null,mid:Math.abs(S[0])/(W/2)}}
/* watches both hands and notes each time one stops dead at a place */
export class Eyes{constructor(){this.reset()}reset(){this.log=[];this.last={L:-9,R:-9,B:-9}}
  look(b,t){const o=[];if(!b){this.log=[];return o}const G=this.log;G.push([t,b]);while(G.length>2&&t-G[0][0]>.7)G.shift();const n=G.length;if(n<4)return o;
    const v=(s,i)=>{const[a,p]=G[i-1],[c,q]=G[i];if(!p[s]||!q[s])return null;const d=Math.max(.008,c-a);return[(q[s][0]-p[s][0])/d,(q[s][1]-p[s][1])/d]};
    /* two hands meeting: the space between them closes fast, then stops closing while they touch */
    const gap=i=>{const q=G[i][1];return q.L&&q.R?hy(q.L[0]-q.R[0],q.L[1]-q.R[1]):null},g=[n-4,n-3,n-2,n-1].map(gap);
    if(g.every(x=>x!==null)&&t-this.last.B>.35){const d1=Math.max((g[0]-g[1])/(G[n-3][0]-G[n-4][0]),(g[1]-g[2])/(G[n-2][0]-G[n-3][0])),d2=(g[2]-g[3])/(t-G[n-2][0]),far=Math.max(...G.map((_,i)=>gap(i)||0)),q=G[n-1][1],cx=(q.L[0]+q.R[0])/2,lap=(q.lapL&&seg(q.L,...q.lapL)<.12)||(q.lapR&&seg(q.R,...q.lapR)<.12);
      if(g[3]<.17&&far>.26&&d1>.9&&d2<d1*.35&&Math.abs(cx-q.chest[0])<.22&&!lap){this.last.B=t;this.last.L=this.last.R=t;o.push({t:this.when(G[n-3][0],G[n-2][0],t,d1,d2),site:'clap',hand:'B',v:d1})}}
    for(const s of['L','R']){if(t-this.last[s]<.075)continue;const a=v(s,n-3),c=v(s,n-2),e=v(s,n-1);if(!a||!c||!e)continue;const pk=hy(...a)>hy(...c)?a:c,sp=hy(...pk);if(sp<.42||sp>9)continue;const u=[pk[0]/sp,pk[1]/sp],after=e[0]*u[0]+e[1]*u[1],before=c[0]*u[0]+c[1]*u[1];if(after>sp*.34)continue;
      const p=G[n-2][1][s],q=G[n-1][1][s],P=hy(p[0]-q[0],p[1]-q[1])<.03||after<0?p:q,B=G[n-1][1],own=s==='L'?B.armR:B.armL;let site='',far=9;
      for(const[k,z,r]of[['lapL',B.lapL,.19],['lapR',B.lapR,.19]])if(z){const d=seg(P,...z);if(d<r&&d<far&&u[1]<-.45&&d<hy(P[0]-B.chest[0],P[1]-B.chest[1])*1.15){far=d;site=k}}
            if(own){const d=seg(P,...own);if(d<.055&&d<far)site='arm'}
      if(!site)continue;this.last[s]=t;o.push({t:this.when(G[n-3][0],G[n-2][0],t,before>0?before:sp,after),site,hand:s,v:sp})}
    for(const s of['L','R']){if(t-this.last[s]<.2||t-this.last.B<.3)continue;const k=s+'3',m=Math.max(1,n-6),S=[];for(let i=m;i<n;i++){const[a,p]=G[i-1],[c,q]=G[i];if(!p[k]||!q[k]){S.length=0;continue}const d=Math.max(.008,c-a);S.push([hy(q[k][0]-p[k][0],q[k][1]-p[k][1],q[k][2]-p[k][2])/d,(q[k][2]-p[k][2])/d,i])}
      if(S.length<3)continue;const B=G[n-1][1],q=B[s];if(!q||hy(q[0]-B.chest[0],(q[1]-B.chest[1])*.8)>.21)continue;const e=S.at(-1),c=S.at(-2);let pk=S[0];for(const z of S.slice(0,-1))if(z[0]>pk[0])pk=z;
      /* arriving: it came back towards the body, or in from the side, fast, and now it has stopped */
      const p0=G[Math.max(0,n-7)][1][s],came=p0&&hy(p0[0]-B.chest[0],p0[1]-B.chest[1])-hy(q[0]-B.chest[0],q[1]-B.chest[1]);if(pk[0]<.9||pk[0]>9||e[0]>pk[0]*.5||c[0]<pk[0]*.35||!(pk[1]>.35*pk[0]||came>.06))continue;
      this.last[s]=t;o.push({t:this.when(0,G[n-2][0],t,c[0],e[0]),site:'chest',hand:s,v:pk[0]})}
    return o}
  /* between two looks: the faster it was still going, the later in the gap it landed */
  when(a,b,c,v1,v2){return b+(c-b)*clamp(.5*v1/(Math.abs(v1)+Math.abs(v2)+.2),0,.6)}
}

/* the other sense: a slap in the microphone. Short, sudden, and wide: low, middle and top all jump at once and are gone again.
   out is what the app itself is playing. The microphone hears that too, so a slap has to stand well clear of it.
   Only loudness is worked out, a few thousandths of a second at a time. No sound is kept */
const HOP=.003;
export class Ears{constructor(rate){this.rate=rate;this.h=Math.round(rate*HOP);this.reset()}
  reset(){this.e=[];this.o=[];this.t=0;this.last=-9;this.leak=0;this.leaks=[];this.z=[0,0,0,0];this.pend=null}
  /* mic, out: samples since the last time, both ending at time t. Says when each slap landed */
  hear(mic,out,t){const n=mic.length,h=this.h,N=Math.floor(n/h),got=[],a1=1-Math.exp(-2*Math.PI*700/this.rate),a2=1-Math.exp(-2*Math.PI*2800/this.rate);let[p,q,op,oq]=this.z;
    for(let k=0;k<N;k++){let L=0,M=0,H=0,oM=0,oH=0;for(let i=k*h;i<(k+1)*h;i++){const x=mic[i];p+=a1*(x-p);q+=a2*(x-q);L+=p*p;M+=(q-p)*(q-p);H+=(x-q)*(x-q);const y=out?out[i]:0;op+=a1*(y-op);oq+=a2*(y-oq);oM+=(oq-op)*(oq-op);oH+=(y-oq)*(y-oq)}
      const E=this.e,O=this.o,at=t-(n-(k+.5)*h)/this.rate;E.push([at,L/h,M/h,H/h]);O.push((oM+oH)/h);if(E.length>120){E.shift();O.shift()}const m=E.length;if(m<40)continue;
      /* how much of what it plays comes back in: the usual share, learnt while it plays */
      let om=0;for(let i=m-70<0?0:m-70;i<m;i++)om=Math.max(om,O[i]);const now=E[m-1],w=now[2]+now[3];if(om>1e-7&&!(m%2)){this.leaks.push(w/om);if(this.leaks.length>260)this.leaks.shift();if(this.leaks.length>30&&!(this.leaks.length%8)){const s=[...this.leaks].sort((a,b)=>a-b);this.leak=s[Math.floor(s.length*.97)]}}
      const base=j=>{let s=0;for(let i=m-14;i<m-3;i++)s+=E[i][j];return s/11},b1=base(1),b2=base(2),b3=base(3),floor=2.5e-7,r2=now[2]/(b2+floor),r3=now[3]/(b3+floor),r1=now[1]/(b1+floor);
      const P=this.pend;if(P){if(w>P.w){P.w=w}if(at-P.t>.045){/* a slap is over at once. A note rings on */const tail=(E[m-1][2]+E[m-1][3]+E[m-2][2]+E[m-2][3]+E[m-3][2]+E[m-3][3])/3;if(tail<P.w*.16&&P.w>4*this.leak*P.om){got.push({t:P.t,v:P.w});this.last=P.t}this.pend=null}}
      else if(at-this.last>.07&&w>4e-6&&r2>9&&r3>9&&r1>1.6&&w>3*this.leak*om)this.pend={t:at,w,om}
      else if(P===null&&0)break}
    this.z=[p,q,op,oq];return got}}

/* the two put together. The camera is later than the microphone by some fixed amount that differs from phone to phone, so that is learnt from slaps that agree */
export class Senses{constructor(k){this.eye=new Eyes();this.lag=k?.lag||0;this.sure=!!k?.sure;this.reset()}
  reset(){this.eye.reset();this.saw=[];this.heard=[];this.tried=[]}
  body(b,t){for(const h of this.eye.look(b,t))this.saw.push(h);return this.match(t)}
  slap(t){this.heard.push({t});return this.match(t)}
  match(now){const o=[];this.saw=this.saw.filter(s=>now-s.t<.6);this.heard=this.heard.filter(s=>now-s.t<.6);
    for(const a of this.heard){if(a.used)continue;const c=this.saw.filter(s=>!s.used&&Math.abs(s.t-this.lag-a.t)<=NEAR).sort((x,y)=>rank(x)-rank(y)||Math.abs(x.t-this.lag-a.t)-Math.abs(y.t-this.lag-a.t))[0];
      if(c){a.used=c.used=true;this.tried=[...this.tried,c.t-a.t].slice(-9);o.push({t:a.t,site:c.site,hand:c.hand})}
      else if(!a.near){const s=this.saw.filter(s=>!s.used&&s.t-a.t>-.06&&s.t-a.t<.26).sort((x,y)=>rank(x)-rank(y))[0];if(s&&now-a.t>.3){a.near=true;this.tried=[...this.tried,s.t-a.t].slice(-9)}}}
    /* three in a row that agree with each other settle it */
    const T=this.tried.slice(-4);if(T.length>2){const m=[...T].sort((a,b)=>a-b)[T.length>>1];if(T.slice(-3).every(x=>Math.abs(x-m)<.03))this.lag+=(m-this.lag)*(this.sure?.25:1),this.sure=true}
    return o}}
const rank=s=>s.site==='clap'?0:s.site.startsWith('lap')?1:s.site==='chest'?2:3;

/* what the strikes add up to. Thighs in turn and steady are a beat; thighs in turn and fast are a roll. One on the chest leaves a mark, two hands together throw */
export class Drum{constructor(out){this.out=out;this.reset()}
  reset(){this.L=[];this.lap=null;this.roll=null;this.pat=-9;this.off=0}
  /* start counting again, as when the Pattern takes the clock or gives it back */
  fresh(){this.L=[];this.lap=null}
  hit(h,led){const t=h.t;if(h.site==='clap')return this.out.clap();if(h.site==='chest'){if(t-this.pat>.4){this.pat=t;this.out.mark()}return}if(!h.site.startsWith('lap'))return;
    const L=this.L,p=L.at(-1);if(p&&t-p.t>1.4)L.length=0;L.push(h);if(L.length>8)L.shift();const n=L.length,gaps=k=>{const o=[];for(let i=n-k;i<n;i++)o.push(L[i].t-L[i-1].t);return o},turns=k=>{for(let i=n-k;i<n;i++)if(L[i].hand===L[i-1].hand)return false;return true};
    if(this.roll)this.roll.last=t;else if(n>5&&turns(5)){const g=gaps(5);if(Math.max(...g)<.24&&g[0]+g[1]>=(g[3]+g[4])*.95){this.roll={from:L[n-6].t,last:t};this.out.roll(true)}}
    if(led)return;
    if(this.lap){const g=t-p.t,k=this.lap;if(Math.abs(g-k.per)<k.per*.32&&!this.roll){k.per+=(g-k.per)*.35;k.last=t;this.off=0;this.out.beat({per:k.per,at:t})}else if(++this.off>1){this.lap=null;L.splice(0,n-1);this.out.beat(null)}}
    else if(n>3&&!this.roll&&turns(3)){const g=gaps(3),m=(g[0]+g[1]+g[2])/3;if(m>.24&&m<1.3&&g.every(x=>Math.abs(x-m)<m*.25)){this.lap={per:m,last:t};this.off=0;this.out.beat({per:m,at:t,fresh:true})}}}
  tick(t){const k=this.lap,r=this.roll;if(k&&t-k.last>k.per*2+.06){this.fresh();this.out.beat(null)}if(r&&t-r.last>.34){this.roll=null;this.L=[];this.out.roll(false,r.last-r.from)}}}
