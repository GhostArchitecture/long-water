/* Playing by camera: opens it, hands each frame to the tracker, and hands the tracker's points to the reader. Loaded only when someone turns the camera on. */
import{Reader,feel,sift}from'./read.js?v=12';
import{Lesson,STEPS,sound}from'./learn.js?v=12';
const HANDS='cornucopia-hands-1',PARTS=[['see.js',342],['hands.task.gz',5818],['see.wasm.gz',2904]],KB=PARTS.reduce((s,p)=>s+p[1],0),here=n=>new URL(n,import.meta.url).href.split('?')[0];
const BONES=[[0,1],[1,2],[2,3],[3,4],[0,5],[5,6],[6,7],[7,8],[5,9],[9,10],[10,11],[11,12],[9,13],[13,14],[14,15],[15,16],[13,17],[17,18],[18,19],[19,20],[0,17]];
const sad=(why,words)=>Object.assign(Error(why),{words});
/* the tracker comes from this site, once, and is kept on the device after that */
async function part(n,onto){const url=here(n);let box=null,r=null;try{box=await caches.open(HANDS);r=await box.match(url)}catch{}
  if(!r){try{r=await fetch(url)}catch{}if(!r?.ok)throw sad('fetch',"I couldn't fetch the hand tracker. It needs a connection the first time. Touch still works.");
    const parts=[],rd=r.body.getReader();for(;;){const{done,value}=await rd.read();if(done)break;parts.push(value);onto(value.length/1024)}r=new Response(new Blob(parts));try{await box?.put(url,r.clone())}catch{}}
  else onto(PARTS.find(p=>p[0]===n)[1]);
  return r}
const open1=async r=>{if(typeof DecompressionStream==='undefined')throw sad('old',"This browser is too old to run the hand tracker. Touch still works.");return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()};
export const isKept=async()=>{try{const b=await caches.open(HANDS);return(await Promise.all(PARTS.map(p=>b.match(here(p[0]))))).every(Boolean)}catch{return false}};
/* a worker of our own making, so the music and the orb never wait for it. If a browser can't light one up there, it runs on the page instead */
function tracker(code){const url=URL.createObjectURL(new Blob([code],{type:'text/javascript'}));let w=null,n=0;const wait=new Map(),hear=m=>{const f=wait.get(m.n);wait.delete(m.n);f?.(m)};
  const say=(m,t)=>new Promise(r=>{m.n=++n;wait.set(m.n,r);w.postMessage(m,t||[])});
  const inside=()=>{w=new Worker(url);w.onmessage=e=>hear(e.data);w.onerror=e=>{for(const f of wait.values())f({err:e.message||'worker'});wait.clear()}};
  const onPage=()=>new Promise((ok,no)=>{window.__see={onto:hear};const s=document.createElement('script');s.src=url;s.onload=()=>{w={postMessage:m=>window.__see.take(m),terminate(){window.__see.take({end:1});s.remove();delete window.__see}};ok()};s.onerror=no;document.head.append(s)});
  return{async start(model,wasm){inside();const copy=model.slice(0);let a=await say({init:1,model,wasm},[model]);if(a.err){console.warn('hands',a.err);w.terminate();await onPage();a=await say({init:1,model:copy,wasm});this.slow=true;if(a.err)throw sad(a.err,"This device can't run the hand tracker. Touch still works.")}return a},look:(img,t)=>say({img,t},[img]),stop(){try{w?.terminate()}catch{}URL.revokeObjectURL(url)}}}
