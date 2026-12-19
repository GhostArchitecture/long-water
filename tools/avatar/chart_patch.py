# The chart keeps its own colors in every Dye: obsidian ground, vellum ink, slate water, gold kept for your own way.
# The Dye Works now skins the menus only. Zoomed out the chart thins: minor seals wait for zoom 9.5, town names win
# over glyphs, roads come in by rank. Rhumb lines run from a rose that turns with the map; an astrolabe ring turns as
# you pan; the neatline gains corner pieces and the edges darken like smoke.
import sys,re
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# ---- the palette
sub("let CH=chPal(0),chN=-1;","""/* The chart's own colors, the same whatever the Dye: Gilded Obsidian & Vellum. Gold is kept for your own way: you, your bearing, the route */
const MP={obs:'#141518',land:'#1E1C1B',body:'#272421',vellum:'#D8CCAF',ink:'#CDBF9F',ash:'#8C7D6B',dim:'#6B6152',slate:'#4A534E',river:'#64798A',rivname:'#94A6B4',pool:'#16191D',olive:'#59624E',gold:'#D4AF37',brass:'#A08C5B',crimson:'#7A1C1C'};
const MAPCH={ink:MP.ink,sepia:MP.ash,paper:MP.land,water:MP.river,wood:MP.olive,pool:MP.pool,shadow:'#060607',light:MP.slate,accent:'#2B2826'};
const MLINE={route:MP.gold,trail:MP.brass,court:MP.ash,'water-l':MP.brass,'rings-l':MP.brass,'ring-l':MP.gold};
let CH=MAPCH,chN=-1;""")
a=s.index("function chartStyle(P){");b=s.index("function chartTint(")
s=s[:a]+r"""function chartStyle(P){const INK=MP.ink,ASH=MP.ash,LAND=MP.land,RIV=MP.river,HALO=MP.obs;const cls=c=>['in',['get','class'],['literal',c]],Z=(...a)=>['interpolate',['linear'],['zoom'],...a];return{version:8,glyphs:chGlyphs(),
 sources:{omt:{type:'vector',url:'https://tiles.openfreemap.org/planet'},dem:{type:'raster-dem',tiles:['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],tileSize:256,encoding:'terrarium',maxzoom:14,attribution:'Elevation: Terrain Tiles (Mapzen, on AWS)'},reaches:{type:'geojson',data:chEmpty()},rlab:{type:'geojson',data:chEmpty()}},
 layers:[
  {id:'paper',type:'background',paint:{'background-color':LAND}},
  {id:'hills',type:'hillshade',source:'dem',paint:{'hillshade-shadow-color':'#060607','hillshade-highlight-color':MP.slate,'hillshade-accent-color':'#2B2826','hillshade-exaggeration':Z(6,.62,12,.42,15,.2)}},
  {id:'wood',type:'fill',source:'omt','source-layer':'landcover',minzoom:9,filter:['==',['get','class'],'wood'],paint:{'fill-pattern':'tree','fill-opacity':Z(9,.25,15,.3)}},
  {id:'park',type:'fill',source:'omt','source-layer':'park',paint:{'fill-color':MP.olive,'fill-opacity':.08}},
  {id:'water',type:'fill',source:'omt','source-layer':'water',paint:{'fill-color':MP.pool}},
  {id:'bank',type:'line',source:'omt','source-layer':'water',paint:{'line-color':RIV,'line-width':Z(6,.5,14,1.1),'line-opacity':.9}},
  ...[[4,.42,.7,9.5],[8,.2,.55,11]].map(([o,a,w,z],i)=>({id:'shore'+i,type:'line',source:'omt','source-layer':'water',minzoom:z,filter:['==',['get','class'],'lake'],paint:{'line-color':RIV,'line-width':w,'line-opacity':Z(z,0,z+.6,a),'line-offset':o}})),
  {id:'river',type:'line',source:'omt','source-layer':'waterway',filter:cls(['river','canal']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':RIV,'line-width':Z(6,1,9,1.5,12,2.1,16,3.2)}},
  {id:'stream',type:'line',source:'omt','source-layer':'waterway',minzoom:11,filter:['==',['get','class'],'stream'],paint:{'line-color':RIV,'line-width':.7,'line-opacity':.75}},
  {id:'bld',type:'fill',source:'omt','source-layer':'building',minzoom:14.5,paint:{'fill-color':ASH,'fill-opacity':.12}},
  {id:'path',type:'line',source:'omt','source-layer':'transportation',minzoom:13,filter:cls(['path','track']),paint:{'line-color':INK,'line-width':.8,'line-dasharray':[2,2],'line-opacity':.45}},
  {id:'street',type:'line',source:'omt','source-layer':'transportation',minzoom:12.5,filter:cls(['minor','service','tertiary']),paint:{'line-color':ASH,'line-width':Z(13,.6,17,2.4),'line-opacity':Z(12.5,0,13.5,.6)}},
  {id:'road2',type:'line',source:'omt','source-layer':'transportation',minzoom:9,filter:cls(['secondary']),paint:{'line-color':ASH,'line-width':Z(9,.5,12,1,16,2.8),'line-opacity':Z(9,0,10,.4,14,.7)}},
  {id:'road',type:'line',source:'omt','source-layer':'transportation',filter:cls(['primary','trunk','motorway']),paint:{'line-color':ASH,'line-width':Z(6,.55,9,.8,12,1.3,16,3.2),'line-opacity':Z(6,.38,10,.5,13,.72)}},
  {id:'rail',type:'line',source:'omt','source-layer':'transportation',minzoom:11,filter:['==',['get','class'],'rail'],paint:{'line-color':ASH,'line-width':.6,'line-opacity':.3,'line-dasharray':[1,2.5]}},
  {id:'reach-line',type:'line',source:'reaches',layout:{'line-cap':'round'},paint:{'line-color':MP.dim,'line-width':Z(7,1.1,13,1.6),'line-dasharray':[.5,2.6],'line-opacity':Z(7,.75,14,.35)}},
  {id:'reach-name',type:'symbol',source:'rlab',maxzoom:11.5,layout:{'text-field':['get','n'],'text-font':['IM Fell English SC'],'text-size':Z(7,11,10,15),'text-letter-spacing':.35,'text-max-width':7,'text-line-height':1.3,'text-padding':6},paint:{'text-color':MP.ash,'text-halo-color':HALO,'text-halo-width':1.2,'text-opacity':Z(7,.85,11,.55)}},
  {id:'river-name',type:'symbol',source:'omt','source-layer':'waterway',minzoom:9.5,filter:['==',['get','class'],'river'],layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':['IM Fell English Italic'],'text-size':Z(9.5,12,14,15.5),'text-letter-spacing':.12,'symbol-spacing':420},paint:{'text-color':MP.rivname,'text-halo-color':HALO,'text-halo-width':1.6}},
  {id:'lake-name',type:'symbol',source:'omt','source-layer':'water_name',minzoom:10,layout:{'text-field':['get','name'],'text-font':['IM Fell English Italic'],'text-size':13.5,'text-letter-spacing':.15},paint:{'text-color':MP.rivname,'text-halo-color':HALO,'text-halo-width':1.4}},
  {id:'street-name',type:'symbol',source:'omt','source-layer':'transportation_name',minzoom:15,layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':['IM Fell English'],'text-size':13},paint:{'text-color':INK,'text-halo-color':HALO,'text-halo-width':1.8}},
  {id:'town-dot',type:'circle',source:'omt','source-layer':'place',maxzoom:12,filter:cls(['city','town']),paint:{'circle-radius':Z(6,['match',['get','class'],'city',3,2.2],11,['match',['get','class'],'city',4.2,3]),'circle-color':LAND,'circle-stroke-color':MP.vellum,'circle-stroke-width':1.3}},
  {id:'village',type:'symbol',source:'omt','source-layer':'place',minzoom:10.5,maxzoom:14.5,filter:cls(['village','suburb','neighbourhood']),layout:{'text-field':['get','name'],'text-font':['IM Fell English SC'],'text-size':Z(10.5,12,14,14),'text-letter-spacing':.1,'text-max-width':8,'text-padding':4},paint:{'text-color':MP.ink,'text-halo-color':HALO,'text-halo-width':1.7,'text-opacity':.9}},
  {id:'town',type:'symbol',source:'omt','source-layer':'place',maxzoom:14,filter:cls(['city','town']),layout:{'text-field':['get','name'],'text-font':['IM Fell English SC'],'text-size':Z(6,['match',['get','class'],'city',15,12.5],11,['match',['get','class'],'city',19,15]),'text-letter-spacing':.12,'text-variable-anchor':['left','right','top','bottom'],'text-radial-offset':.7,'text-padding':5,'symbol-sort-key':['match',['get','class'],'city',0,1]},paint:{'text-color':MP.vellum,'text-halo-color':HALO,'text-halo-width':2,'text-halo-blur':.4}}]}}
"""+s[b:]
sub("function chartTint(n){if(Math.abs(n-chN)<.02&&chN>=0)return;chN=n;CH=chPal(n);","function chartTint(){if(chN===1)return;chN=1;CH=MAPCH;")
# ---- glyphs: on the chart an open glyph is dark with vellum ink, a lit one brass, your bearing gold. Over the camera it stays parchment
sub("function glyphOn(g,k,o,x,y,size,state){const P=gParts(k,o);if(!P)return false;const lit=state==='lit'||state==='on',body=lit?C.flame:CH_DAY.paper,line=lit?C.deep:CH_DAY.ink,sc=size/48;",
    "function glyphOn(g,k,o,x,y,size,state,chart){const P=gParts(k,o);if(!P)return false;const lit=state==='lit'||state==='on',body=state==='on'?MP.gold:lit?MP.brass:chart?MP.body:CH_DAY.paper,line=lit?MP.obs:chart?MP.vellum:CH_DAY.ink,sc=size/48;")
