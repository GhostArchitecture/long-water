import json,html,collections,re
from shapely.geometry import shape
from gen import assign,reach_name
LIM={'covered bridge':60,'bridge':45,'lock':150,'mill':150,'dam':200,'falls':250,'spring':250,'preserve':300,'park':250,'district':150}
S=json.load(open('seal_candidates.json'));C=json.load(open('snap_cache.json'));CAN=json.load(open('canal_reaches.json'))
H={f['properties']['huc8']:f for f in json.load(open('huc4.json'))['features']}
for s in S:
    c=C.get(s['q']);lim=LIM.get(s['kind'],80)
    area=s['kind'] in('dam','preserve','park')   # areas: their point is the middle, so the seal stands at the nearest walkable edge
    s['snap']=c;s['ok']=None if not c else (bool(c.get('at')) and c.get('d',1e9)<=(2000 if area else lim))
    s['edge']=area and c and c.get('d',0)>lim
    if s['ok']:s['walk']=c['at']
G=assign([s for s in S if s['ok'] is not False])
cut=[s for s in S if s['ok'] is False]
by=collections.defaultdict(list)
for s in G:by[s['reach']].append(s)
def mark(h,w=88):
    g=shape(H[h]['geometry']);g=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g;g=g.simplify(.02)
    x0,y0,x1,y1=g.bounds;k=(w-8)/max(x1-x0,(y1-y0)*1.25);pts=' '.join(f'{(x-x0)*k+4:.1f},{(y1-y)*k*1.25+4:.1f}' for x,y in g.exterior.coords)
    return f'<svg width="{w}" height="{w}" viewBox="0 0 {w} {w}" aria-hidden="true"><polygon points="{pts}" fill="none" stroke="#BD95FF" stroke-width="2.2" stroke-linejoin="round"/></svg>'
E=html.escape
LORE=json.load(open('reach_lore.json'))
ET=json.load(open('errtest.json'));EN=json.load(open('errnames.json'))
TIER=['roles fit','one leg eased','one leg eased','both legs eased','any named place']
def errsec():
    ok=[x for x in ET if x['plan'] and 'mi' in x['plan']]
    rows=''
    for x in ET:
        p=x['plan'];e=EN[x['eid']]
        if not p or 'mi' not in p:
            rows+=f'<tr class="dim"><td>{E(x["town"])}</td><td>{E(e["name"])}<br><small>{x["size"]}</small></td><td colspan="2">No errand starts here. {"The router did not answer." if p else "No pair of named places fits."}</td></tr>';continue
        a,c=p['legs'];url='https://map.project-osrm.org/?srv=2&z=15'+''.join(f'&loc={q[0]},{q[1]}' for q in [(json.load(open('starts.json'))[x['town']][:2]),(a['lat'],a['lng']),(c['lat'],c['lng'])])
        rows+=f'<tr><td>{E(x["town"])}</td><td>{E(e["name"])}<br><small>{x["size"]}, <a href="{url}">{p["mi"]} mi</a></small></td><td><b>{E(e["legs"][0])}</b><br>{E(a["n"])}<br><small>{a["role"]}</small></td><td><b>{E(e["legs"][1])}</b><br>{E(c["n"])}<br><small>{c["role"]} · {TIER[p["tier"]]}</small></td></tr>'
    return f'<section><h2>Errands: a test from {len(ET)//2} towns</h2><p>Each errand keeps its written story. Its two outward legs are pinned to real places whose role fits the leg, and the third leg brings you home. Every route below was walked by the router; no leg runs more than 1.6 times its straight line.</p><p class="meta">{len(ok)} of {len(ET)} laid · {sum(x["plan"]["fit"] for x in ok)} with both roles exact · {len(ET)-len(ok)} silent</p><table class="err"><tr><th>From</th><th>Errand</th><th>Leg one</th><th>Leg two</th></tr>{rows}</table></section>'
