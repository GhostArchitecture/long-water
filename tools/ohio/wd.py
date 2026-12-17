import subprocess,json,sys,time,urllib.parse
Q='''SELECT ?i ?iLabel ?iDescription ?coord ?cls ?clsLabel ?nrhp ?year ?art WHERE {
 ?i wdt:P131* wd:Q1397; wdt:P625 ?coord; wdt:P31 ?cls.
 %s
 OPTIONAL{?i wdt:P649 ?nrhp} OPTIONAL{?i wdt:P571 ?d. BIND(YEAR(?d) AS ?year)}
 OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>}
 SERVICE wikibase:label{bd:serviceParam wikibase:language "en".}}'''
parts={'nrhp':'?i wdt:P649 ?n0.',
 'nature':'VALUES ?cls {wd:Q34038 wd:Q12323 wd:Q124714 wd:Q35509 wd:Q131681 wd:Q2232001 wd:Q1430154 wd:Q570116 wd:Q15324 wd:Q2071256 wd:Q473972 wd:Q46169 wd:Q179049 wd:Q22698}',
 'built':'VALUES ?cls {wd:Q12280 wd:Q1307276 wd:Q105731 wd:Q185113 wd:Q44782 wd:Q12570 wd:Q1068842 wd:Q3240715 wd:Q53060 wd:Q18565 wd:Q2111097 wd:Q12518 wd:Q39614 wd:Q16970 wd:Q55488 wd:Q131596}'}
for k,v in parts.items():
    q=Q%v; t=time.time()
    r=subprocess.run(['curl','-s','-m','280','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','-A','Striddent-atlas/0.1 (one-off build; github.com/GhostArchitecture/long-water)'],capture_output=True)
    try: j=json.loads(r.stdout); n=len(j['results']['bindings']); json.dump(j,open(f'wd_{k}.json','w'))
    except Exception as e: n='fail '+r.stdout[:200].decode(errors='ignore')
    print(k,n,round(time.time()-t),'s',flush=True)
