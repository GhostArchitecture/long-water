"""Builds pilgrims.json: the fourteen hand-picked pilgrimages (hand-picked and approved, 18 Dec 2026).
Grounds outlines from OpenStreetMap via Nominatim (ODbL). Records are hand-written from sourced facts; see
claude/striddent-pilgrimage-lore.md in the project. Nothing here is generated."""
import json,math,sys
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pilgrims_osm')+'/'
n=json.load(open(P+'nom.json'));n2=json.load(open(P+'nom2.json'));mft=json.load(open(P+'mft.json'))
def poly(lst,typ=None):
    for x in lst:
        g=x.get('geojson',{})
        if g.get('type')=='Polygon' and (typ is None or x.get('type')==typ): return g['coordinates'][0]
def dp(pts,eps):   # Douglas-Peucker in metres
    if len(pts)<4: return pts
    lat0=math.radians(pts[0][1]);X=lambda p:(p[0]*111320*math.cos(lat0),p[1]*110540)
    def rec(a,b):
        A,B=X(pts[a]),X(pts[b]);best,bi=0,None
        for i in range(a+1,b):
            Q=X(pts[i]);dx,dy=B[0]-A[0],B[1]-A[1];L=dx*dx+dy*dy or 1
            u=max(0,min(1,((Q[0]-A[0])*dx+(Q[1]-A[1])*dy)/L));d=math.hypot(A[0]+u*dx-Q[0],A[1]+u*dy-Q[1])
            if d>best: best,bi=d,i
        return rec(a,bi)[:-1]+rec(bi,b) if best>eps else [pts[a],pts[b]]
    return rec(0,len(pts)-1)
R5=lambda o:[[round(x,5),round(y,5)] for x,y in o]
def move(lat,lng,m,brg):
    return lat+math.degrees(m*math.cos(math.radians(brg))/6371008), lng+math.degrees(m*math.sin(math.radians(brg))/6371008/math.cos(math.radians(lat)))
G=lambda k,t=None:R5(dp(poly(n[k],t),4))
line=R5(dp(mft[0]['geojson']['coordinates'],4))
SUN={'k':'sun'}
CH_RULE={'k':'sun','not':[[0,7.5,13]]}   # daylight, and not on Sunday mornings while people gather
FRAMES={'garden':'The Order claims nothing here. It notes only that you came on foot, kept to the lanes and left the gate as you found it.',
 'church':'The Order stops at the kerb. What happens inside belongs to the people who meet there.',
 'earth':'The Order has no story for this ground and does not try to tell one. It has keepers of its own; the walker’s part is to stay on the path and know whose it was.',
 'vet':'The Order is silent here. Stand at the monument, read what it says, and go on.'}