REL={}
for x in json.load(open('relics.json')):REL.setdefault(x['reach'],[]).append(x)
OPEN={'on':'opens at the place','bank':'road bridge: opens from the bank, within 60 m','edge':'opens at the nearest walkable edge'}
def relics(r):
    l=REL.get(r)
    if not l:return ''
    c=''.join(f'<div class="relic"><h3>{E(x["name"])}</h3><p class="meta">{E(x["place"])} · {OPEN[x["open"]]} · <a href="https://www.openstreetmap.org/?mlat={x["at"][0]}&mlon={x["at"][1]}#map=18/{x["at"][0]}/{x["at"][1]}">walk point</a></p><p><b>On record.</b> {E(x["detail"])} <a href="{x["source"]}">Source</a></p><p class="myth">{E(x["myth"])}</p></div>' for x in l)
    return f'<div class="relics"><p class="meta"><b>Relics of the Reach, {len(l)}</b>, draft for your approval</p>{c}</div>'
def lore(r):
    l=LORE.get(r)
    if not l:return '<p class="none">Reach lore: not yet written.</p>'
    f=''.join(f'<li>{E(t)} <a href="{u}">Source</a></li>' for t,u in l['facts'])
    return f'<div class="lore"><p class="meta"><b>On record</b></p><ul class="facts">{f}</ul><p class="myth">{E(l["myth"])}</p><p class="meta">Reach lore, draft for your approval</p></div>'+relics(r)
def card(s):
    link=s.get('art') or 'https://www.wikidata.org/wiki/'+s['q']
    w=s.get('walk');where=(f'<a href="https://maps.apple.com/?ll={w[0]},{w[1]}&q={E(s["n"])}">walk point</a>, '+(f'its nearest walkable edge' if s.get('edge') else f'{s["snap"]["d"]:.0f} m from the place')) if w else 'reachability pending'
    myth=f'<p class="myth">{E(s["myth"])}</p><p class="meta">Motif {s["motif"]}</p>' if s.get('myth') else f'<p class="none">No myth: {E(s.get("why",""))}.</p>'
    return f'<article><h3>{E(s["n"])}</h3><p class="meta">{E(s["kind"])} · {where}</p><p class="rec"><b>On record.</b> {E(s["record"]) or "—"} <a href="{E(link)}">Source</a></p>{myth}</article>'
PILOT=['05080002','05090202','05080001','05090203','04110002','05040004','05030204']
names={k:v['properties']['name'] for k,v in H.items()}
rows=[];tot=collections.Counter()
for r,l in sorted(by.items(),key=lambda x:-len(x[1])):
    m=sum(1 for s in l if s.get('myth'));o=sum(1 for s in l if s['own']);p=sum(1 for s in l if s['ok'] is None)
    tot['seals']+=len(l);tot['myth']+=m;tot['pending']+=p
    rows.append(f'<tr><td>{E(re.sub(", Indiana, Ohio","",names[r]))}</td><td>{len(l)}</td><td>{m}</td><td>{len(l)-m}</td><td>{E(", ".join(k.replace(' and ',' & ').replace(' Canal','') for k in CAN.get(r,{})))}</td></tr>')
tot['cut']=len(cut)
sec=[errsec()]
for r in PILOT:
    l=sorted(by.get(r,[]),key=lambda s:(-(s.get('myth') is not None),-s['score']))
    can=CAN.get(r,{});ct=' '.join(f'<p class="meta">{E(k)}: {E(", ".join(v["towns"]))}. {"Sourced." if v["source"] else "Route not yet verified."}</p>' for k,v in can.items())
    sec.append(f'<section><div class="reach">{mark(r)}<div><h2>{E(reach_name(names[r]))}</h2><p class="meta">{len(l)} seals, {sum(1 for s in l if s.get("myth"))} with myth</p>{ct}{lore(r)}</div></div>{"".join(card(s) for s in l if s.get("myth"))}<details><summary class="meta">{sum(1 for s in l if not s.get("myth"))} seals with a record only</summary><ul class="meta">{"".join(f'<li>{E(s["n"])} ({E(s["kind"])}){" · own ground" if s["own"] else ""}</li>' for s in l if not s.get("myth"))}</ul></details></section>')