sub("if(state==='on'){g.setLineDash([3,2.5]);g.strokeStyle=C.flame;","if(state==='on'){g.setLineDash([3,2.5]);g.strokeStyle=MP.gold;")
sub("{const p=path(q);g.strokeStyle=C.deep;g.globalAlpha=.55;","{const p=path(q);g.strokeStyle=MP.obs;g.globalAlpha=.55;")
sub("if(!glyphOn(g,k,o||{},24,24,40,st))return null;","if(!glyphOn(g,k,o||{},24,24,40,st,1))return null;")
sub("h.shadowColor=CH_DAY.paper;","h.shadowColor=MP.obs;")
# ---- far glyphs in three layers: the major marks at every zoom, the Reach's own seals from 9.5, your near ones only while wide
a=s.index("map.addLayer({id:'far',type:'symbol',source:'far',filter:['==',['get','near'],0],...GL});");b=s.index("\n",a)
s=s[:a]+"""map.addLayer({id:'far',type:'symbol',source:'far',filter:['all',['==',['get','near'],0],['==',['get','minor'],0]],...GL});map.addLayer({id:'farm',type:'symbol',source:'far',minzoom:9.5,filter:['all',['==',['get','near'],0],['==',['get','minor'],1]],...GL,paint:{'icon-opacity':['interpolate',['linear'],['zoom'],9.5,0,10.2,['case',['==',['get','u'],1],.45,.85]]}});map.addLayer({id:'farn',type:'symbol',source:'far',maxzoom:12,filter:['==',['get','near'],1],...GL,layout:{...GL.layout,'icon-allow-overlap':true}});for(const l of['town-dot','village','town'])if(map.getLayer(l))map.moveLayer(l);"""+s[b:]
sub("for(const L of['far','farn'])map.on('click',L,","for(const L of['far','farm','farn'])map.on('click',L,")
sub("'icon-padding':1,'symbol-sort-key':['get','k']}","'icon-padding':2,'symbol-sort-key':['get','k']}")
sub("f.push({type:'Feature',properties:{n:s.name,s:s.sub||COURTS[s.court]||'',lit:l?1:0,u,ic,near:want[s.id]?1:0,k:u?2:l?1:0}","f.push({type:'Feature',properties:{n:s.name,s:s.sub||COURTS[s.court]||'',lit:l?1:0,u,ic,near:want[s.id]?1:0,minor:k==='rseal'||k==='rrec'?1:0,k:u?2:l?1:0}")
# ---- the lines of the way: gold for your route and the Round you walk, brass for what you have walked
sub("paint:{'line-color':id==='casing'?C.deep:C.flame,","paint:{'line-color':id==='casing'?MP.obs:MLINE[id],")
sub("for(const l of['route','trail','court',...(netOn?['water-l','rings-l','ring-l']:[])])map.setPaintProperty(l,'line-color',C.flame);","for(const l of['route','trail','court',...(netOn?['water-l','rings-l','ring-l']:[])])map.setPaintProperty(l,'line-color',MLINE[l]);")
sub("map.setPaintProperty('casing','line-color',C.deep)}return dk}","map.setPaintProperty('casing','line-color',MP.obs)}return dk}")
sub("paint:{'fill-color':C.flame,'fill-opacity':.1}},'casing')","paint:{'fill-color':MP.brass,'fill-opacity':.08}},'casing')")
a=s.index("function netPaint(");b=s.index("groundIcons();map.addLayer({id:'grounds-l'",a);seg=s[a:b]
seg=seg.replace("{id:'water-l',type:'line',source:'water',maxzoom:11,layout:{'line-cap':'round'},paint:{'line-color':C.flame,","{id:'water-l',type:'line',source:'water',maxzoom:11,layout:{'line-cap':'round'},paint:{'line-dasharray':[1,2.4],'line-color':MP.brass,")
seg=seg.replace("6,['case',['==',['get','on'],1],.8,.22],10.5,['case',['==',['get','on'],1],.95,.45]","6,['case',['==',['get','on'],1],.7,.16],10.5,['case',['==',['get','on'],1],.9,.38]")
seg=seg.replace("{id:'rings-l',type:'line',source:'rings',minzoom:10,layout:{'line-join':'round'},paint:{'line-color':C.flame,","{id:'rings-l',type:'line',source:'rings',minzoom:10,layout:{'line-join':'round'},paint:{'line-color':MP.brass,")
seg=seg.replace("{id:'ring-l',type:'line',source:'ring',layout:{'line-join':'round'},paint:{'line-color':C.flame,","{id:'ring-l',type:'line',source:'ring',layout:{'line-join':'round'},paint:{'line-color':MP.gold,")
assert 'C.flame' not in seg.split("map.addLayer")[1:][0] if False else seg.count('MP.')>=3,seg[:200]
s=s[:a]+seg+s[b:]
a=s.index("function groundIcons(");b=s.index("\n",s.index("set('g-nation-on'",a))
seg=s[a:b].replace("C.deep","MP.obs").replace("set('g-metro',mk(C.flame,tree));set('g-state',mk(C.relic,shield));set('g-nation',mk(C.bone,star));set('g-metro-on',mk(C.pos,tree));set('g-state-on',mk(C.pos,shield));set('g-nation-on',mk(C.pos,star))",
 "set('g-metro',mk(MP.olive,tree));set('g-state',mk(MP.ash,shield));set('g-nation',mk(MP.vellum,star));set('g-metro-on',mk(MP.brass,tree));set('g-state-on',mk(MP.brass,shield));set('g-nation-on',mk(MP.brass,star))").replace("lum(C.bone)>.5?MP.obs:C.bone","MP.obs")
