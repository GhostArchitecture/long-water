/* The Conductor's Cant: shapes the hands draw in the air, each read over half a second to a few seconds. A beginning, a shape, a landing.
   Six phrases. The Pattern keeps the beat, the Swell brings the new song up or eases it back, the Cutoff ends it, the Fermata holds time, the Cue brings a side in, and the Release lets go slowly.
   The Release lives in read.js, beside the fist it opens. A phrase half read is a phrase not called. Everything is in metres and seconds. No camera in here, and no page.
   Who gives way to whom: Cutoff, a hand lost, Catch, Fermata, Cue, Swell, then the clocks. The higher one cancels the lower one; they are never mixed */
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),hy=Math.hypot,med=a=>[...a].sort((x,y)=>x-y)[a.length>>1];
/* what each stroke of a beat pattern must look like, from one turning point to the next. A mirrored pattern counts as the same one */
const DOWN=(x,y)=>y<0&&-y>Math.abs(x)*.9,UP=(x,y)=>y>.35*hy(x,y),LEFT=(x,y)=>x<0&&Math.abs(y)<Math.abs(x)*1.1,RIGHT=(x,y)=>LEFT(-x,y);
const PATS=[[DOWN,LEFT,RIGHT,UP],[DOWN,RIGHT,LEFT,UP],[DOWN,RIGHT,UP],[DOWN,LEFT,UP]];
export class Baton{
  constructor(out,hand='Left'){this.out=out;this.hand=hand;this.wide=.3;this.thin=9;this.reset()}
  reset(){this.log={Left:[],Right:[]};this.strokes=[];this.pen=null;this.pat=null;this.cand=0;this.ask=null;this.sliceT=-9;this.fer=null;this.nod=null;this.sw=null;this.fists=0;this.rest={Left:0,Right:0};this.told=-9;this.cutT=-9;this.nodT=-9;this.struck={Left:-9,Right:-9};this.gone=0;this.up=0;this.good=0}
  /* let go of whatever is under way. quiet: something else is speaking */
  drop(quiet){if(this.fer){this.fer=null;this.out.hold(false,quiet)}this.unlock(quiet);this.sw=null;this.nod=null;this.ask=null}
  unlock(quiet){this.strokes=[];this.pen=null;this.cand=0;if(this.pat){this.pat=null;this.out.beat(null,quiet)}}
  /* one look. rd is the reader of signs, which has already seen these hands. Says which hands are busy with a phrase, and since when */
  /* true while a hand has only just slipped out of a beat it was keeping */
  slipped(){return!!this.gone&&(!!this.pat||this.cand>=4)}
  look(rd,hands,t,c){const busy={},H=rd.H,B=this.hand,O=B==='Left'?'Right':'Left',beat=c.beat;
    for(const s of['Left','Right']){const f=hands.find(h=>h.side===s),h=H[s],L=this.log[s];if(f&&h&&h.t===t)L.push({t,x:h.x,y:h.y,rx:f.x,ry:f.y,up:f.up,face:f.face,fan:f.fan,pin:f.pin,shape:h.shape,pt:f.pt});while(L.length&&t-L[0].t>1.6)L.shift()}
    /* a hand that is slapping isn't playing */for(const s of['Left','Right'])if(t-this.struck[s]<1.1)busy[s]=this.struck[s]-.8;const b=H[B],o=H[O],L=this.log[B],now=L.at(-1);
    /* a hand gone from sight cancels what it was doing. A wide beat may slip off the edge of the picture for a moment and come straight back */
    if(b)this.gone=0;else if(!this.gone)this.gone=t;if(!b&&!this.fer&&t-this.gone<.3&&(this.pat||this.strokes.length)){return this.hold(busy,H,t)}
    if(!b&&(this.fer||this.pat||this.sw&&!o||this.cand>=4)){const had=this.fer||this.pat||this.sw;this.drop(true);if(had)this.out.lost()}if(this.sw&&(!b||!o))this.sw=null;
    if(!c.on){if(this.fer||this.pat||this.ask||this.sw)this.drop(true);this.track(b,L,t,false);return this.hold(busy,H,t)}
    if(this.cutoff(H,b,o,L,t,beat)){this.drop(true);this.out.cut();this.cutT=t;this.rest.Left=this.rest.Right=t;return this.hold(busy,H,t)}
    /* a fist is Catch, and Catch comes before everything below it */
    const cued=this.cue(rd,t),nod=this.nodding(t)&&(this.nod?.side||rd.call?.side);if(nod)busy[nod]=t-.4;const fist=[b,o].find(h=>h&&h.shape==='fist'&&t-h.since>.14&&!this.rest[h.side]&&h.side!==nod);if(fist){if(this.fer||this.pat||this.sw)this.drop();this.strokes=[];this.pen=null;this.cand=0;return this.hold(busy,H,t)}
    this.fermata(b,L,now,t);if(this.fer){this.unlock();this.sw=null;busy[B]=this.fer.from;return this.hold(busy,H,t)}
    if(cued){this.unlock();this.sw=null}
    if(c.swells!==false&&this.swell(H,t)){this.unlock();busy.Left=busy.Right=this.sw.from;return this.hold(busy,H,t)}
    this.track(b,L,t,!busy[B],beat);if(this.pat||this.cand>=4)busy[B]=this.first;if(this.ask&&now&&this.flat(now))busy[B]=busy[B]??this.ask.t-.3;
    return this.hold(busy,H,t)}
  /* a hand that has just finished a phrase isn't playing yet: it is on its way home. It is given back once it slows, or changes shape */
  hold(busy,H,t){for(const s of['Left','Right'])if(this.rest[s]){const h=H[s],w=t-this.rest[s],fist=h&&h.shape==='fist';if(!h||!fist&&(w>1.1||w>.3&&hy(h.fx.v,h.fy.v)<.12))this.rest[s]=0;else busy[s]=busy[s]??this.rest[s]-.3}return busy}
  /* palm to the floor or the ceiling, or edge on. An open palm reads about .65 here, a hand tipped forward 1 or more, the back of a hand less than nothing */
  flat(q){return q.up<-.36||q.up<-.1&&q.face>.72||q.up>.6||q.face>.95||q.face<.4}
  /* ---- the Cutoff: a fast flat slice that stops hard, or both fists at once. Sure ones cut. Doubtful ones ask, and wait for the hand to say it again */
  cutoff(H,b,o,L,t,beat){if(t-this.cutT<.8)return false;
    if(b&&o&&b.shape==='fist'&&o.shape==='fist'){if(Math.abs(b.since-o.since)<.35&&t-Math.max(b.since,o.since)>.05&&Math.max(b.since,o.since)!==this.fists){this.fists=Math.max(b.since,o.since);return true}}
    const n=L.length,q=L[n-1];if(!b||n<5||q.t!==t)return this.asked(b,L,t,beat);
    let pk=0,ip=0;for(let i=Math.max(1,n-14);i<n;i++){const d=Math.max(.008,L[i].t-L[i-1].t),v=(L[i].rx-L[i-1].rx)/d;if(t-L[i].t<.42&&Math.abs(v)>Math.abs(pk)&&Math.abs(v)<7){pk=v;ip=i}}
    const v1=(q.rx-L[n-2].rx)/Math.max(.008,q.t-L[n-2].t),P=Math.abs(pk);let lag=0;/* a slice can outrun the camera for a few looks */for(let i=ip+1;i<n;i++)lag=Math.max(lag,L[i].t-L[i-1].t-.05);
    if(P>1.05&&L[ip].t>this.sliceT+.12&&Math.abs(v1)<P*.24&&t-L[ip].t<.24+lag&&b.shape!=='fist'&&b.shape!=='pinch'){let i=ip;while(i>0&&(L[i].rx-L[i-1].rx)*pk>0&&Math.abs(L[i].rx-L[i-1].rx)/Math.max(.008,L[i].t-L[i-1].t)>P*.12&&t-L[i].t<.7)i--;const dx=Math.abs(q.rx-L[i].rx),dy=Math.abs(q.ry-L[i].ry);
      if(dx>.14&&dy<dx*.42){this.sliceT=t;const flat=this.flat(q)&&this.flat(L[i]);let k=flat?(P-1.05)/.75:Math.min(.6,.6*(P-1.5)/1.2);if(this.pat||this.cand>=3)k*=.45;
        if(this.ask&&t-this.ask.t<this.ask.w){/* straight back again without a stop is a wave *//* and the way back isn't a second one */if(k>(this.pat||this.cand>=3?.2:0)&&this.ask.calm&&(pk*this.ask.dir>0||flat&&k>.3))return true;if(!this.ask.calm){this.ask=null;this.out.unsay('Cut?')}return false}if(k>=.75)return true;if(k>.12){this.ask={t,w:Math.max(2,beat*4),x:q.rx,y:q.ry,flat,still:t,calm:false,dir:Math.sign(pk)};this.out.say('Cut?',Math.max(2,beat*4))}}}
    return this.asked(b,L,t,beat)}
  asked(b,L,t,beat){const A=this.ask,q=L.at(-1);if(!A)return false;if(t-A.t>A.w||!b){this.ask=null;this.out.unsay('Cut?');return false}
    if(q&&!A.calm){let i=L.length-1;while(i>0&&t-L[i].t<.14)i--;A.calm=L[i].t>A.t-.1&&L.slice(i).every(p=>hy(p.rx-q.rx,p.ry-q.ry)<.032)}if(!q||!A.flat||!this.flat(q)||hy(q.x-A.x,q.y-A.y)>.045){A.x=q?.x??A.x;A.y=q?.y??A.y;A.still=t;return false}return t-A.still>=beat}
  /* ---- the Fermata: the baton hand up, palm to the camera, fingers spread wide, still for six tenths of a second */
  fermata(b,L,q,t){const F=this.fer;if(F){if(!b)return;if(b.y<F.y-.045||b.shape==='point'||b.shape==='pinch'||b.shape==='away'){this.fer=null;this.rest[b.side]=t;this.out.hold(false)}else F.y=Math.max(F.y,b.y);return}
    if(!b||!q||q.t!==t){this.up=0;return}
    /* spread is spread for you: well wider than the hand you play with, or plainly wider than it was a moment ago */
    const F5=med(this.log[b.side].slice(-5).map(k=>k.fan)),dt=clamp(t-(this.fanT||t),0,.2);this.fanT=t;if(b.shape!=='open'||t-b.since<.12)this.thin=9;else this.thin=F5<this.thin?F5:this.thin+(F5-this.thin)*dt/3.5;if(b.shape==='open'&&hy(b.fx.v,b.fy.v)>.08)this.wide+=(q.fan-this.wide)*.03;const good=(F5>Math.max(FAN,Math.min(.5,this.wide)*1.5)&&q.pin>.5||F5>.45&&q.pin>.68&&F5>1.33*(this.up?this.thin0:this.thin))&&q.face>.5&&q.face<.95&&q.up>-.45&&q.y>-.03&&(b.shape==='open'||b.shape==='soft');if(!good){if(this.up&&t-this.good>.1)this.up=0;return}this.good=t;
    if(!this.up||hy(q.x-this.ux,q.y-this.uy)>.018){if(!this.up)this.thin0=this.thin;this.up=t;this.ux=q.x;this.uy=q.y;return}if(t-this.up>.6){this.fer={y:b.y,from:this.up-.7};this.up=0;this.out.hold(true)}}
  /* ---- the Cue: a point held to one side, then a nod of the hand that way. The point alone is still a call */
  cue(rd,t){const k=rd.call,h=k&&rd.H[k.side],L=k&&this.log[k.side],q=L&&L.at(-1);/* a finger dipping at the lens can look like a fist for a moment */const dip=this.nod?.out&&h&&h.shape!=='away'&&h.shape!=='open'&&t-(this.nod.pt||0)<.3;if(h?.shape==='point'&&this.nod)this.nod.pt=t;if(!k||!h||!q||k.to!=='new'&&k.to!=='old'||h.shape!=='point'&&!dip){this.nod=null;return false}if(q.t!==t)return false;
    const sx=k.to==='new'?1:-1;let N=this.nod;if(!N||N.side!==k.side||N.to!==k.to){this.nod={side:k.side,to:k.to,t,x:q.rx,y:q.ry,out:0,pk:0,calm:t,n:0};return false}
    const e=(q.rx-N.x)*sx*.75-(q.ry-N.y)*.66;if(!N.out){if(e>.020){N.out=t;N.pk=e;N.held=t-N.t}else if(hy(q.rx-N.x,q.ry-N.y)<.02){N.x+=(q.rx-N.x)*.12;N.y+=(q.ry-N.y)*.12}else if(e<-.03){N.x=q.rx;N.y=q.ry;N.t=t}return false}
    N.pk=Math.max(N.pk,e);if(t-N.out>.7){this.nod=null;return false}if(N.pk>.026&&e<N.pk*.42){const ok=N.held>=.5;this.nod=null;k.done=true;this.nodT=t;if(!ok){this.coach('cue',t);return false}this.out.cue(k.to);return true}return false}
  /* while a finger is nodding the point behind it is still held */
  nodding(t){return!!this.nod?.out||t-this.nodT<.3}
  /* ---- the Swell: both palms up and rising, or both palms down and pressing. It counts only the way the palms are facing, so the hands can go back for more */
  swell(H,t){const a=this.log.Left.at(-1),b=this.log.Right.at(-1);if(!a||!b||t-a.t>.12||t-b.t>.12||H.Left?.shape==='fist'||H.Right?.shape==='fist'){this.sw=null;return false}
    /* below the phone's own height a palm that faces down looks to the tracker as if it faced up, so once it is pressing it goes on pressing */
    const S=this.sw,up=q=>q.up>.45&&q.face<-.4,dn=q=>q.face>.80&&(q.up<-.2||q.face>.93)||q.up>.6&&q.face>.42||S?.on&&S.dir<0&&!(q.face>.42&&q.face<.8&&Math.abs(q.up)<.35),dir=up(a)&&up(b)?1:dn(a)&&dn(b)?-1:0;if(!dir){if(S&&t-S.ok<.15)return S.on;this.sw=null;return false}
    if(!S||S.dir!==dir){this.sw={dir,t,ok:t,ay:a.y,by:b.y,from:t-.2,on:false};return false}S.ok=t;const da=(a.y-S.ay)*dir,db=(b.y-S.by)*dir;
    if(!S.on){if(da>.022&&db>.022&&da<db*3&&db<da*3&&t-S.t>.1)S.on=true;else return false}
    const m=(Math.max(0,da)+Math.max(0,db))/2;if(da>0&&db>0&&m>0)this.out.swell(dir*m/.20);S.ay=a.y;S.by=b.y;return true}
  /* ---- the Pattern: strokes from one turning point to the next. Two whole cycles of four or of three, the same length, and it has your beat */
  track(b,L,t,on,beat){const P=this.pen,q=L.at(-1);if(!on||!b||!q||q.t!==t||b.shape==='fist'||b.shape==='pinch'){if(this.pat&&b&&!on)this.unlock(true);if(!b||!on){this.strokes=[];this.pen=null;this.cand=0}return}
    if(!P)this.pen={x0:b.x,y0:b.y,t0:t,ex:b.x,ey:b.y,et:t,d:0};else{const d=hy(b.x-P.x0,b.y-P.y0);if(d>P.d){P.d=d;P.ex=b.x;P.ey=b.y;P.et=t}
      else if(P.d>.05&&hy(b.x-P.ex,b.y-P.ey)>Math.max(.014,P.d*.17)){const s={x:P.ex-P.x0,y:P.ey-P.y0,t:P.et,t0:P.t0,len:P.d};this.pen={x0:P.ex,y0:P.ey,t0:P.et,ex:b.x,ey:b.y,et:t,d:hy(b.x-P.ex,b.y-P.ey)};this.stroke(s,t)}
      else if(P.d<=.05&&t-P.t0>1.3){this.pen=null;if(!this.pat){this.strokes=[];this.cand=0}}}
    if(this.pat&&t-this.pat.last>this.pat.per*2+.1){this.rest[this.hand]=t;this.unlock()}else if(!this.pat&&this.strokes.length&&t-this.strokes.at(-1).t>1.8){if(this.cand>=4&&this.cand<8)this.coach('pattern',t);this.strokes=[];this.cand=0}}
  stroke(s,t){const S=this.strokes;S.push(s);if(S.length>9)S.shift();const T=this.pat;
    if(T){const want=T.p[T.i%T.p.length];if(want(s.x,s.y)){T.i++;T.miss=0;const d=s.t-T.last;if(d>T.per*.5&&d<T.per*1.6)T.per+=(d-T.per)*.3;T.last=s.t;this.out.beat({per:T.per,at:s.t})}else if(++T.miss>1){this.rest[this.hand]=t;this.unlock()}return}
    /* how far along each pattern the last strokes are, wherever in it they began */
    let best=0,bp=null,bi=0;for(const p of PATS)for(let r=0;r<p.length;r++){let k=0;while(k<S.length&&k<p.length*2&&p[((r-k)%p.length+p.length)%p.length](S[S.length-1-k].x,S[S.length-1-k].y))k++;const q=k/p.length;if(k>=p.length&&q>best){best=q;bp=p;bi=r}}
    const even=n=>{const D=[];/* the first stroke may have waited to begin */for(let i=S.length-n+1;i<S.length;i++)D.push(S[i].t-S[i-1].t);const m=med(D);return m>.2&&m<1.6&&D.every(d=>d>m*.45&&d<m*1.7)?m:0};
    if(!bp||!even(bp.length)){this.cand=best?0:Math.min(this.cand,3);return}const n=bp.length;this.cand=Math.max(4,Math.round(best*n));this.first=S[Math.max(0,S.length-Math.round(best*n))].t0;
    if(best<2||S.length<2*n+0)return;const E=S.slice(-2*n),c2=E[2*n-1].t-E[n-1].t,c1=(E[n-1].t-E[0].t)*n/(n-1);if(Math.abs(c1-c2)>.2*Math.max(c1,c2)||!even(2*n))return;
    this.pat={p:bp,i:bi+1,per:c2/n,last:s.t,miss:0};this.out.beat({per:c2/n,at:s.t,fresh:true})}
  coach(k,t){if(t-this.told<4)return;this.told=t;this.out.coach(k)}
}
/* the least the fingers fan, first to last, when someone means it */
export const FAN=.66;
