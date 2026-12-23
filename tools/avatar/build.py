import json,items,set1,set2,set3,set_w1,wsets,set4,set5,set6,set7,set8,set9,set10,set11,set_w2,set_w3,set_w4,set_w5,set_w6
from items import ITEMS,BX,BY
ITEMS.sort(key=lambda i:i['cat'])
CAT=json.load(open('/home/claude/avatar/cat/items.json'))
SETS=[(22,'The Traces'),(44,'Fur and river'),(74,'The Canal'),(98,'Mill and workshop'),(116,'Union and home guard'),(134,'Frontier marksmen and drovers'),(148,'The Flood of 1913'),(175,'The Order')]
setOf=lambda n:next(name for top,name in SETS if n<=top)
WR=wsets.rows();WN={int(r[0]):r for r in WR}
row={int(r[0]):r for r in CAT};row.update(WN)
for it in ITEMS:
    r=row[it['cat']];it['lore']=r[5]
    if it['cat']>175:it['set']=r[8];it['w']=r[7]
    else:it['set']=setOf(it['cat'])
TN=['Common','Uncommon','Rare','Very rare','Legendary','Mythic']
cat={'wsets':[[w,n,6] for w,n,_ in wsets.SETS],'tiers':[sum(1 for r in CAT if r[3]==t) for t in TN],'sets':[[name,sum(1 for r in CAT if setOf(int(r[0]))==name)] for _,name in SETS]}
A=json.load(open('/home/claude/blueblaze/app/avatar.json'));A['items']=ITEMS;A['catalog']=cat;A['anchor']['hand']['f']=[BX+2,BY+11]
json.dump(A,open('/home/claude/blueblaze/app/avatar.json','w'),separators=(',',':'));print(len(ITEMS),'pieces')
