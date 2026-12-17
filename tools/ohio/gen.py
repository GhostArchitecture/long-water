import json,re,hashlib,collections,datetime
from motifs import M,BANNED
SLOTS=re.compile(r'\{(\w+)\}')
def lint():
    bad=[]
    for i,k,t in M:
        s=set(x.lower() for x in SLOTS.findall(t))
        if not s-{'name','short'}:bad.append((i,'binds nothing but the name'))
        if re.search(BANNED,t,re.I):bad.append((i,'banned word: '+re.search(BANNED,t,re.I)[0]))
        if len(re.findall(r'[.!?](\s|$)',t))>3:bad.append((i,'more than three sentences'))
        if re.search(r'\d',SLOTS.sub('',t)):bad.append((i,'a number not from the record'))
        if re.search(r'(?<![Tt]he )\{reach\}',t):bad.append((i,'{reach} without its article'))
        if re.search(r'\bthe\s+the\b',t,re.I):bad.append((i,'doubled article'))
    return bad
WORD=['','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen']
TENS=['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety']
def words(n):
    if n<20:return WORD[n]
    if n<100:return TENS[n//10]+('-'+WORD[n%10] if n%10 else '')
    h,r=divmod(n,100);return('a hundred' if h==1 else WORD[h]+' hundred')+(' and '+words(r) if r else '')
KINDWORD=r'\s+(Covered Bridge|Bridge|Historic District|Commercial Historic District|Residential Historic District|Commercial District|District|Park|State Park|Metro ?Park|Nature Preserve|State Nature Preserve|Preserve|Reservation|Dam|Lake|Falls|Spring|Station|Depot|Courthouse|City Hall|Town Hall|Library|Museum|Theatre|Theater|Building|Tower|Mill|Lock)$'
RIVER={}
def reach_name(r):
    n=re.sub(r', Indiana, Ohio$','',r);return n+' Reach'
def slots(s,year_now=2026):
    sh=re.sub(KINDWORD,'',s['n']).strip() or s['n']
    v={'name':s['n'],'short':sh,'reach':reach_name(s['reachName'])}
    if s.get('year') and 1700<s['year']<=year_now:
        v['year']=str(s['year']);a=year_now-s['year']
        if a>=20:v['age']=words(a)+' years'
    return v
def fill(t,v):
    need={x.lower() for x in SLOTS.findall(t)}
    if not need<=set(v):return None
    out=SLOTS.sub(lambda m:(v[m[1].lower()][0].upper()+v[m[1].lower()][1:]) if m[1][0].isupper() else v[m[1]],t)
    return out[0].upper()+out[1:]
def h(*a):return int(hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest(),16)
def assign(seals):
    used=collections.defaultdict(set);out=[]
    for s in sorted(seals,key=lambda s:-s['score']):
        s=dict(s);v=slots(s);s['record']=record(s)
        if s['own']:s['myth']=None;s['why']='own ground: record only';out.append(s);continue
        opts=sorted([m for m in M if s['kind'] in m[1] and m[0] not in used[s['reach']]],key=lambda m:h(s['q'],m[0]))
        for mid,_,t in opts:
            txt=fill(t,v)
            if txt and len(txt)<=330:
                s['myth']=txt;s['motif']=mid;used[s['reach']].add(mid);break
        else:s['myth']=None;s['why']='no unused motif fits in this Reach: record only'
        out.append(s)
    return out
# Sources disagree on the year: show none until settled. Germantown Covered Bridge: Wikidata 1865, Wikipedia 1870.
NOYEAR={'Q58904052'}
def record(s):
    d=s['d'].strip();parts=[]
    if d:parts.append(d[0].upper()+d[1:]+'.')
    if s.get('year') and s['q'] not in NOYEAR:parts.append(f"Dated {s['year']}.")
    if s.get('nrhp'):parts.append('On the National Register of Historic Places.')
    return ' '.join(parts)
if __name__=='__main__':
    b=lint();print('lint:',b or 'clean',len(M),'motifs')