PRESERVE='The people who built this left no record of their own name for it. Nations forced out of Ohio in the 1800s, among them the Shawnee, Miami and Potawatomi, helped win World Heritage status for Ohio’s earthworks and work with the people who keep them today.'
JOT={'garden':'Kept the quiet','church':'Kept the quiet','earth':'Kept the path','vet':'Stood at the monument'}
mound=(39.62760,-84.28088)
S=[
 dict(id='woodside',name='Woodside Cemetery & Arboretum',cat='garden',town='Middletown',at=(39.499964,-84.40761),r=40,grounds=G('woodside'),hours=SUN,
  hp='The Soldiers Circle, Section 5, with the Butler County Civil War Memorial',
  rec=['Organised in June 1891; the first burial came that December.','It was named an arboretum for its 110th anniversary, and over 2,000 of its trees and shrubs are placed on the lot maps.','Its first map was drawn by Earnshaw and Punshon, the engineers who mapped Spring Grove, and it still hangs in the office.'],
  hn='Gate hours are not posted. Daylight only.',
  src=[['Cemeteries of Middletown','https://sites.rootsweb.com/~ohmidcem/cm-Woodside1.htm'],['Landscape Architect','https://landscapearchitect.com/landscape-articles/from-mausoleum-to-arboretum-woodside-cemetery-and-arboretum-middletown-ohio'],['The Historical Marker Database','https://www.hmdb.org/m.asp?m=29977']]),
 dict(id='greenwood',name='Greenwood Cemetery',cat='garden',town='Hamilton',at=(39.4056714,-84.5392311),r=60,grounds=G('greenwood'),hours=SUN,
  hp='The main entrance on Greenwood Avenue',
  rec=['The Greenwood Cemetery Association formed in 1848, on land bought from David Bigham.','Adolph Strauch drew the plan, but Hamilton’s own leading citizens did most of the laying out.','It went on the National Register in 1994.'],
  hn='Gate hours are not posted. Daylight only.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/Greenwood_Cemetery_(Hamilton,_Ohio)'],['Waymarking','https://www.waymarking.com/waymarks/wm722V_Greenwood_Cemetery_Hamilton_OH']]),
 dict(id='lebanon',name='Lebanon Cemetery',cat='garden',town='Lebanon',at=(39.43693,-84.21381),r=40,grounds=G('lebanon'),hours=SUN,
  hp='The entrance arch on Hunter Street',
  rec=['The association was organised in the town hall on 20 June 1850, and the city has run the cemetery since 1960.','Its Romanesque entrance arch on Hunter Street, by Charles Henderson and J. J. Mills, joined the National Register in 1984.','Governor Thomas Corwin is buried here; his parents lie across town in the older Pioneer Cemetery.'],
  hn='City cemetery. Daylight only.',
  src=[['Warren County Genealogical Society','https://wcgsoh.org/cem/Lebanon-A-G.htm'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84000157'],['Dodds Memorials','https://doddsmemorials.com/?p=8476']]),
 dict(id='woodland',name='Woodland Cemetery & Arboretum',cat='garden',town='Dayton',at=(39.742778,-84.179167),r=70,grounds=G('woodland','cemetery'),hours={'k':'daily','h':[8,19],'std':[8,18]},
  hp='The gateway, chapel and office at 118 Woodland Avenue',
  rec=['Founded in 1841 by John Van Cleve, the first boy born in Dayton, and one of the nation’s five oldest rural garden cemeteries.','It holds the Wright brothers, Paul Laurence Dunbar, Erma Bombeck, Charles Kettering and James M. Cox.','Dayton had about 6,000 people when it laid out room for more than 100,000.'],
  hn='Gates open 8 am to 7 pm, 6 pm in winter.',
  src=[['Wright State University Libraries','https://www.libraries.wright.edu/community/outofthebox/2012/05/01/woodland-cemetery/'],['Ohio Magazine','https://www.ohiomagazine.com/ohio-life/article/eternal-reward'],['Woodland Cemetery','https://woodlandcemetery.org/history']]),
 dict(id='springgrove',name='Spring Grove Cemetery & Arboretum',cat='garden',town='Cincinnati',at=(39.164558,-84.522672),r=80,grounds=G('springgrove'),hours={'k':'daily','h':[8,18]},
  hp='The main entrance on Spring Grove Avenue',
  rec=['Members of the Cincinnati Horticultural Society formed it in 1844.','From 1855 Adolph Strauch remade its marshy ground with his landscape lawn plan, which became the model for American cemeteries, and it now covers 733 acres.','Strauch is buried on an island in it.'],
  hn='Open daily, 8 am to 6 pm.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/Spring_Grove_Cemetery'],['SAH Archipedia','https://sah-archipedia.org/node/80871'],['The Cultural Landscape Foundation','https://www.tclf.org/pioneer/adolph-strauch']]),
 dict(id='emmanuelg',name='Emmanuel’s Evangelical Lutheran Church',cat='church',town='Germantown',at=(39.6279029,-84.3713515),r=38,ring=None,grounds={'c':[39.6279029,-84.3713515],'r':55},hours=CH_RULE,
  hp='The public sidewalk in front',
  rec=['A Gothic Revival church at 30 West Warren Street, built in 1867 and on the National Register since 1990.','The congregation was 58 years old by the time it built it.'],
  hn='Daylight, from the street. Not on Sunday mornings.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/Emmanuel%27s_Evangelical_Lutheran_Church']]),
 dict(id='jacobs',name='Jacob’s Church',cat='church',town='Miamisburg',at=(39.6420639,-84.2865243),r=38,grounds={'c':[39.6420639,-84.2865243],'r':55},hours=CH_RULE,
  hp='The public sidewalk in front',
  rec=['Henry and David Groby built it at 213 East Central Avenue in 1864, while the Civil War was still being fought.','It is Gothic Revival, and on the National Register since 1990.'],
  hn='Daylight, from the street. Not on Sunday mornings.',
  src=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/90001290'],['Wikipedia','https://en.wikipedia.org/wiki/Jacob%27s_Church']]),
 dict(id='ststephen',name='St. Stephen Church',cat='church',town='Hamilton',at=(39.4020494,-84.5602174),r=38,grounds={'c':[39.4020494,-84.5602174],'r':55},hours=CH_RULE,
  hp='The public sidewalk in front',
  rec=['Built in the 1850s in Hamilton’s German Village, with its tower added in 1912, and on the National Register since 1982.','Since 1989 it has been home to St. Julie Billiart parish.','A fire gutted it in 1990, a month before it was to be dedicated again; firefighters saved the stained glass, and it was rebuilt inside its own walls.'],
  hn='Daylight, from the street. Not on Sunday mornings.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/St._Stephen_Church_and_Rectory'],['The Catholic Telegraph','https://issuu.com/thecatholictelegraph/docs/0822_magazine_lr/s/16851033'],['GCatholic','https://gcatholic.org/churches/usa-06/29230']]),
 dict(id='emmanuelc',name='Emmanuel Catholic Church',cat='church',town='Dayton',at=(39.7533586,-84.1935903),r=38,grounds={'c':[39.7533586,-84.1935903],'r':55},hours=CH_RULE,
  hp='The public sidewalk in front',
  rec=['The parish, founded in 1837, is the oldest Catholic parish in Dayton.','Leon Beaver designed the German Gothic church that stands at 149 Franklin Street, finished in 1873.','The parish is 36 years older than its walls.'],
  hn='Daylight, from the street. Not on Sunday mornings.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/Emmanuel_Catholic_Church_(Dayton,_Ohio)'],['Emmanuel Catholic Church','https://www.emmanuelcatholic.com/?p=599']]),
 dict(id='miamisburg',name='Miamisburg Mound',cat='earth',town='Miamisburg',at=move(*mound,80,180),r=45,ring=[mound[0],mound[1],50,150],grounds=G('mmpark'),hours=SUN,
  hp='The kiosk at the base. No credit and no Climb on the steps',
  rec=['A burial mound that the Adena built in stages between about 800 BC and AD 100, and one of the two largest conical mounds in eastern North America.','Excavation in 1869 found its layers.','Charles F. Kettering bought the land as a park, and it has been under state protection since 1929.'],
  hn='City park, open in daylight.',
  src=[['Ohio History Connection','https://www.ohiohistory.org/?p=782'],['Clio','https://theclio.com/entry/39470'],['Trek Ohio','https://trekohio.com/2014/08/03/miamisburg-mound/']]),
 dict(id='sunwatch',name='SunWatch Indian Village',cat='earth',town='Dayton',at=(39.71634,-84.231577),r=80,grounds=G('sunwatch'),
  hours={'k':'week','d':{'6':[10,16],'0':[12,16]}},
  hp='The interpretive centre entrance. Admission is separate and up to you',
  rec=['A Fort Ancient village from the 1200s beside the Great Miami River, found by amateurs in the 1960s and excavated from 1971, when a sewage plant was planned on the site.','The houses stand again in their original postholes, and a post in the plaza is thought to have tracked the sun for planting.','It became a National Historic Landmark in 1990.'],
  hn='Sources disagree on its hours. Counted only when both agree it is open: Saturday 10 to 4, Sunday noon to 4.',
  src=[['Wikipedia','https://en.wikipedia.org/wiki/SunWatch_Indian_Village'],['EXARC','https://EXARC.net/venues/sunwatch-indian-village-us'],['Destination Dayton','https://www.destinationdayton.org/things-to-do/attractions/sunwatch/']]),
 dict(id='fortancient',name='Fort Ancient Earthworks',cat='earth',town='Oregonia',at=(39.4067312,-84.0892161),r=70,grounds=R5(dp(poly(n2['fortancient2']),5)),
  hours={'k':'week','d':{'3':[10,17],'4':[10,17],'5':[10,17],'6':[10,17],'0':[12,17]}},
  hp='The museum and trailhead. Credit only on the marked trails',
  rec=['The largest hilltop enclosure in North America, built by Hopewell people on a bluff above the Little Miami River, about AD 1 to 400.','The later Fort Ancient culture takes its name from this hill, which was never a fort.','It is part of the Hopewell Ceremonial Earthworks, Ohio’s World Heritage site.'],
  hn='Wednesday to Saturday 10 to 5, Sunday noon to 5. Trails are not surfaced.',
  src=[['Ohio History Connection','https://www.ohiohistory.org/?p=712'],['See Ohio First','https://seeohiofirst.org/sites/252'],['Hopewell Ceremonial Earthworks','https://hopewellearthworks.org/city/oregonia/']]),
 dict(id='miamifort',name='Miami Fort',cat='earth',town='Shawnee Lookout, North Bend',at=(line[0][1],line[0][0]),r=60,grounds={'line':line,'buf':150},hours=SUN,
  hp='The Miami Fort trailhead, where the park road ends. Credit only on the 1.4-mile trail',
  rec=['An earthwork built by Adena and Hopewell people on the ridge above the meeting of the Ohio and Great Miami rivers.','A University of Cincinnati survey in 2008 found its berms running almost six kilometres, and concluded it was likely a water works, not a fort.','The name has not caught up.'],
  hn='Open daily, dawn to dusk.',
  src=[['Great Parks of Hamilton County','https://greatparks.org/parks/shawnee-lookout/miami-fort-trail'],['University of Cincinnati','https://www.uc.edu/news/articles/legacy/enews/2008/09/revising-and-re-sizing-history--new-work-showsohio-site-to-beancient-water-works-not-a-fort.html']]),
 dict(id='daytonnational',name='Dayton National Cemetery',cat='vet',town='Dayton',at=(39.7469945,-84.2601681),r=40,grounds=G('dnc'),hours=SUN,
  hp='The Soldiers’ Monument. Never during a committal service',
  rec=['Established in 1867 for veterans who died at the Central Branch of the National Home for Disabled Volunteer Soldiers, now the Dayton VA Medical Center.','The Soldiers’ Monument at its centre was begun in 1873 and finished in 1877.','A live bugler plays each weekday.'],
  hn='Open daily, sunrise to sunset. If a service is under way, wait or come back.',
  src=[['National Cemetery Administration','https://www.cem.va.gov/CEM/cems/nchp/dayton.asp'],['National Park Service','https://www.nps.gov/nr/travel/national_cemeteries/ohio/Dayton_National_Cemetery.html'],['Dayton Daily News','https://www.daytondailynews.com/news/drone-eye-view-the-beautiful-and-somber-dayton-national-cemetery/ZUyEyIFt3WdA3d2EIXU0oM/']]),
]
BANNED='ancient mystical whispers secrets realm tapestry journey embark delve timeless echoes beckons ethereal arcane shrouded enigmatic testament nestled'.split()
import re
for s in S:
    s['lat'],s['lng']=round(s['at'][0],6),round(s['at'][1],6);del s['at']
    if s.get('ring') is None: s.pop('ring',None)
    s['jot']=JOT[s['cat']]
    assert 1<=len(s['rec'])<=3, s['id']
    for t in s['rec']+[s['hp'],s['hn']]:
        clean=re.sub(r'Fort Ancient( culture| Earthworks)?','',t)
        bad=[w for w in BANNED if re.search(r'\b'+w+r'\b',clean,re.I)]
        assert not bad,(s['id'],bad)
out={'frames':FRAMES,'preserve':PRESERVE,'sites':S}
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/blueblaze/app/pilgrims.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(len(S),'sites',os.path.getsize('/home/claude/blueblaze/app/pilgrims.json'),'bytes')
# honour point inside or beside its grounds?
def inside(lat,lng,o):
    k=False;j=len(o)-1
    for i in range(len(o)):
        a,b=o[i];c,d=o[j]
        if (b>lat)!=(d>lat) and lng<(c-a)*(lat-b)/(d-b)+a: k=not k
        j=i
    return k
for s in S:
    g=s['grounds']
    if isinstance(g,list): print(s['id'],'honour inside grounds:',inside(s['lat'],s['lng'],g),len(g),'pts')