cutl=''.join(f'<li>{E(s["n"])} ({E(s["kind"])}): nearest walkable way {s["snap"].get("d","?")} m away</li>' for s in sorted(cut,key=lambda s:s['reach'] or '')[:80])
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Striddent seals, review sheet</title>
<style>:root{{color-scheme:dark}}body{{background:#16151C;color:#ECE3D0;font:17px/1.55 Georgia,"Iowan Old Style",serif;margin:0;padding:28px 18px 80px;max-width:760px;margin:auto}}
h1{{font-size:34px;line-height:1.1;margin:0 0 6px}}h2{{font-size:24px;margin:0}}h3{{font-size:19px;margin:0 0 2px}}a{{color:#BD95FF}}
.meta{{color:#ECE3D0B3;font:14px/1.45 -apple-system,system-ui,sans-serif;margin:2px 0}}.rec{{font:15px/1.5 -apple-system,system-ui,sans-serif;color:#ECE3D0D9}}
.myth{{border-left:3px solid #BD95FF;padding-left:12px;margin:10px 0 2px}}.none{{color:#ECE3D099;font:italic 15px/1.45 Georgia,serif}}
article{{border-top:1px solid #ECE3D022;padding:16px 0}}section{{margin-top:46px}}.reach{{display:flex;gap:16px;align-items:center;margin-bottom:8px}}
table{{border-collapse:collapse;width:100%;font:14px/1.4 -apple-system,system-ui,sans-serif}}td,th{{border-bottom:1px solid #ECE3D022;padding:6px 4px;text-align:left}}td:nth-child(n+2):not(:last-child),th:nth-child(n+2):not(:last-child){{text-align:right}}
.lede{{font-size:18px}}details{{margin-top:40px}}.facts{{padding-left:1.1em;margin:.3em 0 .8em}}.facts li{{margin:.35em 0;font-size:.95em}}.lore{{margin-top:.6em}}table.err td,table.err th{{vertical-align:top;font-size:.9em;text-align:left}}table.err small{{opacity:.7}}tr.dim td{{opacity:.55}}.relics{{margin:1.4em 0 .4em;padding-top:.8em;border-top:1px solid #3a3550}}.relic h3{{margin:.9em 0 .1em;font-size:1.05em}}</style>
<h1>Seals of Ohio: review sheet</h1>
<p class="meta">Draft generated 17 December 2026. Not in the game yet.</p>
<p class="lede">Every seal below is a real, documented place that can be walked to. The record comes from Wikidata. The myth is a hand-written motif bound to the place, used at most once in each Reach. Where no motif fits, the seal shows its record and nothing more.</p>
<p>Tell me which myths cross the line, by motif number or by place. A rejected motif comes out everywhere.</p>
<table><tr><th>Statewide</th><th>Seals</th><th>With myth</th><th>Record only</th><th>Canal</th></tr><tr><td><b>Ohio</b></td><td><b>{tot["seals"]}</b></td><td><b>{tot["myth"]}</b></td><td><b>{tot["seals"]-tot["myth"]}</b></td><td></td></tr>{"".join(rows)}</table>
<p class="meta">{tot["cut"]} more places were dropped because no walkable way reaches them, such as a bridge with no walkway. The list is at the end.</p>
{"".join(sec)}
<details><summary>Dropped as unreachable on foot ({tot["cut"]})</summary><ul class="meta">{cutl}</ul></details>
<p class="meta">Places and records: Wikidata (CC0). Reaches: USGS Watershed Boundary Dataset. Walking network: OpenStreetMap contributors, through the FOSSGIS router.</p></html>'''
open('review.html','w').write(page);print(dict(tot),'pilot cards',sum(len(by.get(r,[])) for r in PILOT))