assert 'C.' not in seg.replace('MP.',''),seg
s=s[:a]+seg+s[b:]
# ---- the Dye Works skins the menus; the chart has no setting there now
sub(" <h3>Streets</h3><div class=\"two\">${pick('map','sun','By the hour',L.map==='sun')}${pick('map','light','Light',L.map==='light')}${pick('map','dark','Dark',L.map==='dark')}</div>\n","")
# ---- rhumb lines, an astrolabe ring, corner pieces, smoke at the edges
RH=''.join(f'<path class="rh{1 if i%4==0 else 2 if i%2==0 else 3}" d="M0 0L{2600*__import__("math").sin(i*3.14159265/16):.0f} {-2600*__import__("math").cos(i*3.14159265/16):.0f}"/>' for i in range(32))
CORNER='<svg class="cor" viewBox="0 0 40 40" aria-hidden="true"><path d="M2 38V14Q2 2 14 2H38" fill="none"/><path d="M8 38V18Q8 8 18 8H38" fill="none" stroke-dasharray="1 2.4"/><path d="M14 14l5-5 5 5-5 5z"/><circle cx="14" cy="30" r="1.6"/><circle cx="30" cy="14" r="1.6"/></svg>'
sub('<div id="frame" hidden aria-hidden="true"><div class="rule"></div>','<div id="frame" hidden aria-hidden="true"><svg class="rhumb" aria-hidden="true"><g id="rhg">'+RH+'</g></svg><div class="rule"></div>'+''.join(CORNER.replace('class="cor"',f'class="cor c{i}"') for i in range(4)))
sub('<svg class="rose" viewBox="-50 -50 100 100"><g class="o" stroke-width="1"><circle r="30"/><circle r="26" stroke-dasharray="1 2.2"/></g>',
    '<svg class="rose" viewBox="-50 -50 100 100"><g id="astro" class="o" stroke-width=".7"><circle r="34"/>'+''.join(f'<path d="M0 -{34 if i%3 else 38}V-31" transform="rotate({i*10})"/>' for i in range(36))+'<path class="k" d="M0-38l2.2 3.4h-4.4z"/></g><g id="rosey"><g class="o" stroke-width="1"><circle r="30"/><circle r="26" stroke-dasharray="1 2.2"/></g>')
