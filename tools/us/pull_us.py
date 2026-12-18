# Nationwide pulls for the pack: HUC8 basins, tribal land boundaries, and Wikidata places by state. Resumable: skips files already there.
import json,subprocess,time,os,sys
UA='Striddent walking game data build (one-off; github.com/GhostArchitecture/long-water)'
def get(url,params,out,t=280):
    a=['curl','-s','-m',str(t),'-G',url,'-A',UA,'-H','Accept: application/sparql-results+json','-o',out,'-w','%{http_code}']
    for k,v in params.items():a+=['--data-urlencode',f'{k}={v}']
    return subprocess.run(a,capture_output=True,text=True).stdout
what=sys.argv[1]
if what=='huc':
    os.makedirs('huc',exist_ok=True);off=0
    while True:
        f=f'huc/h8_{off}.json'
        if not os.path.exists(f):
            c=get('https://hydrowfs.nationalmap.gov/arcgis/rest/services/wbd/MapServer/4/query',{'where':'1=1','outFields':'huc8,name','outSR':'4326','maxAllowableOffset':'0.004','resultOffset':str(off),'resultRecordCount':'200','orderByFields':'huc8','f':'geojson'},f)
        n=len(json.load(open(f)).get('features',[]))
        print('huc',off,n,flush=True)
        if n<200:break
        off+=200
if what=='tribal':
    c=get('https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/AIANNHA/MapServer/2/query',{'where':'1=1','outFields':'NAME','outSR':'4326','maxAllowableOffset':'0.002','f':'geojson'},'tribal.json')
    print('tribal',c,len(json.load(open('tribal.json')).get('features',[])))
if what=='wd':
    # state QIDs
    S={'AL':'Q173','AK':'Q797','AZ':'Q816','AR':'Q1612','CA':'Q99','CO':'Q1261','CT':'Q779','DE':'Q1393','FL':'Q812','GA':'Q1428','HI':'Q782','ID':'Q1221','IL':'Q1204','IN':'Q1415','IA':'Q1546','KS':'Q1558','KY':'Q1603','LA':'Q1588','ME':'Q724','MD':'Q1391','MA':'Q771','MI':'Q1166','MN':'Q1527','MS':'Q1494','MO':'Q1581','MT':'Q1212','NE':'Q1553','NV':'Q1227','NH':'Q759','NJ':'Q1408','NM':'Q1522','NY':'Q1384','NC':'Q1454','ND':'Q1207','OH':'Q1397','OK':'Q1649','OR':'Q824','PA':'Q1400','RI':'Q1387','SC':'Q1456','SD':'Q1211','TN':'Q1509','TX':'Q1439','UT':'Q829','VT':'Q16551','VA':'Q1370','WA':'Q1223','WV':'Q1371','WI':'Q1537','WY':'Q1214','DC':'Q3551781','PR':'Q1183'}
    order=sys.argv[2].split(',') if len(sys.argv)>2 else list(S)
    src=open('/home/claude/long-water/tools/ohio/wd.py').read()
    Q=src[src.index("Q='''")+5:src.index("'''",src.index("Q='''")+5)];g={};exec(src[src.index('parts='):src.index('\nfor k,v')],g);parts=g['parts']
    Q=Q.replace('?i wdt:P131* wd:Q1397;','?i wdt:P131* wd:%s;').replace('OPTIONAL{?i wdt:P649 ?nrhp}','OPTIONAL{?i wdt:P649 ?nrhp} OPTIONAL{?i wdt:P576 ?gone}').replace('?art WHERE','?art ?gone WHERE')
    os.makedirs('wd',exist_ok=True)
    for st in order:
        for k,v in parts.items():
            f=f'wd/{st}_{k}.json'
            if os.path.exists(f) and os.path.getsize(f)>100:continue
            for t in range(3):
                c=get('https://query.wikidata.org/sparql',{'query':Q.replace('wd:%s;','wd:'+S[st]+';')%v},f+'.tmp')
                try:n=len(json.load(open(f+'.tmp'))['results']['bindings']);os.rename(f+'.tmp',f);break
                except Exception:n='fail '+c;time.sleep(20)
            print(st,k,n,flush=True);time.sleep(2)
