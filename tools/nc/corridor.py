# Places along the drive: Wikidata within 6 km of the road, and every watershed the road crosses
import json,subprocess,time,math
from shapely.geometry import LineString,shape,box,mapping
UA='Striddent walking game data build (one-off; github.com/GhostArchitecture/long-water)'
c=json.load(open('route_full.json'))['routes'][0]['geometry']['coordinates']
L=LineString(c).simplify(.002);print('route pts',len(L.coords))
# segments of ~0.5 degree
segs=[];cur=[L.coords[0]]
for p in L.coords[1:]:
    cur.append(p)
    xs=[q[0] for q in cur];ys=[q[1] for q in cur]
    if max(xs)-min(xs)>.5 or max(ys)-min(ys)>.5:segs.append(cur);cur=[p]
if len(cur)>1:segs.append(cur)
print('segments',len(segs))
Q='''SELECT ?i ?iLabel ?iDescription ?coord ?cls ?clsLabel ?nrhp ?year ?art ?gone WHERE {
 SERVICE wikibase:box { ?i wdt:P625 ?coord. bd:serviceParam wikibase:cornerSouthWest "Point(%f %f)"^^geo:wktLiteral. bd:serviceParam wikibase:cornerNorthEast "Point(%f %f)"^^geo:wktLiteral. }
 ?i wdt:P31 ?cls.
 OPTIONAL{?i wdt:P649 ?nrhp} OPTIONAL{?i wdt:P571 ?d. BIND(YEAR(?d) AS ?year)} OPTIONAL{?i wdt:P576 ?gone}
 OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>}
 SERVICE wikibase:label{bd:serviceParam wikibase:language "en".}}'''
allb=[]
for k,s in enumerate(segs):
    xs=[q[0] for q in s];ys=[q[1] for q in s];pad=.07
    q=Q%(min(xs)-pad,min(ys)-pad,max(xs)+pad,max(ys)+pad)
    for t in range(3):
        r=subprocess.run(['curl','-s','-m','200','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','-A',UA],capture_output=True)
        try:b=json.loads(r.stdout)['results']['bindings'];break
        except Exception:time.sleep(8);b=None
    print(k,len(b) if b is not None else 'fail',flush=True);allb+=b or [];time.sleep(2)
json.dump({'results':{'bindings':allb}},open('corr_wd.json','w'))
r=subprocess.run(['curl','-s','-m','200','-G','https://hydrowfs.nationalmap.gov/arcgis/rest/services/wbd/MapServer/4/query','--data-urlencode','geometry='+json.dumps({'paths':[[list(p) for p in L.simplify(.02).coords]],'spatialReference':{'wkid':4326}}),'--data-urlencode','geometryType=esriGeometryPolyline','--data-urlencode','inSR=4326','--data-urlencode','outSR=4326','--data-urlencode','spatialRel=esriSpatialRelIntersects','--data-urlencode','outFields=huc8,name','--data-urlencode','maxAllowableOffset=0.003','--data-urlencode','f=geojson'],capture_output=True)
j=json.loads(r.stdout);json.dump(j,open('corr_huc8.json','w'));print('huc',[(f['properties']['huc8'],f['properties']['name']) for f in j['features']])
