import json,time,urllib.request,urllib.parse,sys
UA={'User-Agent':'Striddent-build/0.1 (walking game; offline data build)'}
def q(params):
    p={'format':'jsonv2','polygon_geojson':1,'polygon_threshold':0.00005,'limit':3,'countrycodes':'us'}
    p.update(params)
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(p)
    r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
    time.sleep(1.2); return r
Q={
 'woodside':'Woodside Cemetery, Middletown, Ohio',
 'greenwood':'Greenwood Cemetery, Hamilton, Ohio',
 'lebanon':'Lebanon Cemetery, Lebanon, Ohio',
 'woodland':'Woodland Cemetery, Dayton, Ohio',
 'springgrove':'Spring Grove Cemetery, Cincinnati, Ohio',
 'miamisburg':'Miamisburg Mound',
 'mmpark':'Mound Park, Miamisburg, Ohio',
 'sunwatch':'SunWatch Indian Village',
 'fortancient':'Fort Ancient, Oregonia, Ohio',
 'shawnee':'Shawnee Lookout, Ohio',
 'dnc':'Dayton National Cemetery',
 'dexter':'Dexter Chapel, Cincinnati',
 'soldmon':'Soldiers Monument, Dayton National Cemetery',
 'emmanuelg':"Emmanuel's Lutheran Church, Germantown, Ohio",
 'jacobs':"Jacob's Church, Miamisburg",
 'ststephen':'St. Stephen Church, Hamilton, Ohio',
 'emmanuelc':'Emmanuel Catholic Church, Dayton',
}
out={}
for k,s in Q.items():
    try: r=q({'q':s})
    except Exception as e: print(k,'ERR',e); continue
    out[k]=r
    for x in r: 
        g=x.get('geojson',{}); print(k,'|',x['display_name'][:90],'|',x.get('category'),x.get('type'),x['lat'],x['lon'],g.get('type'),x.get('osm_type'),x.get('osm_id'))
json.dump(out,open('nom.json','w'))
