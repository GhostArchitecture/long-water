import json,subprocess
from shapely.geometry import shape,Point
OE=['Cleveland','Independence','Valley View','Peninsula','Akron','Barberton','New Franklin','Canal Fulton','Massillon','Bolivar','Newark','Baltimore','Canal Winchester','Lockbourne','Groveport','Circleville','Chillicothe','Waverly','Portsmouth','Columbus','Granville','Roscoe Village|Coshocton','Dresden','Zanesville','McConnelsville','Marietta','East Liverpool','Logan','Nelsonville']
ME=['Cincinnati','St. Bernard','Lockland','Sharonville','Hamilton','Middletown','Franklin','Miamisburg','West Carrollton','Dayton','Tipp City','Troy','Piqua','Lockington','Fort Loramie','Minster','New Bremen','St. Marys','Spencerville','Delphos','Ottoville','Defiance','Napoleon','Waterville','Maumee','Toledo']
def q(names):
    vals=' '.join(f'"{n.split("|")[-1]}, Ohio"@en' for n in names)
    s=f'SELECT ?t ?c WHERE {{ VALUES ?t {{{vals}}} ?a schema:name ?t; schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>. ?i wdt:P625 ?c }}'
    r=subprocess.run(['curl','-s','-m','90','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+s,'-H','Accept: application/sparql-results+json','-A','Striddent-atlas/0.1'],capture_output=True)
    return {b['t']['value'][:-6]:tuple(map(float,b['c']['value'][6:-1].split())) for b in json.loads(r.stdout)['results']['bindings']}
H=json.load(open('huc4.json'))['features']
def reach(c):
    p=Point(c);return next((f['properties']['huc8'] for f in H if shape(f['geometry']).contains(p)),None)
out={}
for canal,names,src in(('Ohio and Erie Canal',OE,'https://en.wikipedia.org/wiki/Ohio_and_Erie_Canal'),('Miami and Erie Canal',ME,'https://en.wikipedia.org/wiki/Miami_and_Erie_Canal')):
    got=q(names);miss=[n for n in names if n.split('|')[-1] not in got];print(canal,'placed',len(got),'missing',miss)
    for t,c in got.items():
        r=reach(c);out.setdefault(r,{}).setdefault(canal,{'towns':[],'source':src})['towns'].append(t)
json.dump(out,open('canal_reaches.json','w'),indent=1)
names={f['properties']['huc8']:f['properties']['name'] for f in H}
for r,v in sorted(out.items(),key=lambda x:names.get(x[0],'')):print(' ',names.get(r),'|',{k:(x['towns'],'sourced' if x['source'] else 'UNVERIFIED') for k,x in v.items()})
