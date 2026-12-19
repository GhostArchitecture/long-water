# The review page for the lore samples: Reaches, parks, relics, Court errands, the Waters and two deepened pilgrimages
import json,sys,html,random,collections
sys.path.insert(0,'/home/claude/long-water/tools/lore')
from court_errands import E
from waters import W
d=json.load(open('/home/claude/lore_all.json'))
e=html.escape
random.seed(5)
R=[(k,v) for k,v in d['reaches'].items() if v['myth'] and v['motif']!='hand']
by=collections.defaultdict(list)
for k,v in R:by[k[:2]].append((k,v))
want=['03020201','05080002']   # on your road: the Haw, and the Lower Great Miami
pick=[(k,d['reaches'][k]) for k in want if k in d['reaches'] and d['reaches'][k]['myth']]
for h in ['01','02','04','07','10','12','14','17']:
    if by[h]:pick.append(random.choice(by[h]))
P=random.sample(sorted(d['parks'].values(),key=lambda v:v['n']),10)
K=random.sample(sorted(d['relics'].values(),key=lambda v:v['id']),8)
COURT={'water':'Court of Water','masks':'Court of Masks','air':'Court of Air','razor':'the Razor'}
Q={(1,1):'Water',(1,-1):'Masks',(-1,-1):'Air',(-1,1):'Razor'}
PG=[('SunWatch Indian Village','Record only. No Order myth, no reward beyond the walk.',[
 ("Archaeologists know it as the Incinerator Site, 33-MY-57. Two amateurs, John Allman and Charles Smith, first reported finds there in the 1960s.","https://boonshoft.org/?p=457"),
 ("Professional digging began in 1971 as a salvage effort when the city planned a sewage plant. What turned up was a stockaded village, and the plant’s plans were changed to spare it.","https://en.wikipedia.org/wiki/SunWatch_Indian_Village"),
 ("The village was lived in for about twenty years, by perhaps 250 people who farmed and hunted beside the Great Miami.","https://en.wikipedia.org/wiki/SunWatch_Indian_Village"),
 ("Fragile things survived in its soil: fish scales, crayfish pincers, scraps of turkey eggshell and unburned wood.","https://EXARC.net/venues/sunwatch-indian-village-us"),
 ("After seventeen years of excavation it opened to the public in July 1988. Its houses stand again in their original postholes.","https://boonshoft.org/?p=457"),
 ("Its Landmark nomination records burials among the site’s uses, one reason to keep to the paths.","https://npgallery.nps.gov/GetAsset/f62ccc40-bf3b-4188-a26a-b9d73a323692"),
 ("The people who built it left no record of their own name for it. Some scholars count the Shawnee among the Fort Ancient people’s descendants, a link not everyone accepts. The Shawnee Tribe writes about its ancestral Ohio Valley in its own publications.","https://shawnee-nsn.gov/news/weemeyakwe-scioto-river/")]),
('Dayton National Cemetery','Record only. No Order myth, no reward beyond the walk.',[
 ("Congress created the National Asylum for Disabled Volunteer Soldiers in March 1865, after a campaign that Delphine Baker helped lead.","https://department.va.gov/history/?p=113197"),
 ("Dayton’s Central Branch opened in 1867 as one of the system’s first three branches, laid out like a village rather than a ward.","https://www.nps.gov/nr/travel/national_cemeteries/ohio/Dayton_National_Cemetery.html"),
 ("The first burial, that September, was a corporal of the 104th Pennsylvania Infantry.","https://www.nps.gov/nr/travel/national_cemeteries/ohio/Dayton_National_Cemetery.html"),
 ("Veterans who served as early as the Revolutionary War lie here, and so do the first United States Colored Troops admitted to a National Home branch.","https://www.nps.gov/places/central-branch-dayton-ohio.htm"),
 ("A tunnel about 300 feet long once ran from the Home to the edge of the cemetery.","https://department.va.gov/history/object-40-daytons-tunnel/"),
 ("Emma Miller, a nurse, came with the first veterans moved from Columbus and kept nursing them here.","https://webarchive.library.unt.edu/eot2008/20090114070346/http:/www.dayton.va.gov/cemetery.asp")])]