const why=(e,app)=>e.words||({NotAllowedError:app?'The camera is blocked for this app. Look in Settings, Apps, Safari, Camera. If it still won\'t open, use the page in Safari. Touch still works.':"The camera wasn't allowed, so it stays off. Touch still works.",NotFoundError:"I can't find a camera on this device. Touch still works.",OverconstrainedError:"I can't find a camera that faces you. Touch still works.",NotReadableError:'Something else is using the camera. Touch still works.',AbortError:"The camera didn't start. Touch still works."}[e.name])||"The camera didn't start. Touch still works.";
export function start(api){
  let stream=null,see=null,on=true,busy=false,raf=0,last=null,lastT=0,ms=40,gap=33,twist=true,turned=0,votes=[],set=false,saw=false,note='Waiting for the camera.',noteT=1e12,stall=0,W=1,H=1;const v=document.createElement('video');v.muted=v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('aria-hidden','true');v.style.cssText='position:fixed;left:0;top:0;width:2px;height:2px;opacity:0;pointer-events:none';document.body.append(v);
  const tell=(s,for_=4)=>{note=s;noteT=performance.now()+for_*1000},now=()=>performance.now()/1000;
  const rd=new Reader({at:api.at,turn:api.turn,free:b=>api.free(b),press:api.press,lift:api.lift,hold:api.hold,sure:api.sure,throw:(p,dx,dy)=>api.fling(p,dx,dy),call:api.call},sound(api.me)?api.me:null);
  /* the lesson: while it runs, the orb is left alone */
  let les=null,lesT=0;const learn=()=>{rd.release();les=new Lesson();lesT=now()},unlearn=me=>{les=null;if(me)rd.me=me;api.learned(me)};
  const stop=()=>{if(!on)return;on=false;rd.release();stream?.getTracks().forEach(t=>t.stop());see?.stop();v.srcObject=null;v.remove();document.removeEventListener('visibilitychange',hid);removeEventListener('pagehide',stop)},hid=()=>{if(document.hidden)fail('I turned the camera off when you left. Turn it on again when you want it.')},fail=w=>{if(!on)return;stop();api.off(w)};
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
    see=tracker(code);await see.start(model,wasm);if(!on)return see.stop();
    tell('Hold up an open hand, fingers up.',1e6);stall=now();pump()}catch(e){console.warn('camera',e);fail(why(e,api.app))}})();
  /* the newest frame, one at a time. A late one is dropped, never queued */
  const pump=()=>{if(!on)return;const go=()=>{if(on){grab();pump()}};if(v.requestVideoFrameCallback)v.requestVideoFrameCallback(go);else requestAnimationFrame(go)};
  async function grab(){if(busy||!v.videoWidth)return;busy=true;const t=now();try{const img=await createImageBitmap(v);W=img.width;H=img.height;const r=await see.look(img,Math.round(t*1000));if(!on)return;if(r.err)throw Error(r.err);ms+=(r.ms-ms)*.1;if(lastT)gap+=(Math.min(.4,t-lastT)*1000-gap)*.1;lastT=t;stall=now();took(r,t)}catch(e){console.warn('look',e);if(now()-stall>4)fail('The hand tracker stopped. Touch still works.')}finally{busy=false}}
  function took(r,t){last=r;
    /* some phones hand an installed app its picture sideways. The first open hand says which way is up */
    if(!set&&r.lm.length){const h=feel(r.lm[0],r.w[0],r.side[0],W,H,0);if(h.ext>1.13){votes.push(((Math.round(h.a/(Math.PI/2))%4)+4)%4);if(votes.length>7){turned=votes.sort((a,b)=>votes.filter(x=>x===a).length-votes.filter(x=>x===b).length).pop();set=true}}if(!set)return}
    const hs=sift(r.lm.map((l,i)=>feel(l,r.w[i],r.side[i],W,H,turned)));
    /* the first hand it ever sees is the one it learns */
    if(!saw&&hs.length){saw=true;noteT=0;if(!sound(api.me)&&!api.told)learn()}
    if(les){const h=hs.find(k=>k.side===les.side)||hs.sort((a,b)=>b.size-a.size)[0];if(h){les.side=h.side;lesT=t;les.step(h,t);if(les.done)unlearn(les.result())}return}
    step(hs,t)}
  function step(hs,t){const c=api.now(),had=rd.seen;twist=gap<(twist?125:80);c.twist=twist;rd.step(hs,t,c);
    if(had&&!rd.seen)tell(c.lead==='it'?"I can't see your hand, so I have it.":c.lead==='you'?"I can't see your hand. The orb stays where you left it.":"I can't see your hand. The orb drifts back to the shape.",5)}
  return{stop,
    /* once a drawn frame: move the orb on, and notice when nothing has been seen for a while */
    frame(dt){if(!on||les)return;rd.glide(dt,now());if(stall&&now()-stall>.6&&rd.seen)step([],now())},
    /* what to say under the orb, or nothing if the page has something better */
    line(k){if(performance.now()<noteT)return note;if(!saw)return'';if(rd.call?.to){const s=api.calling(rd.call.to,rd.call.done);if(s)return s}if(rd.lock)return{low:'Floor',high:'Air',mid:'Voice'}[rd.lock]+' is held still.';if(k)return{hush:'Hush. Closer takes the voice, then all of it.',throw:'Thrown.',catch:'Caught. Raise your fist for shorter.',sink:'Under. Push in to go deeper.'}[k];return api.now().lead==='it'?'I have it. Close your fist to take hold.':''},
    learn,skip(){if(!les)return;les.skip();if(les.done)unlearn(les.result())},quit(){if(les)unlearn(null)},lesson:()=>les&&!les.done?{i:les.i,n:STEPS.length,key:STEPS[les.i][0],name:STEPS[les.i][1],say:STEPS[les.i][2],k:les.k,lost:now()-lesT>1.2}:null,
    /* who is being called, and how nearly */
    calling:()=>rd.call?.to&&!rd.call.done?rd.call:null,
    seen:()=>saw,air:()=>twist,ready:()=>!!rd.ready,
    stats:()=>({ms:Math.round(ms),gap:Math.round(gap),turned,page:!!see?.slow,twist}),
    /* what the camera makes of you: bones, never the picture */
    draw(g,w,h,C,beat){g.clearRect(0,0,w,h);const r=last;if(!r?.lm.length)return;const q=turned%2,k=Math.min(w/(q?H:W),h/(q?W:H)),c=[1,0,-1,0][turned],s=[0,1,0,-1][turned],P=(p)=>{const u=(p.x-.5)*W,v=(p.y-.5)*H;return[w/2-(u*c-v*s)*k,h/2+(u*s+v*c)*k]};
      r.lm.forEach((l,i)=>{const p=l.map(P),me=!rd.m||rd.m.side==='both'||rd.m.side===r.side[i];g.strokeStyle=me?C.bone:C.dim;g.lineWidth=2;g.lineCap='round';g.beginPath();for(const[a,b]of BONES){g.moveTo(...p[a]);g.lineTo(...p[b])}g.stroke();
        if(rd.call?.to&&rd.call.side===r.side[i]&&!les){g.strokeStyle=C.flame;g.lineWidth=3;g.beginPath();g.arc(p[8][0],p[8][1],Math.max(6,Math.hypot(p[9][0]-p[0][0],p[9][1]-p[0][1])*.5),-Math.PI/2,-Math.PI/2+Math.PI*2*rd.call.k);g.stroke()}
        if(me&&!les&&rd.m&&rd.m.side!=='both'){const x=(p[0][0]+p[9][0])/2,y=(p[0][1]+p[9][1])/2,R=Math.hypot(p[9][0]-p[0][0],p[9][1]-p[0][1])*1.5,f=rd.hushing(beat);if(f>.3){g.strokeStyle=C.flame;g.lineWidth=f>=1?3:1.6;g.beginPath();g.arc(x,y,R,-Math.PI/2,-Math.PI/2+Math.PI*2*f);g.stroke()}}})}}}
