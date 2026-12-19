import json,glob,sys,collections
sys.path.insert(0,'/home/claude/audit');from respect import drop
APP='/home/claude/blueblaze/app/';why=collections.Counter();gone=[]
for f in sorted(glob.glob(APP+'packs/*.json')):
    if f.endswith('index.json'):continue
    t=json.load(open(f));keep=[]
    for s in t['seals']:
        w=drop(s['name'],s.get('sort',''))
        if w:why[w]+=1;gone.append(s['name'])
        else:keep.append(s)
    if len(keep)!=len(t['seals']):t['seals']=keep;json.dump(t,open(f,'w'),separators=(',',':'),ensure_ascii=False)
b=json.load(open(APP+'reaches.json'));k=[s for s in b['seals'] if not drop(s['name'],s.get('sort',''))]
print('base dropped',[s['name'] for s in b['seals'] if drop(s['name'],s.get('sort',''))],'relics flagged',[r['name'] for r in b['relics'] if drop(r.get('at',r['name']),'')])
b['seals']=k;json.dump(b,open(APP+'reaches.json','w'),separators=(',',':'),ensure_ascii=False)
print(dict(why),len(gone));print(' | '.join(gone))
