# Writes the approved lore into the game's data: Reach myths and records into the tiles and the base file, relics into
# the tiles (each replacing the seal it stands on), park lines into the Rounds tiles. Run after build_us, scrub and the
# Rounds tiling; it is safe to run again.
import json,glob,os
APP='/home/claude/blueblaze/app'
L=json.load(open('/home/claude/lore_all.json'))
RL,RE,PK=L['relics'],L['reaches'],L['parks']
byseal={v['seal']:v for v in RL.values()}
n=dict(reach=0,relic=0,park=0,base=0)
for f in glob.glob(APP+'/packs/*.json'):
    if f.endswith('index.json'):continue
    t=json.load(open(f));ch=False
    for r in t['reaches']:
        x=RE.get(r['id'])
        if not x:continue
        if not r.get('myth') and x['myth']:r['myth']=x['myth'];ch=True;n['reach']+=1
        if not r.get('facts') and x['facts']:r['facts']=x['facts'];ch=True
    keep=[];rel={x['id']:x for x in t.get('relics',[])}
    for s in t['seals']:
        v=byseal.get(s['id'])
        if v:rel[v['id']]={k:v[k] for k in('id','reach','name','place','lat','lng','r','fact','src','myth')}|{'sort':s.get('sort')};ch=True;n['relic']+=1
        else:keep.append(s)
    if ch:t['seals']=keep;t['relics']=list(rel.values());json.dump(t,open(f,'w'),separators=(',',':'),ensure_ascii=False)
b=json.load(open(APP+'/reaches.json'))
for r in b['reaches']:
    x=RE.get(r['id'])
    if x and not r.get('myth') and x['myth']:r['myth']=x['myth'];n['base']+=1
    if x and not r.get('facts') and x['facts']:r['facts']=x['facts']
json.dump(b,open(APP+'/reaches.json','w'),separators=(',',':'),ensure_ascii=False)
for f in glob.glob(APP+'/rounds/*.json'):
    if f.endswith('index.json'):continue
    t=json.load(open(f));ch=False
    for g in t['grounds']:
        x=PK.get(g['id'])
        if x and g.get('m')!=x['line']:g['m']=x['line'];ch=True;n['park']+=1
    if ch:json.dump(t,open(f,'w'),separators=(',',':'),ensure_ascii=False)
print(n)
