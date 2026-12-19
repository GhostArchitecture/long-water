# Audit fixes, 18 Dec: standing no longer depends on which tiles are loaded; a broken oath's cost stays with its Court; tiles retry after a failed fetch.
import re,sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
sub("const crank=c=>","let CTX={};const fctFill=()=>{S.fct=S.fct||{};for(const id in S.found)if(!S.fct[id]&&CTX[id])S.fct[id]=CTX[id]};\nconst crank=c=>")
sub("if(RX)for(const x of RX.seals)if(x.ct===c&&lit(x.id))s+=10;if(S.oath&&S.oath.c===c)s+=20;const b=S.broke;if(b&&b.c===c)s-=b.pen;return s}",
    "fctFill();for(const id in S.fct)if(S.fct[id]===c[0]&&S.found[id])s+=10;if(S.oath&&S.oath.c===c)s+=20;const b=S.broke;s-=S.pens?(S.pens[c]||0):(b&&b.c===c?b.pen||0:0);return s}")
sub("S.oath=null;S.broke={c,s:season(),pen:((S.broke&&S.broke.c===c)?S.broke.pen:0)+pen,d:dayKey()};",
    "S.oath=null;if(!S.pens){S.pens={};if(S.broke&&S.broke.pen)S.pens[S.broke.c]=S.broke.pen}S.pens[c]=(S.pens[c]||0)+pen;S.broke={c,s:season(),d:dayKey()};")
sub("verd:(()=>{const v={...(b.verd||{})};",
    "fct:{...o.fct,...n.fct},pens:(()=>{const P=x=>x.pens||(x.broke&&x.broke.pen?{[x.broke.c]:x.broke.pen}:null),p=P(a),q=P(b);if(!p&&!q)return;const r={...(p||{})};for(const k in q||{})r[k]=Math.max(r[k]||0,q[k]);return r})(),verd:(()=>{const v={...(b.verd||{})};")
sub("function rebuild(){","function rebuild(){CTX=Object.fromEntries(RX.seals.filter(x=>x.ct).map(x=>[x.id,x.ct[0]]));fctFill();")
sub("else{S.found[t.id]=dayKey();const gen=","else{S.found[t.id]=dayKey();fctFill();const gen=")
sub("try{if(!TIX)TIX=await(await fetch('packs/index.json')).json()}catch{return}","try{if(!TIX)TIX=await(await fetch('packs/index.json')).json()}catch{tilesAt=null;tilesWait=Date.now()+60000;return}")
sub("if(!t){delete TLOAD[near[i][0]];continue}","if(!t){delete TLOAD[near[i][0]];tilesAt=null;tilesWait=Date.now()+60000;continue}")
sub("if(RX&&(!tilesAt||dist(tilesAt,p)>15000)){","if(RX&&Date.now()>tilesWait&&(!tilesAt||dist(tilesAt,p)>15000)){")
m=re.search(r"(let|var) [^;\n]*\btilesAt\b",s);assert m;s=s[:m.start()]+"let tilesWait=0;"+s[m.start():]
open(f,'w').write(s);print('patched')
