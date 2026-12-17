# Relic sets for the Miami Reaches. Every relic hangs on one real, reachable place.
# 'detail' is on record, from the linked source. 'myth' acts only on the Order and is marked.
# 'open': 'on' (walkers may stand at the place), 'bank' (a road bridge: opens within 60 m, never asks you onto the deck),
# 'edge' (an area: opens at its nearest walkable edge). Writes relics.json.
import json,re
W='https://en.wikipedia.org/wiki/'
R={
'05080001':[
 ('Q282889','The Lock-Keeper\'s Tally','on',
  "Six locks together lifted northbound boats 67 feet, in steps of 10 to 12 feet. The gates were white oak, and only rainwater runs through them now.",W+'Lockington_Locks',
  "A stick notched once for every boat brought down the stair. The Order's count never matched the canal's. The canal's was right."),
 ('Q4876328','A Sack Ticket from Bear\'s Mill','on',
  "Opened in 1849 on Greenville Creek, it still grinds grain, run by the Friends of Bear's Mill.",W+'Bear%27s_Mill',
  "The Order sent its flour here to be ground a second time, on the grounds that the first mill had not been listening. This one was."),
 ('Q14716411','Long\'s Peg','bank',
  "Built in 1860 to Stephen H. Long's truss, patented in 1830. It crosses the Great Miami north of Troy in two spans and is called the longest surviving example of its type.",W+'Eldean_Covered_Bridge',
  "The Order holds that a truss is an argument the river cannot win. This peg is the part of the argument that never raised its voice."),
 ('Q5056578','A Sprig of White Cedar','edge',
  "A fen left by the retreating glaciers. Groundwater seeps up through glacial gravel, and northern white cedar and bog birch grow here, plants more at home in the north woods.",W+'Cedar_Bog',
  "The Order keeps it as proof that cold can stay where it was never invited, provided it keeps quiet. The wardens tried the same at meetings, with less success."),
 ('Q6800440','A Receipt from Sidney','bank',
  "Built in 1876 by the Anderson Green Company of Sidney for $3,103, a Howe truss over the Great Miami in Logan County. It closed in 1993 and reopened in 2000 after more than $690,000 of repairs.",W+'McColly_Covered_Bridge',
  "The first bill, paid in full. The second came to more than two hundred times as much, and the Order counts the bridge the better negotiator of the two."),
 ('Q49543578','A Towline Knot','edge',
  "The Piqua Historical Area keeps a replica canal boat on the Miami and Erie Canal.",W+'Miami_and_Erie_Canal',
  "Mules pulled the boats and the rope did the remembering. The Order ties this knot when it wants a thing kept moving without being hurried."),
],
'05080002':[
 ('Q49487806','A Gate Nail from Excello','edge',
  "The remains of an Excello lock on the Miami and Erie Canal stand in Excello Locks Park, Butler County.",W+'Miami_and_Erie_Canal',
  "The gate is gone and the nail stayed. The Order respects anything that holds on after the job has ended."),
 ('Q58904052','The Inverted Bow','on',
  "An inverted bowstring bridge over Little Twin Creek, moved to Center Street in 1911. A vehicle destroyed it, it was rebuilt from its own pieces, and it now carries walkers only.",W+'Germantown_Covered_Bridge',
  "A bow strung upside down shoots nothing. The Order counts it the most restful weapon it owns."),
 ('Q58904070','The Second Key','on',
  "Built in 1829 by Orlistus Roberts. It is said to be Ohio's oldest covered bridge and the oldest of six double-barreled covered bridges left, and it was moved to a park in Eaton in 1990.",W+'Roberts_Covered_Bridge',
  "A bridge with two lanes is given two keys. The Order lost the first long ago and has only ever used the other, which is why its wardens keep to the right."),
 ('Q5491765','A Letter with No Street','on',
  "A two-story log house of 1802, called Ohio's oldest surviving post office. Thomas Jefferson appointed its first postmaster in 1805, and the Great Miami River Trail passes it.",W+'Franklin_Post_Office',
  "Addressed to the Order, care of the river, with no street and no name. It arrived anyway, which the wardens take as the whole case for walking."),
 ('Q7258946','A Toll Token, Never Charged','on',
  "Built in 1869 over Four Mile (Talawanda) Creek near Oxford. It is one of two covered bridges left in Butler County.",W+'Pugh%27s_Mill_Covered_Bridge',
  "Struck for a toll that was never asked. The Order mints a few each year, for bridges that deserve paying and would never say so."),
],
'05090202':[
 ('Q34928648','A Vial of Gorge Cold','edge',
  "Glacial meltwater cut the gorge into Silurian dolomite about 15,000 years ago. Eight acres were named a National Natural Landmark in 1967.",W+'Clifton_Gorge_State_Nature_Preserve',
  "It holds nothing anyone can see. The Order labels it carefully all the same: the cold that cut this gorge is the oldest worker in the Reach, and has never asked for wages."),
 ('Q14716423','The Yellow Spring\'s Claim','edge',
  "The Yellow Spring here gave the village of Yellow Springs its name. The glen has more than twenty miles of public trail, held today by the Glen Helen Association.",W+'Glen_Helen_Nature_Preserve',
  "The Order once set out to name a town after a spring. The spring had already done it, and the Order filed the paperwork anyway."),
 ('Q60742719','A Crown of Kingposts','bank',
  "Built in 1871, a multiple kingpost truss 72 feet long over the East Fork of Todds Fork in Clinton County.",W+'Martinsville_Road_Covered_Bridge',
  "A short bridge with many kings. The Order prefers its kings in numbers, where none of them can get ideas."),
 ('Q8043486','A Pass for Five Trails','on',
  "A 1998 replica of Xenia's brick depot, on the old Pennsylvania Railroad freight yard. Five regional rail trails meet here.",W+'Xenia_Station',
  "Five trails meet here and none of them is in charge. The Order envies the arrangement and has never managed it."),
 ('Q7619266','The Under-Weight','bank',
  "Built in 1878, a 12-panel Howe truss about 140 feet long over Stonelick Creek. It is one lane, posted for 8 tons, and reopened in 2015 after a collapse during repairs.",W+'Stonelick_Covered_Bridge',
  "The Order weighed itself here once and came in under the limit. It has never been prouder of anything."),
]}
BANNED=__import__('motifs').BANNED
def lint():
    bad=[];seen=set()
    for r,l in R.items():
        if not 5<=len(l)<=7:bad.append((r,'set size'))
        for q,n,o,d,u,m in l:
            if q in seen:bad.append((n,'place used twice'))
            seen.add(q)
            if o not in('on','bank','edge'):bad.append((n,'open'))
            for t in(n,m):
                x=re.search(BANNED,t,re.I)
                if x:bad.append((n,'banned: '+x[0]))
            if re.search(r'\d',m):bad.append((n,'number in myth'))
            if len(re.findall(r'[.!?](\s|$)',m))>3:bad.append((n,'over three sentences'))
            if len(m)>240:bad.append((n,'myth too long'))
            if not u.startswith('https://'):bad.append((n,'no source'))
    return bad
if __name__=='__main__':
    A={a['q']:a for a in json.load(open('anchors.json'))};C=json.load(open('snap_cache.json'))
    b=lint();print('lint:',b or 'clean')
    out=[]
    for r,l in R.items():
        for q,n,o,d,u,m in l:
            a=A[q];s=C[q];assert 'd' in s,(n,s)
            assert not a.get('own'),n
            out.append({'id':'relic-'+q,'reach':r,'name':n,'place':a['n'],'q':q,'open':o,'radius':60 if o=='bank' else 40,
                        'at':s['at'],'walk_m':s['d'],'detail':d,'source':u,'myth':m})
    json.dump(out,open('relics.json','w'),indent=1);print(len(out),'relics',{r:len(l) for r,l in R.items()})