sub('<text class="k" y="-48" text-anchor="middle" font-size="11" stroke="none">N</text></svg></div>','<text class="k" y="-41" text-anchor="middle" font-size="9" stroke="none">N</text></g></svg></div>')
sub("function chartFrame(){if(!mapOK)return;const z=map.getZoom(),f=$('frame');","""function roseTurn(){if(!mapOK)return;const b=map.getBearing(),c=map.getCenter();$('rosey').setAttribute('transform',`rotate(${(-b).toFixed(1)})`);{const r=$('frame').querySelector('.rose').getBoundingClientRect();if(r.width)$('rhg').setAttribute('transform',`translate(${(r.left+r.width/2).toFixed(1)} ${(r.top+r.height/2).toFixed(1)}) rotate(${(-b).toFixed(1)})`)}$('astro').setAttribute('transform',`rotate(${((c.lng*40+c.lat*25)%360).toFixed(1)})`)}
function chartFrame(){if(!mapOK)return;roseTurn();const z=map.getZoom(),f=$('frame');""")
sub("chartReaches();chartFrame();map.on('zoom',chartFrame);","chartReaches();chartFrame();map.on('zoom',chartFrame);map.on('move',()=>{if(!$('frame').hidden)roseTurn()});")
CSS="""
/* ---------- The chart's own colors: Gilded Obsidian & Vellum, the same in every Dye ---------- */
:root{--cpaper:#1E1C1B;--cink:#CDBF9F;--m-obs:#141518;--m-body:#272421;--m-vel:#D8CCAF;--m-gold:#D4AF37;--m-brass:#A08C5B;--m-ash:#8C7D6B}
.mk svg.glyph,.mk.relic svg.glyph{filter:drop-shadow(0 0 1.2px var(--m-obs)) drop-shadow(0 0 1.2px var(--m-obs))}
.mk svg.glyph .gf,.kg svg.glyph .gf{fill:var(--m-body);stroke:var(--m-vel)}
.mk svg.glyph .go,.kg svg.glyph .go{stroke:var(--m-vel)}
.mk svg.glyph .gi,.kg svg.glyph .gi{fill:var(--m-vel);stroke:var(--m-vel)}
.mk svg.glyph .gk,.kg svg.glyph .gk,.mk svg.glyph .gt,.kg svg.glyph .gt{fill:var(--m-vel)}
.mk.lit svg.glyph .gf,.kg.lit svg.glyph .gf{fill:var(--m-brass);stroke:var(--m-obs)}
.mk.on svg.glyph .gf,.kg.on svg.glyph .gf{fill:var(--m-gold);stroke:var(--m-obs)}
.mk.lit svg.glyph .go,.mk.on svg.glyph .go,.kg.lit svg.glyph .go,.kg.on svg.glyph .go{stroke:var(--m-obs)}
.mk.lit svg.glyph .gi,.mk.on svg.glyph .gi,.kg.lit svg.glyph .gi,.kg.on svg.glyph .gi{fill:var(--m-obs);stroke:var(--m-obs)}
.mk.lit svg.glyph .gk,.mk.on svg.glyph .gk,.kg.lit svg.glyph .gk,.kg.on svg.glyph .gk,.mk.lit svg.glyph .gt,.mk.on svg.glyph .gt,.kg.lit svg.glyph .gt,.kg.on svg.glyph .gt{fill:var(--m-obs)}
.mk.on svg.glyph{filter:drop-shadow(0 0 1.5px var(--m-obs)) drop-shadow(0 0 5px rgba(212,175,55,.65))}
.mk.on{position:relative}
.mk.on::after{content:"";position:absolute;left:50%;top:50%;width:calc(var(--gpx,30px) * 1.5);height:calc(var(--gpx,30px) * 1.5);margin:calc(var(--gpx,30px) * -.75) 0 0 calc(var(--gpx,30px) * -.75);border:2px solid var(--m-gold);border-radius:50%;pointer-events:none;animation:goldring 2.2s ease-out infinite}
@keyframes goldring{0%{transform:scale(.7);opacity:.85}100%{transform:scale(1.6);opacity:0}}
.me{background:var(--m-gold);border-color:var(--m-obs)}
.me::before{border-bottom-color:var(--m-gold);filter:drop-shadow(0 0 1px var(--m-obs)) drop-shadow(0 0 1px var(--m-obs)) drop-shadow(0 0 1px var(--m-obs))}
#frame .rule{border-color:var(--m-vel);outline-color:color-mix(in srgb,var(--m-vel) 55%,transparent)}
#frame::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 78% 68% at 50% 46%,transparent 58%,rgba(8,8,10,.5) 86%,rgba(8,8,10,.78) 100%)}
#frame .rhumb{position:absolute;inset:0;width:100%;height:100%}
#frame .rhumb path{fill:none;stroke:var(--m-ash);stroke-width:.6}
#frame .rhumb .rh1{opacity:.26;stroke-width:.8}#frame .rhumb .rh2{opacity:.16}#frame .rhumb .rh3{opacity:.09;stroke-dasharray:3 5}
#frame .rose{bottom:calc(var(--gap,0px) + 236px)}
#frame .rose #astro path{fill:none;stroke:var(--cink)}#frame .rose #astro .k{fill:var(--m-gold);stroke:none}
#frame .cor{position:absolute;width:34px;height:34px;fill:var(--m-vel);stroke:var(--m-vel);stroke-width:1.1}
#frame .cor.c0{left:6px;top:6px}#frame .cor.c1{right:6px;top:6px;transform:scaleX(-1)}#frame .cor.c2{left:6px;bottom:6px;transform:scaleY(-1)}#frame .cor.c3{right:6px;bottom:6px;transform:scale(-1,-1)}
@media (prefers-reduced-motion:reduce){.mk.on::after{animation:none;opacity:.6}}
"""
sub("</style>",CSS+"</style>")
open(f,'w').write(s);print('patched')
