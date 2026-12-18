import json,items,set1,set2,set3
from items import ITEMS,BX,BY
ITEMS.sort(key=lambda i:i['cat'])
CAT=json.load(open('/home/claude/avatar/cat/items.json'))
SETS=[(22,'The Traces'),(44,'Fur and river'),(74,'The Canal'),(98,'Mill and workshop'),(116,'Union and home guard'),(134,'Frontier marksmen and drovers'),(148,'The Flood of 1913'),(175,'The Order')]
setOf=lambda n:next(name for top,name in SETS if n<=top)
row={int(r[0]):r for r in CAT}
for it in ITEMS:it['set']=setOf(it['cat']);it['lore']=row[it['cat']][5]
TN=['Common','Uncommon','Rare','Very rare','Legendary','Mythic']
cat={'tiers':[sum(1 for r in CAT if r[3]==t) for t in TN],'sets':[[name,sum(1 for r in CAT if setOf(int(r[0]))==name)] for _,name in SETS]}
A=json.load(open('/home/claude/blueblaze/app/avatar.json'));A['items']=ITEMS;A['catalog']=cat;A['anchor']['hand']['f']=[BX+2,BY+11]
json.dump(A,open('/home/claude/blueblaze/app/avatar.json','w'),separators=(',',':'));print(len(ITEMS),'pieces')
