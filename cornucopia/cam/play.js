/* Playing by camera: opens it, hands each frame to the tracker, and hands the tracker's points to the reader. Loaded only when someone turns the camera on. */
import{Reader,feel,sift}from'./read.js?v=16';
import{Baton}from'./baton.js?v=16';
import{stand,Ears,Senses,Drum}from'./strike.js?v=16';
import{Lesson,STEPS,sound}from'./learn.js?v=16';
const HANDS='cornucopia-hands-1',PARTS=[['see.js',342],['hands.task.gz',5818],['see.wasm.gz',2904]],KB=PARTS.reduce((s,p)=>s+p[1],0),BODY=['body.task.gz',4853],here=n=>new URL(n,import.meta.url).href.split('?')[0];
const BONES=[[0,1],[1,2],[2,3],[3,4],[0,5],[5,6],[6,7],[7,8],[5,9],[9,10],[10,11],[11,12],[9,13],[13,14],[14,15],[15,16],[13,17],[17,18],[18,19],[19,20],[0,17]];
/* how far the camera runs behind the microphone here. Learnt from the first few slaps, and kept until the page closes */
const LAG={lag:0,sure:false};
const sad=(why,words)=>Object.assign(Error(why),{words});
/* the tracker comes from this site, once, and is kept on the device after that */
async function part(n,onto){const url=here(n);let box=null,r=null;try{box=await caches.open(HANDS);r=await box.match(url)}catch{}
  if(!r){try{r=await fetch(url)}catch{}if(!r?.ok)throw sad('fetch',"I couldn't fetch the hand tracker. It needs a connection the first time. Touch still works.");
    const parts=[],rd=r.body.getReader();for(;;){const{done,value}=await rd.read();if(done)break;parts.push(value);onto(value.length/1024)}r=new Response(new Blob(parts));try{await box?.put(url,r.clone())}catch{}}
  else onto([...PARTS,BODY].find(p=>p[0]===n)[1]);
  return r}
const open1=async r=>{if(typeof DecompressionStream==='undefined')throw sad('old',"This browser is too old to run the hand tracker. Touch still works.");return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()};
export const bodyKept=async()=>{try{return!!await(await caches.open(HANDS)).match(here(BODY[0]))}catch{return false}};
export const isKept=async()=>{try{const b=await caches.open(HANDS);return(await Promise.all(PARTS.map(p=>b.match(here(p[0]))))).every(Boolean)}catch{return false}};
/* a worker of our own making, so the music and the orb never wait for it. If a browser can't light one up there, it runs on the page instead */
/* the same library, asked for a body in place of hands. Strikes need to know where your lap and your chest are */
const bodyDesk=code=>code.slice(0,code.lastIndexOf('let L=null;async function take'))+`let L=null;async function take(m){try{
  if(m.end){L?.close();L=null;return}
  if(m.init){if(!new OffscreenCanvas(1,1).getContext('webgl2'))throw Error('no graphics off the page');self.ModuleFactory=Factory;const wasm=URL.createObjectURL(new Blob([m.wasm],{type:'application/wasm'}));
    L=await V.PoseLandmarker.createFromOptions({wasmLoaderPath:'',wasmBinaryPath:wasm},{baseOptions:{modelAssetBuffer:new Uint8Array(m.model),delegate:'CPU'},runningMode:'VIDEO',numPoses:1});
    URL.revokeObjectURL(wasm);for(const k of['fetch','XMLHttpRequest','WebSocket','EventSource','WebTransport','importScripts'])try{self[k]=undefined}catch{}
    send({n:m.n,ok:1});return}
  let r={};const t=performance.now();L.detectForVideo(m.img,m.t,q=>{r={lm:q.landmarks[0]?.map(p=>[p.x,p.y,p.z,p.visibility])||null,w:q.worldLandmarks[0]?.map(p=>[p.x,p.y,p.z])||null}});m.img.close?.();send({n:m.n,...r,ms:performance.now()-t})
}catch(x){send({n:m.n,err:String(x&&x.message||x)})}}
onmessage=e=>take(e.data)})();`;
function tracker(code,alone){const url=URL.createObjectURL(new Blob([code],{type:'text/javascript'}));let w=null,n=0;const wait=new Map(),hear=m=>{const f=wait.get(m.n);wait.delete(m.n);f?.(m)};
  const say=(m,t)=>new Promise(r=>{m.n=++n;wait.set(m.n,r);w.postMessage(m,t||[])});
  const inside=()=>{w=new Worker(url);w.onmessage=e=>hear(e.data);w.onerror=e=>{for(const f of wait.values())f({err:e.message||'worker'});wait.clear()}};
  const onPage=()=>new Promise((ok,no)=>{window.__see={onto:hear};const s=document.createElement('script');s.src=url;s.onload=()=>{w={postMessage:m=>window.__see.take(m),terminate(){window.__see.take({end:1});s.remove();delete window.__see}};ok()};s.onerror=no;document.head.append(s)});
  return{async start(model,wasm){inside();const copy=model.slice(0);let a=await say({init:1,model,wasm},[model]);if(a.err&&alone)throw Error(a.err);if(a.err){console.warn('hands',a.err);w.terminate();await onPage();a=await say({init:1,model:copy,wasm});this.slow=true;if(a.err)throw sad(a.err,"This device can't run the hand tracker. Touch still works.")}return a},look:(img,t)=>say({img,t},[img]),stop(){try{w?.terminate()}catch{}URL.revokeObjectURL(url)}}}
