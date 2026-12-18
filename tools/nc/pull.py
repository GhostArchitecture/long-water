import subprocess,json,time,sys,os
UA='Striddent walking game data build (one-off; github.com/GhostArchitecture/long-water)'
def ov(q,out):
    for k in range(3):
        r=subprocess.run(['curl','-s','-m','300','-A',UA,'-o',out,'-w','%{http_code}','--data-urlencode','data='+q,'https://overpass.openstreetmap.fr/api/interpreter'],capture_output=True,text=True)
        if r.stdout=='200' and os.path.getsize(out)>200 and open(out,'rb').read(1)==b'{':return True
        time.sleep(6)
    return False
BB='35.63,-78.50,36.26,-77.72'
what=sys.argv[1]
if what=='trails':print('trails',ov(f'[out:json][timeout:280];(way["highway"~"^(path|footway|track|bridleway|steps)$"]["name"]({BB});relation["route"~"^(hiking|foot|walking)$"]["name"]({BB}););out geom;','nc_trails.json'))
if what=='parks':print('parks',ov(f'[out:json][timeout:280];(way["leisure"~"^(park|nature_reserve)$"]["name"]({BB});relation["leisure"~"^(park|nature_reserve)$"]["name"]({BB});way["boundary"="protected_area"]["name"]({BB});relation["boundary"="protected_area"]["name"]({BB}););out geom;','nc_parks.json'))
if what=='wd':
    Q='''SELECT ?i ?iLabel ?iDescription ?coord ?cls ?clsLabel ?nrhp ?year ?art ?gone WHERE {
 SERVICE wikibase:around { ?i wdt:P625 ?coord. bd:serviceParam wikibase:center "Point(-78.112 35.945)"^^geo:wktLiteral. bd:serviceParam wikibase:radius "36". }
 ?i wdt:P31 ?cls.
 OPTIONAL{?i wdt:P649 ?nrhp} OPTIONAL{?i wdt:P571 ?d. BIND(YEAR(?d) AS ?year)} OPTIONAL{?i wdt:P576 ?gone}
 OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>}
 SERVICE wikibase:label{bd:serviceParam wikibase:language "en".}}'''
    r=subprocess.run(['curl','-s','-m','280','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+Q,'-H','Accept: application/sparql-results+json','-A',UA],capture_output=True)
    j=json.loads(r.stdout);json.dump(j,open('nc_wd.json','w'));print('wd',len(j['results']['bindings']))
if what=='huc':
    r=subprocess.run(['curl','-s','-m','200','-G','https://hydrowfs.nationalmap.gov/arcgis/rest/services/wbd/MapServer/4/query','--data-urlencode','geometry=-79.4,35.2,-76.8,36.7','--data-urlencode','geometryType=esriGeometryEnvelope','--data-urlencode','inSR=4326','--data-urlencode','outSR=4326','--data-urlencode','spatialRel=esriSpatialRelIntersects','--data-urlencode','outFields=huc8,name','--data-urlencode','maxAllowableOffset=0.003','--data-urlencode','f=geojson'],capture_output=True)
    j=json.loads(r.stdout);json.dump(j,open('nc_huc8.json','w'));print('huc',[(f['properties']['huc8'],f['properties']['name']) for f in j['features']])
