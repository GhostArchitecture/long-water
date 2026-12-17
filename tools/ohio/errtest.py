# Lay a short and a long errand from each test town, through the live walking router, and keep the results.
import json,errands as E
pool=json.load(open('pool_miami.json'));S=json.load(open('starts.json'))
ids=list(E.ROLES);day='2026-12-18';out=[];i=0
for t,(lat,lng,r) in sorted(S.items()):
    for size in('short','long'):
        eid=ids[i%len(ids)];i+=1
        p=E.lay((lat,lng),eid,size,day,pool)
        row={'town':t,'reach':r,'eid':eid,'roles':E.ROLES[eid],'size':size,'plan':p}
        out.append(row)
        print(t,size,eid,'->',('none' if not p else p.get('err') or f"{p['mi']} mi tier{p['tier']} {p['legs'][0]['n']} / {p['legs'][1]['n']} ratios {p['ratio']}"),flush=True)
json.dump(out,open('errtest.json','w'),indent=1)
ok=[x for x in out if x['plan'] and 'mi' in x['plan']]
print('laid',len(ok),'of',len(out),'| exact role fit',sum(x['plan']['fit'] for x in ok),'| none',len(out)-len(ok))