const why=(e,app)=>e.words||({NotAllowedError:app?'The camera is blocked for this app. Look in Settings, Apps, Safari, Camera. If it still won\'t open, use the page in Safari. Touch still works.':"The camera wasn't allowed, so it stays off. Touch still works.",NotFoundError:"I can't find a camera on this device. Touch still works.",OverconstrainedError:"I can't find a camera that faces you. Touch still works.",NotReadableError:'Something else is using the camera. Touch still works.',AbortError:"The camera didn't start. Touch still works."}[e.name])||"The camera didn't start. Touch still works.";
export function start(api){
  let stream=null,see=null,on=true,busy=false,last=null,lastT=0,ms=40,gap=33,twist=true,turned=0,votes=[],set=false,saw=false,note='Waiting for the camera.',noteT=1e12,stall=0,W=1,H=1,shot=0;const v=document.createElement('video');v.muted=v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('aria-hidden','true');v.style.cssText='position:fixed;left:0;top:0;width:2px;height:2px;opacity:0;pointer-events:none';document.body.append(v);
  const tell=(s,for_=4,least=0)=>{note=s;noteT=performance.now()+for_*1000;shown=performance.now();queue=[];must=least},now=()=>performance.now()/1000;
  /* what a phrase or a strike is answered with. It speaks at once, unless another answer has only just begun */
  let queue=[],shown=0,must=0,frozen=false;const say=(s,for_=2.6)=>{const n=performance.now();if(n<noteT&&n-shown<must){queue.push([s,for_]);return}note=s;noteT=n+for_*1000;shown=n;must=900},unsay=s=>{if(note===s)noteT=0;queue=queue.filter(q=>q[0]!==s)},next=()=>{const n=performance.now();if(queue.length&&(n>=noteT||n-shown>must)){const q=queue.shift();note=q[0];noteT=n+q[1]*1000;shown=n;must=900}};
  /* one clock at a time. The Pattern comes before the lap, the lap before the songs. Every change says whose beat it is now */
  const PH=api.phrases;let pat=null,lap=null,rule='',missed=false;const CLOCK={pat:'I have your beat.',lap:'Your hands have the beat.','':"Back to the songs' beat."},/* eighths on your lap are still your beat, so a lap twice as quick or half as quick counts as the same one */fold=k=>{if(!k)return k;const b=api.now().beat;let p=k.per;while(p<b*.7)p*=2;while(p>b*1.42)p/=2;return{per:p,at:k.at}},clocks=quiet=>{const k=pat||fold(lap),w=pat?'pat':lap?'lap':'';PH.clock(k);if(w!==rule){rule=w;missed=!!quiet;if(!quiet)say(CLOCK[w])}};
  const COACH={cue:'That looked like a cue - hold the point, then nod',pattern:'That looked like a beat - trace it twice the same way'};
  const baton=new Baton({beat(k,quiet){if(k?.fresh)drum.fresh();if(k?.fresh)lap=null;const had=!!pat;pat=k;if(!k&&had)drum.fresh();clocks(quiet)},
    cut(){const w=PH.cut();if(w===false)return;tell('',0);setTimeout(()=>on&&tell('Cut.',2,900),Math.max(0,w*1000-110))},
    hold(k,quiet){frozen=k;PH.hold(k);if(!quiet)say(k?'Holding.':'Resuming.',2)},
    cue(to){const n=PH.cue(to);if(n)say(to==='new'?`bringing in ${n}.`:`${n}, once more.`,3.6)},
    swell(d){const e=PH.swell(d);if(e)say(e==='hi'?"I can't give it more.":"It's all the way down.")},
    say,unsay,coach:k=>say(COACH[k],4),
    lost(){if(rd.H.Left||rd.H.Right){tell("I can't see your hand. Bring it back into view.",4,2200);blind=[note,()=>!!rd.H[baton.hand]]}else if(now()-hitT>1.5)gone(api.now());if(missed){missed=false;say(CLOCK[rule])}}},api.baton);
  /* strikes: a second pair of eyes for the body, and an ear for the slap. Only if asked for */
  let eyes=null,ear=null,mic=null,anM=null,anO=null,micN=null,bBusy=false,bT=0,bGap=40,bN=0,off0=null,lastC=0,strikes='',hitT=-9,onT=0;const senses=new Senses(LAG);
  const drum=new Drum({beat(k){lap=k;clocks()},roll(k,long){PH.roll(k);if(!k&&long>2)say('Settling.')},mark(){if(PH.mark())say('Marked.')},clap(){api.fling(.8,0,0)}});
  const fists=()=>['Left','Right'].some(s=>rd.H[s]?.shape==='fist'||rd.fist),struck=l=>{for(const h of l){if(fists()||les)continue;hitT=h.t;for(const s of h.hand==='B'?['Left','Right']:[h.hand==='L'?'Left':'Right'])if(!(pat&&s===baton.hand))baton.struck[s]=now();if(PH.on()||h.site==='clap')drum.hit(h,!!pat)}},
  hear=()=>{if(!ear)return;const c=micN.context,C=c.currentTime,o=now()-C;off0=off0===null?o:Math.min(off0+2e-5,o);const n=Math.min(8192,Math.round((C-lastC)*c.sampleRate));if(n<256)return;lastC=C;const a=new Float32Array(8192),b=new Float32Array(8192);anM.getFloatTimeDomainData(a);anO.getFloatTimeDomainData(b);const got=ear.hear(a.subarray(8192-n),b.subarray(8192-n),C+off0);for(const k of got)struck(senses.slap(k.t))},
  watch=async(img,t)=>{bBusy=true;try{const r=await eyes.look(img,Math.round(t*1000));if(!on||!eyes)return;if(r.err)throw Error(r.err);if(bT)bGap+=(Math.min(.4,t-bT)*1000-bGap)*.06;bT=t;bN++;struck(senses.body(stand(r.lm,W,H,turned,r.w),t));if(bN>60&&bGap>56)quiet('This device is too slow to see a strike land, so strikes are off. The signs and phrases still work.')}catch(e){console.warn('body',e);quiet('Strikes stopped working, so they are off. The signs and phrases still work.')}finally{bBusy=false}},
  quiet=w=>{strikes='';eyes?.stop();eyes=null;ear=null;mic?.getTracks().forEach(t=>t.stop());mic=null;try{micN?.disconnect();anO&&api.ears().out.disconnect(anO)}catch{}micN=anM=anO=null;if(senses.sure){LAG.lag=senses.lag;LAG.sure=true}lap=null;if(w){api.quiet();if(rule==='lap')clocks();tell(w,6)}},
  arm=async(code,wasm)=>{strikes='wait';let got=0;try{let m;try{m=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}})}catch(e){throw sad('mic',"I can't use the microphone, so strikes are off. The signs and phrases still work.")}if(!on)return m.getTracks().forEach(t=>t.stop());mic=m;api.heard();
    const model=await part(BODY[0],k=>{got+=k;if(on)tell(`Getting strikes ready, ${Math.min(99,Math.round(got/BODY[1]*100))} in 100.`,1e6)}).then(open1);if(!on)return;const e=tracker(bodyDesk(code),true);await e.start(model,wasm);if(!on)return e.stop();eyes=e;
    const{ac,out}=api.ears();micN=ac.createMediaStreamSource(mic);anM=ac.createAnalyser();anO=ac.createAnalyser();anM.fftSize=anO.fftSize=8192;micN.connect(anM);out.connect(anO);lastC=ac.currentTime;ear=new Ears(ac.sampleRate);strikes='on';tell('',0);onT=now()}catch(e){console.warn('strikes',e);if(on)quiet(e.words||"I couldn't get strikes ready, so they are off. The signs and phrases still work.")}};
  const rd=new Reader({at:api.at,turn:api.turn,free:(b,slow)=>{api.free(b,0,slow);if(slow&&b==='low')say('Letting go.')},press:api.press,lift:(k,slow)=>{api.lift(k,slow);if(slow&&k==='catch')say('Letting go.')},hold:api.hold,sure:api.sure,throw:(p,dx,dy)=>api.fling(p,dx,dy),call:api.call},sound(api.me)?api.me:null);
  /* the lesson: while it runs, the orb is left alone */
  let les=null,lesT=0,wasOn=false;const learn=()=>{rd.release();les=new Lesson();lesT=now()},unlearn=me=>{les=null;if(me)rd.me=me;api.learned(me)};
  const stop=()=>{if(!on)return;on=false;rd.release();stream?.getTracks().forEach(t=>t.stop());see?.stop();quiet();baton.drop(true);PH.clock(null);PH.roll(false);v.srcObject=null;v.remove();document.removeEventListener('visibilitychange',hid);removeEventListener('pagehide',stop)},hid=()=>{if(document.hidden)fail('I turned the camera off when you left. Turn it on again when you want it.')},fail=w=>{if(!on)return;stop();api.off(w)};
  document.addEventListener('visibilitychange',hid);addEventListener('pagehide',stop);
  (async()=>{await 0;try{
    if(!navigator.mediaDevices?.getUserMedia)throw sad('none',api.app?"The installed app can't reach the camera on this phone. The page in Safari can. Touch still works.":"This browser doesn't offer the camera to web pages. Touch still works.");
    const slow=setTimeout(()=>{if(on&&!stream)tell('Still waiting for the camera. If nothing has asked you, turn it off and on. Touch still works.',1e6)},9000);
    /* the picture only, never the sound */
    let s;try{s=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:'user',width:{ideal:640},height:{ideal:480},frameRate:{ideal:30}}})}finally{clearTimeout(slow)}
    if(!on){s.getTracks().forEach(t=>t.stop());return}stream=s;s.getVideoTracks()[0].onended=()=>fail('The camera closed by itself. '+(api.ios?'iPhone does that now and then, and restarting the phone clears it. ':'')+'Touch still works.');
    v.srcObject=s;v.play().catch(()=>{});api.opened();
    let got=0;tell('Getting the hand tracker ready.',1e6);const add=k=>{got+=k;if(on)tell(`Getting the hand tracker ready, ${Math.min(99,Math.round(got/KB*100))} in 100.`,1e6)};
    const[code,model,wasm]=await Promise.all([part(PARTS[0][0],add).then(r=>r.text()),part(PARTS[1][0],add).then(open1),part(PARTS[2][0],add).then(open1)]);if(!on)return;
    see=tracker(code);const spare=api.strikes?wasm.slice(0):null;await see.start(model,wasm);if(!on)return see.stop();if(spare){await arm(code,spare);if(!on)return}
    if(!strikes&&api.strikes){setTimeout(()=>on&&!saw&&tell('Hold up an open hand, fingers up.',1e6),3500)}else tell('Hold up an open hand, fingers up.',1e6);stall=now();pump()}catch(e){console.warn('camera',e);fail(why(e,api.app))}})();
  /* the newest frame, one at a time. A late one is dropped, never queued */
  /* when a frame was really taken. A busy page hears about it late, by a different amount each time, so go by the camera's own clock */
  let mOff=null,mWas=0;const when=f=>{if(!f)return 0;if(f.captureTime)return f.captureTime/1000;const m=f.mediaTime;if(!(m>mWas)){mWas=m||0;mOff=null;return 0}mWas=m;const o=now()-m;mOff=mOff===null?o:Math.min(mOff+1e-4,o);return m+mOff};
  const pump=()=>{if(!on)return;const go=(_,f)=>{if(on){shot=when(f);grab();if(eyes&&!bBusy&&v.videoWidth){const t=now(),at=shot&&t-shot<.4&&t>=shot?shot:t;bBusy=true;createImageBitmap(v).then(i=>eyes?watch(i,Math.max(at,bT+.001)):(bBusy=false),()=>{bBusy=false})}pump()}};if(v.requestVideoFrameCallback)v.requestVideoFrameCallback(go);else requestAnimationFrame(go)};
  async function grab(){if(busy||!v.videoWidth)return;busy=true;const t=now();try{const img=await createImageBitmap(v);W=img.width;H=img.height;const r=await see.look(img,Math.round(t*1000));if(!on)return;if(r.err)throw Error(r.err);ms+=(r.ms-ms)*.1;if(lastT)gap+=(Math.min(.4,t-lastT)*1000-gap)*.1;lastT=t;stall=now();took(r,t)}catch(e){console.warn('look',e);if(now()-stall>4)fail('The hand tracker stopped. Touch still works.')}finally{busy=false}}
  function took(r,t){last=r;
    /* some phones hand an installed app its picture sideways. The first open hand says which way is up */
    if(!set&&r.lm.length){const h=feel(r.lm[0],r.w[0],r.side[0],W,H,0);if(h.ext>1.13){votes.push(((Math.round(h.a/(Math.PI/2))%4)+4)%4);if(votes.length>7){turned=votes.sort((a,b)=>votes.filter(x=>x===a).length-votes.filter(x=>x===b).length).pop();set=true}}if(!set)return}
    const hs=sift(r.lm.map((l,i)=>feel(l,r.w[i],r.side[i],W,H,turned)));
    /* the first hand it ever sees is the one it learns */
    if(!saw&&hs.length){saw=true;noteT=0;if(!sound(api.me)&&!api.told)learn()}
    if(les){const h=hs.find(k=>k.side===les.side)||hs.sort((a,b)=>b.size-a.size)[0];if(h){les.side=h.side;lesT=t;les.step(h,t);if(les.done)unlearn(les.result())}return}
    step(hs,t)}
  /* it says it can't see a hand only for as long as that is so */
  let blind=null;const sight=()=>{if(!blind||!blind[1]())return;if(note===blind[0]){must=Math.min(must,900);noteT=Math.min(noteT,Math.max(performance.now(),shown+900))}blind=null},gone=c=>{tell(c.lead==='it'?"I can't see your hand, so I have it.":c.lead==='you'?"I can't see your hand. The orb stays where you left it.":"I can't see your hand. The orb drifts back to the shape.",5,2200);blind=[note,()=>rd.seen]};
  /* nothing a phrase or a strike set going outlives its crossing */
  const over=k=>{if(!k&&(pat||lap||frozen||wasOn)){frozen=false;pat=lap=null;rule='';baton.drop(true);drum.reset();queue=queue.filter(q=>q[0]==='Cut.')}wasOn=k};
  function step(hs,t){const c=api.now(),had=rd.seen;twist=gap<(twist?125:80);c.twist=twist;c.baton=baton;over(c.on);baton.hand=api.batonNow();rd.step(hs,t,c);
    /* a hand that is drumming is often too quick for the hand tracker. That isn't a hand gone missing */
    if(!had&&rd.seen)must=Math.min(must,900);if(had&&!rd.seen&&now()-hitT>1.5&&!baton.slipped())gone(c);sight()}
  return{stop,
    /* once a drawn frame: move the orb on, and notice when nothing has been seen for a while */
    frame(dt){if(!on)return;over(api.now().on);next();hear();drum.tick(now());if(les)return;rd.glide(dt,now());if(stall&&now()-stall>.6&&rd.seen)step([],now())},
    /* what to say under the orb, or nothing if the page has something better */
    line(k){if(performance.now()<noteT)return note;if(frozen)return'Holding.';if(strikes==='on'&&!senses.sure&&!les&&now()-onT<25)return'Slap your lap three times, so I can match what I see to what I hear.';if(!saw)return'';if(rd.call?.to){const s=api.calling(rd.call.to,rd.call.done);if(s)return s}if(rd.lock)return{low:'Floor',high:'Air',mid:'Voice'}[rd.lock]+' is held still.';if(k)return{hush:'Hush. Closer takes the voice, then all of it.',throw:'Thrown.',catch:'Caught. Raise your fist for shorter.',sink:'Under. Push in to go deeper.'}[k];return api.now().lead==='it'?'I have it. Close your fist to take hold.':''},
    learn,skip(){if(!les)return;les.skip();if(les.done)unlearn(les.result())},quit(){if(les)unlearn(null)},lesson:()=>les&&!les.done?{i:les.i,n:STEPS.length,key:STEPS[les.i][0],name:STEPS[les.i][1],say:STEPS[les.i][2],k:les.k,lost:now()-lesT>1.2}:null,
    /* who is being called, and how nearly */
    calling:()=>rd.call?.to&&!rd.call.done?rd.call:null,
    seen:()=>saw,air:()=>twist,ready:()=>!!rd.ready,
    stats:()=>({strikes,bGap:Math.round(bGap),lag:Math.round(senses.lag*1000),rule,ms:Math.round(ms),gap:Math.round(gap),turned,page:!!see?.slow,twist}),
    /* what the camera makes of you: bones, never the picture */
    draw(g,w,h,C,beat){g.clearRect(0,0,w,h);const r=last;if(!r?.lm.length)return;const q=turned%2,k=Math.min(w/(q?H:W),h/(q?W:H)),c=[1,0,-1,0][turned],s=[0,1,0,-1][turned],P=(p)=>{const u=(p.x-.5)*W,v=(p.y-.5)*H;return[w/2-(u*c-v*s)*k,h/2+(u*s+v*c)*k]};
      r.lm.forEach((l,i)=>{const p=l.map(P),me=!rd.m||rd.m.side==='both'||rd.m.side===r.side[i];g.strokeStyle=me?C.bone:C.dim;g.lineWidth=2;g.lineCap='round';g.beginPath();for(const[a,b]of BONES){g.moveTo(...p[a]);g.lineTo(...p[b])}g.stroke();
        if(rd.call?.to&&rd.call.side===r.side[i]&&!les){g.strokeStyle=C.flame;g.lineWidth=3;g.beginPath();g.arc(p[8][0],p[8][1],Math.max(6,Math.hypot(p[9][0]-p[0][0],p[9][1]-p[0][1])*.5),-Math.PI/2,-Math.PI/2+Math.PI*2*rd.call.k);g.stroke()}
        if(me&&!les&&rd.m&&rd.m.side!=='both'){const x=(p[0][0]+p[9][0])/2,y=(p[0][1]+p[9][1])/2,R=Math.hypot(p[9][0]-p[0][0],p[9][1]-p[0][1])*1.5,f=rd.hushing(beat);if(f>.3){g.strokeStyle=C.flame;g.lineWidth=f>=1?3:1.6;g.beginPath();g.arc(x,y,R,-Math.PI/2,-Math.PI/2+Math.PI*2*f);g.stroke()}}})}}}
