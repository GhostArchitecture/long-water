import json,items,set1,set2,set3
from items import ITEMS,BX,BY
ITEMS.sort(key=lambda i:i['cat'])
A=json.load(open('/home/claude/blueblaze/app/avatar.json'));A['items']=ITEMS;A['anchor']['hand']['f']=[BX+2,BY+11]
json.dump(A,open('/home/claude/blueblaze/app/avatar.json','w'),separators=(',',':'));print(len(ITEMS),'pieces')