src=lambda u:f'<a href="{e(u)}" target="_blank" rel="noopener">source</a>' if u else ''
out=[]
out.append(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Long Water: lore samples for review</title>
<style>:root{{color-scheme:dark}}body{{margin:0;background:#07191E;color:#F0E9D8;font:17px/1.55 Georgia,"Iowan Old Style",serif}}main{{max-width:720px;margin:auto;padding:28px 18px 80px}}
h1{{font-size:34px;margin:0 0 6px;letter-spacing:.01em}}h2{{font-size:26px;margin:44px 0 6px;border-top:1px solid #28464C;padding-top:22px}}h3{{font-size:19px;margin:22px 0 4px}}
.dim{{color:#B5BDB4;font-size:15px}}.myth{{font-style:italic;margin:6px 0}}.rec{{margin:4px 0 0 0;padding-left:14px;border-left:2px solid #28464C;font-size:15px;color:#D9D3C3}}
.rec li{{margin:3px 0}}a{{color:#8FC6EF}}.tag{{display:inline-block;font:600 12px/1 system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#07191E;background:#D4AF37;border-radius:3px;padding:4px 6px;margin-right:6px}}
.card{{background:#0D262C;border:1px solid #28464C;border-radius:6px;padding:12px 14px;margin:12px 0}}ol.legs{{padding-left:20px}}.opt{{margin:6px 0}}.g{{color:#F0714A}}table{{border-collapse:collapse;width:100%;font-size:15px}}td{{border-top:1px solid #28464C;padding:6px 4px;vertical-align:top}}</style></head><body><main>
<h1>Lore samples for review</h1><p class="dim">Samples of each set, drafted for approval before the rest is written. Myth is marked apart from record: <span class="tag">Myth</span> is the Order’s story, <span class="tag" style="background:#B5BDB4">Record</span> is sourced fact.</p>
<div class="card"><b>What the full sets come to</b><table>
<tr><td>Reaches with a myth</td><td>{sum(1 for v in d['reaches'].values() if v['myth']):,} of {len(d['reaches']):,}. The rest have no fitting place on record, or lie in Alaska, Hawaii or the Caribbean (record only). Every Reach gets its record lines.</td></tr>
<tr><td>Parks with their own line</td><td>{len(d['parks']):,} of 4,312. The rest keep the shared line until a Round there has a clear name.</td></tr>
<tr><td>New relics</td><td>{len(d['relics']):,}, one per Reach that holds a dated working place: a mill, lock, dam, bridge, station, lighthouse, tower, falls or spring.</td></tr>
<tr><td>Court errands</td><td>8 drafted here, two per Court. 48 planned, twelve per Court.</td></tr>
<tr><td>Water chapters</td><td>All 18, plus 3 held.</td></tr></table>
<p class="dim">Reach and park lines come from small libraries of motifs ({len(__import__('reach_motifs').RM)} for Reaches, {len(__import__('park_motifs').PKM)} for parks, 17 relic objects), each bound to a real place and never repeated within a subregion. Across the country they do repeat: a motif is used about sixty times, a relic object up to ninety.</p></div>''')
out.append('<h2>Reaches</h2><p class="dim">A myth bound to one real place in the Reach, then the record. The first two are on your road.</p>')
for k,v in pick:
    out.append(f'<div class="card"><h3>{e(v["name"])}</h3><p class="myth"><span class="tag">Myth</span>{e(v["myth"])}</p><ul class="rec">'+''.join(f'<li>{e(t)} {src(u)}</li>' for t,u in v['facts'])+'</ul></div>')
out.append('<h2>Parks</h2><p class="dim">One line for each ground with Rounds, bound to a real loop in it and its length.</p>')
for v in P:out.append(f'<div class="card"><h3>{e(v["n"])}</h3><p class="dim">{e(v["reach"])}. Bound to {e(v["round"])}, {v["mi"]:.1f} mi</p><p class="myth"><span class="tag">Myth</span>{e(v["line"])}</p></div>')
out.append('<h2>Relics</h2><p class="dim">An object the Order keeps from a dated working place. The relic stands where its seal stood, and replaces it.</p>')
for v in K:out.append(f'<div class="card"><h3>{e(v["name"])}</h3><p class="dim">At {e(v["place"])}</p><p class="myth"><span class="tag">Myth</span>{e(v["myth"])}</p><ul class="rec"><li>{e(v["fact"] or "")} {src(v["src"])}</li></ul></div>')
out.append('<h2>Court errands</h2><p class="dim">Written once and laid anywhere at the kind of place their Court keeps. Each verdict offers the Court’s own way, its rival’s, and the Glut’s.</p>')
for x in E:
    opts=''.join(f'<div class="opt"><b>{e(o["t"])}</b> <span class="{"g" if o.get("g") else "dim"}">({"the Glut" if o.get("g") else Q[(o["h"],o["a"])]})</span><br><span class="dim">{e(o["r"])}</span></div>' for o in x['verd']['o'])
    out.append(f'<div class="card"><h3>{e(x["name"])}</h3><p class="dim">{COURT[x["court"]]}, laid at {e(x["at"])}</p><p>{e(x["open"])}</p><ol class="legs">'+''.join(f'<li><b>{e(a)}.</b> {e(b)}</li>' for a,b in x['legs'])+f'</ol><p><b>{e(x["ask"])}</b> {" · ".join(("<u>"+e(o)+"</u>") if i==x["ans"] else e(o) for i,o in enumerate(x["opts"]))}</p><p class="dim">Right: {e(x["right"])}<br>Wrong: {e(x["wrong"])}</p><p><b>Verdict.</b> {e(x["verd"]["q"])}</p>{opts}</div>')
out.append('<h2>The Waters</h2><p class="dim">Each chapter grown from the seed approved in the narrative spine. Its record line stays as sourced there.</p>')
for n,name,reg,ch in W:
    out.append(f'<div class="card"><h3>{n}. {e(name)}</h3><p class="dim">{e(reg)}</p>'+(f'<p class="myth"><span class="tag">Myth</span>{e(ch)}</p>' if ch else '<p class="dim">Held: record only, no Order myth, until written with the communities whose waters these are.</p>')+'</div>')
out.append('<h2>Pilgrimages</h2><p class="dim">Record only, as your rule says. Two samples of the deeper history; the existing lines stay, these are added.</p>')
for n,note,L in PG:out.append(f'<div class="card"><h3>{e(n)}</h3><p class="dim">{e(note)}</p><ul class="rec">'+''.join(f'<li>{e(t)} {src(u)}</li>' for t,u in L)+'</ul></div>')
out.append('</main></body></html>')
import os;os.makedirs('/home/claude/review',exist_ok=True);open('/home/claude/review/index.html','w').write(''.join(out));print('written',sum(len(x) for x in out))
