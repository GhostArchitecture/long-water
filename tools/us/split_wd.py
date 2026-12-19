# States too large for one Wikidata query (Texas, California): the same query, county batch by county batch, merged into the usual file.
import json,os,sys,time,subprocess,urllib.parse
UA='Striddent walking game data build (one-off; github.com/GhostArchitecture/long-water)'
def ask(q,out):
    r=subprocess.run(['curl','-s','-m','120','-A',UA,'-H','Accept: application/sparql-results+json','-o',out,'-w','%{http_code}','--data-urlencode','query='+q,'https://query.wikidata.org/sparql'],capture_output=True,text=True)
    try:return json.load(open(out))['results']['bindings']
    except Exception:return None
S={'TX':'Q1439','CA':'Q99'}
src=open('/home/claude/long-water/tools/ohio/wd.py').read()
Q=src[src.index("Q='''")+5:src.index("'''",src.index("Q='''")+5)];g={};exec(src[src.index('parts='):src.index('\nfor k,v')],g);parts=g['parts']
Q=Q.replace('OPTIONAL{?i wdt:P649 ?nrhp}','OPTIONAL{?i wdt:P649 ?nrhp} OPTIONAL{?i wdt:P576 ?gone}').replace('?art WHERE','?art ?gone WHERE')
assert '?i wdt:P131* wd:Q1397;' in Q
st,k,size=sys.argv[1],sys.argv[2],int(sys.argv[3])
f=f'wd/{st}_{k}.json'
if os.path.exists(f):sys.exit()
import re
ids=re.findall(r'wd:Q\d+',parts[k][parts[k].index('{'):parts[k].index('}')]);rest=parts[k][parts[k].index('}')+1:];print(st,k,'classes',len(ids),flush=True)
rows=[];bad=0
def run(batch):
    global bad
    q=Q.replace('?i wdt:P131* wd:Q1397;','?i wdt:P131* wd:%s;'%S[st])%('VALUES ?cls {'+' '.join(batch)+'}'+rest)
    for t in range(2):
        b=ask(q,'/tmp/part_%s_%s.json'%(st,k))
        if b is not None:rows.extend(b);return
        time.sleep(8)
    if len(batch)>1:h=len(batch)//2;run(batch[:h]);run(batch[h:])
    else:bad+=1;print('  class failed',batch,flush=True)
for i in range(0,len(ids),size):run(ids[i:i+size]);print(st,k,i+size,len(rows),flush=True);time.sleep(1.5)
seen=set();out=[]
for b in rows:
    key=json.dumps(b,sort_keys=True)
    if key not in seen:seen.add(key);out.append(b)
json.dump({'results':{'bindings':out}},open(f,'w'));print(st,k,'done',len(out),'failed classes',bad,flush=True)
