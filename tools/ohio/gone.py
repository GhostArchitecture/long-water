# Places Wikidata says are demolished, destroyed, closed or moved
import subprocess,json
q='''SELECT DISTINCT ?i WHERE { ?i wdt:P131* wd:Q1397; wdt:P625 ?c. {?i wdt:P576 ?x} UNION {?i wdt:P5816 ?s. VALUES ?s {wd:Q56556915 wd:Q19860854 wd:Q15893266 wd:Q75505084 wd:Q11639308}} UNION {?i wdt:P3999 ?y} }'''
r=subprocess.run(['curl','-s','-m','200','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','-A','Striddent-atlas/0.1 (one-off build)'],capture_output=True)
j=json.loads(r.stdout);g=sorted({b['i']['value'].rsplit('/',1)[1] for b in j['results']['bindings']});json.dump(g,open('gone.json','w'));print('gone',len(g))
