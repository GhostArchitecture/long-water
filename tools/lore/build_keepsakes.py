# Builds app/keepsakes.json: one keepsake per Reach that has Order myth (Waters 01-18 only; Alaska, Hawaii and the
# Caribbean stay held). Objects cycle within each subregion so neighbouring Reaches differ.
import json,hashlib,sys,os
sys.path.insert(0,os.path.dirname(__file__));sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','us'))
from keepsakes import OBJ,MAT,FOUND
from respect import drop
H=lambda s:int(hashlib.sha1(s.encode()).hexdigest()[:8],16)
L=json.load(open('/home/claude/lore_all.json'))['reaches']
H4=json.load(open('/home/claude/us/huc4_names.json'))
keys=sorted(OBJ)
for k,(n,m,g,l) in OBJ.items():
  assert len(g)==16 and all(len(r)==16 and set(r)<=set('.oabcd') for r in g),k
  assert m in MAT and len(l)==2
items=[];by4={}
for h,v in sorted(L.items()):
  if not v.get('myth') or h[:2]>'18':continue
  by4.setdefault(h[:4],[]).append(h)
for h4,hs in by4.items():
  order=sorted(keys,key=lambda k:H(h4+k))
  for i,h in enumerate(hs):
    o=order[i%len(order)];v=L[h];a=v.get('anchor') or ''
    if a and drop(a,''):a=''
    m=H(h+'m')%len(MAT[OBJ[o][1]])
    items.append([h,v['name'],o,m,H(h+'l')%2,(H(h+'f')%3) if a else -1,a])
out={'v':1,'obj':{k:[n,mt,g,l] for k,(n,mt,g,l) in OBJ.items()},'mat':MAT,'found':FOUND,'h4':{k:H4.get(k,'') for k in by4},'items':items}
assert all(out['h4'].values()),[k for k,v in out['h4'].items() if not v]
json.dump(out,open('/home/claude/blueblaze/app/keepsakes.json','w'),separators=(',',':'),ensure_ascii=False)
print(len(items),len(by4),os.path.getsize('/home/claude/blueblaze/app/keepsakes.json'),sum(1 for x in items if not x[6]))
