# Nationwide Rounds: river-basin tiles of grounds, Rounds and the water between them, loaded around the walker like the seal tiles
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
sub("let TIX=null,TLOAD={},SNAPC={};","""let TIX=null,TLOAD={},SNAPC={},RIX=null,RLOAD={},rWait=0;
async function rtiles(){if(!AT||!pos||Date.now()<rWait)return;try{if(!RIX)RIX=await(await fetch('rounds/index.json')).json()}catch{rWait=Date.now()+60000;return}
 const near=RIX.filter(([id,x0,y0,x1,y1])=>!RLOAD[id]&&pos.lng>x0-1.2&&pos.lng<x1+1.2&&pos.lat>y0-.9&&pos.lat<y1+.9);if(!near.length)return;for(const[id]of near)RLOAD[id]='…';
 const got=await Promise.all(near.map(([id])=>fetch('rounds/'+id+'.json').then(r=>r.json()).catch(()=>null)));let n=0;
 if(!AT.gi)AT.gi=Object.fromEntries(AT.grounds.map((g,i)=>[g.id,i]));
 for(let i=0;i<near.length;i++){const t=got[i];if(!t){delete RLOAD[near[i][0]];rWait=Date.now()+60000;continue}RLOAD[near[i][0]]=1;n++;
  for(const g of t.grounds)if(!AT.g[g.id]){AT.g[g.id]=g;AT.gi[g.id]=AT.grounds.length;AT.grounds.push(g)}
  for(const r of t.rounds)if(!AT.r[r.id]&&AT.g[r.g]){AT.r[r.id]=r;AT.rounds.push(r);(AT.of[r.g]=AT.of[r.g]||[]).push(r)}
  for(const[a,b]of t.water||[])if(a in AT.gi&&b in AT.gi)AT.water.push([AT.gi[a],AT.gi[b]])}
 if(n&&netOn&&mapOK){map.getSource('rings').setData(geo(AT.rounds.filter(r=>r.l).map(r=>ringOf(r).map(p=>[p.lng,p.lat]))));netWas='';netPaint()}if(n){stand();paint()}}""")
sub("async function tiles(){if(!pos)return;","async function tiles(){if(!pos)return;rtiles();")
sub("for(const r of j.rounds)(AT.of[r.g]=AT.of[r.g]||[]).push(r);if(pos)paint()}catch{}}","for(const r of j.rounds)(AT.of[r.g]=AT.of[r.g]||[]).push(r);if(pos){paint();rtiles()}}catch{}}")
s=s.replace("window.__lw={tiles,","window.__lw={tiles,rtiles,get AT(){return AT},get RLOAD(){return RLOAD},",1)
open(f,'w').write(s);print('patched')
