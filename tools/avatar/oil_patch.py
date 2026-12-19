# The chart in Oil & Water: the land as settled sediment, water bodies you can see into with a bright meniscus at the
# shore, ways drawn as pearlescent films floating on top, each class its own sheen, a faint oil film over the whole map
# that turns as the map turns, depth that settles toward the horizon, and a clean sans for every label.
# Purely the look: no layer, source or behaviour is added or taken away beyond what draws it.
import sys,re
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

# --- the palette: same names, new matter
sub("const MP={obs:'#141518',land:'#1E1C1B',body:'#332E28',vellum:'#D8CCAF',ink:'#CDBF9F',ash:'#8C7D6B',dim:'#6B6152',slate:'#4A534E',river:'#64798A',rivname:'#94A6B4',pool:'#16191D',olive:'#59624E',gold:'#D4AF37',brass:'#A08C5B',crimson:'#7A1C1C'};",
 "const MP={obs:'#06080B',land:'#0E1217',body:'#1B222C',vellum:'#F3F0F7',ink:'#CBCEDB',ash:'#8B93A6',dim:'#566072',slate:'#2A3746',river:'#5FA6C0',rivname:'#A3D3E3',pool:'#11232C',olive:'#2F4D43',gold:'#F1CB6C',brass:'#93CBC6',crimson:'#9A3346',\n film:{mot:'#E8D6C4',pri:'#ECDDEA',sec:'#D0E3E9',tert:'#D9D5EC',minor:'#B6BCCB',serv:'#7F8799',path:'#E6CF96'},slick:['#4C3BA6','#2A6F93','#237F7A','#8E7036','#5E3486'],sheen:['#D8CCFF','#BFEAF5','#BFF2E6','#F3E2B0','#E6CCF5']};")
sub("const MAPCH={ink:MP.ink,sepia:MP.ash,paper:MP.land,water:MP.river,wood:MP.olive,pool:MP.pool,shadow:'#060607',light:MP.slate,accent:'#2B2826'};",
 "const MAPCH={ink:MP.ink,sepia:MP.ash,paper:MP.land,water:MP.river,wood:MP.olive,pool:MP.pool,shadow:'#030507',light:MP.slate,accent:'#141B24'};")
sub(":root{--cpaper:#1E1C1B;--cink:#CDBF9F;--m-obs:#141518;--m-body:#332E28;--m-vel:#D8CCAF;--m-gold:#D4AF37;--m-brass:#A08C5B;--m-ash:#8C7D6B}",
 ":root{--cpaper:#0E1217;--cink:#CBCEDB;--m-obs:#06080B;--m-body:#1B222C;--m-vel:#F3F0F7;--m-gold:#F1CB6C;--m-brass:#93CBC6;--m-ash:#8B93A6}")

# --- the style
a=s.find("function chartStyle(P){");b=s.find("\nfunction ",a+20)
NEW=r"""function chartStyle(P){const INK=MP.ink,ASH=MP.ash,LAND=MP.land,RIV=MP.river,HALO=MP.obs,F=MP.film;const cls=c=>['in',['get','class'],['literal',c]],Z=(...a)=>['interpolate',['linear'],['zoom'],...a];return{version:8,glyphs:chGlyphs(),
 sky:{'sky-color':'#0A0E13','horizon-color':'#1C2A38','fog-color':'#111A23','sky-horizon-blend':.7,'horizon-fog-blend':.6,'fog-ground-blend':.5,'atmosphere-blend':0},
 sources:{omt:{type:'vector',url:'https://tiles.openfreemap.org/planet'},dem:{type:'raster-dem',tiles:['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],tileSize:256,encoding:'terrarium',maxzoom:14,attribution:'Elevation: Terrain Tiles (Mapzen, on AWS)'},reaches:{type:'geojson',data:chEmpty()},rlab:{type:'geojson',data:chEmpty()}},
 layers:[
  {id:'paper',type:'background',paint:{'background-color':LAND}},
  {id:'hills',type:'hillshade',source:'dem',paint:{'hillshade-shadow-color':'#020305','hillshade-highlight-color':MP.slate,'hillshade-accent-color':'#131A23','hillshade-exaggeration':Z(6,.58,12,.4,15,.18)}},
  {id:'wood',type:'fill',source:'omt','source-layer':'landcover',minzoom:8,filter:['==',['get','class'],'wood'],paint:{'fill-color':MP.olive,'fill-opacity':Z(8,.06,12,.14,16,.2)}},
  {id:'park',type:'fill',source:'omt','source-layer':'park',paint:{'fill-color':MP.olive,'fill-opacity':Z(8,.1,14,.2)}},
  {id:'water',type:'fill',source:'omt','source-layer':'water',paint:{'fill-color':MP.pool}},
  {id:'water-in',type:'line',source:'omt','source-layer':'water',minzoom:7,paint:{'line-color':RIV,'line-width':Z(7,3,12,8,16,18),'line-blur':Z(7,3,12,7,16,16),'line-offset':Z(7,1.5,12,4,16,9),'line-opacity':.2}},
  {id:'bank',type:'line',source:'omt','source-layer':'water',paint:{'line-color':MP.rivname,'line-width':Z(6,.45,12,.8,16,1.2),'line-opacity':Z(6,.45,11,.7)}},
  {id:'river-glow',type:'line',source:'omt','source-layer':'waterway',minzoom:7,filter:cls(['river','canal']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':RIV,'line-width':Z(7,3,12,7,16,13),'line-blur':Z(7,3,16,9),'line-opacity':.22}},
  {id:'river',type:'line',source:'omt','source-layer':'waterway',filter:cls(['river','canal']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':RIV,'line-width':Z(6,.9,9,1.3,12,1.9,16,3)}},
  {id:'stream',type:'line',source:'omt','source-layer':'waterway',minzoom:11,filter:['==',['get','class'],'stream'],layout:{'line-cap':'round'},paint:{'line-color':RIV,'line-width':Z(11,.6,16,1.4),'line-opacity':.7}},
  {id:'bld',type:'fill',source:'omt','source-layer':'building',minzoom:14,paint:{'fill-color':MP.body,'fill-opacity':Z(14,0,15,.7),'fill-outline-color':'#2B3542'}},
  {id:'path',type:'line',source:'omt','source-layer':'transportation',minzoom:13,filter:cls(['path','track']),layout:{'line-cap':'round'},paint:{'line-color':F.path,'line-width':Z(13,.8,17,2),'line-dasharray':[1.6,1.8],'line-opacity':Z(13,.5,16,.88)}},
  {id:'street-glow',type:'line',source:'omt','source-layer':'transportation',minzoom:14.5,filter:cls(['minor','tertiary']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':F.minor,'line-width':Z(14.5,3,17,9),'line-blur':Z(14.5,2,17,6),'line-opacity':.08}},
  {id:'street',type:'line',source:'omt','source-layer':'transportation',minzoom:12.5,filter:cls(['minor','service','tertiary']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['match',['get','class'],'tertiary',F.tert,'service',F.serv,F.minor],'line-width':Z(13,.6,17,2.4),'line-opacity':Z(12.5,0,13.5,.72)}},
  {id:'road2',type:'line',source:'omt','source-layer':'transportation',minzoom:9,filter:cls(['secondary']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':F.sec,'line-width':Z(9,.5,12,1,16,2.8),'line-opacity':Z(9,0,10,.5,14,.85)}},
  {id:'road-glow',type:'line',source:'omt','source-layer':'transportation',minzoom:8,filter:cls(['primary','trunk','motorway']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':F.pri,'line-width':Z(8,3,12,6,16,14),'line-blur':Z(8,2,16,10),'line-opacity':.1}},
  {id:'road',type:'line',source:'omt','source-layer':'transportation',filter:cls(['primary','trunk','motorway']),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['match',['get','class'],'primary',F.pri,F.mot],'line-width':Z(6,.55,9,.8,12,1.3,16,3.2),'line-opacity':Z(6,.42,10,.58,13,.85)}},
  {id:'rail',type:'line',source:'omt','source-layer':'transportation',minzoom:11,filter:['==',['get','class'],'rail'],paint:{'line-color':ASH,'line-width':.6,'line-opacity':.3,'line-dasharray':[1,2.5]}},
  {id:'reach-line',type:'line',source:'reaches',layout:{'line-cap':'round'},paint:{'line-color':MP.dim,'line-width':Z(7,1,13,1.4),'line-dasharray':[.5,2.6],'line-opacity':Z(7,.7,14,.32)}},
  {id:'reach-name',type:'symbol',source:'rlab',maxzoom:11.5,layout:{'text-field':['get','n'],'text-font':['Inter Light'],'text-transform':'uppercase','text-size':Z(7,10,10,13),'text-letter-spacing':.32,'text-max-width':8,'text-line-height':1.35,'text-padding':6},paint:{'text-color':MP.ash,'text-halo-color':HALO,'text-halo-width':1.2,'text-opacity':Z(7,.85,11,.55)}},
  {id:'river-name',type:'symbol',source:'omt','source-layer':'waterway',minzoom:9.5,filter:['==',['get','class'],'river'],layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':['Inter Light'],'text-size':Z(9.5,11.5,14,14),'text-letter-spacing':.18,'symbol-spacing':420},paint:{'text-color':MP.rivname,'text-halo-color':HALO,'text-halo-width':1.5}},
  {id:'lake-name',type:'symbol',source:'omt','source-layer':'water_name',minzoom:10,layout:{'text-field':['get','name'],'text-font':['Inter Light'],'text-size':13,'text-letter-spacing':.2},paint:{'text-color':MP.rivname,'text-halo-color':HALO,'text-halo-width':1.4}},
  {id:'street-name',type:'symbol',source:'omt','source-layer':'transportation_name',minzoom:15,layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':['Inter Regular'],'text-size':12.5,'text-letter-spacing':.02},paint:{'text-color':INK,'text-halo-color':HALO,'text-halo-width':1.7}},
  {id:'town-dot',type:'circle',source:'omt','source-layer':'place',maxzoom:12,filter:cls(['city','town']),paint:{'circle-radius':Z(6,['match',['get','class'],'city',3,2.2],11,['match',['get','class'],'city',4.2,3]),'circle-color':LAND,'circle-stroke-color':MP.vellum,'circle-stroke-width':1.2}},
  {id:'village',type:'symbol',source:'omt','source-layer':'place',minzoom:10.5,maxzoom:14.5,filter:cls(['village','suburb','neighbourhood']),layout:{'text-field':['get','name'],'text-font':['Inter Regular'],'text-size':Z(10.5,11.5,14,13),'text-letter-spacing':.06,'text-max-width':8,'text-padding':4},paint:{'text-color':MP.ink,'text-halo-color':HALO,'text-halo-width':1.6,'text-opacity':.9}},
  {id:'town',type:'symbol',source:'omt','source-layer':'place',maxzoom:14,filter:cls(['city','town']),layout:{'text-field':['get','name'],'text-font':['Inter SemiBold'],'text-size':Z(6,['match',['get','class'],'city',14,11.5],11,['match',['get','class'],'city',18,14]),'text-letter-spacing':.04,'text-variable-anchor':['left','right','top','bottom'],'text-radial-offset':.7,'text-padding':5,'symbol-sort-key':['match',['get','class'],'city',0,1]},paint:{'text-color':MP.vellum,'text-halo-color':HALO,'text-halo-width':1.8,'text-halo-blur':.4}}]}}"""
s=s[:a]+NEW+s[b:]

# every other label on the map takes the same family
s=s.replace("'text-font':['IM Fell English SC']","'text-font':['Inter SemiBold']").replace("'text-font':['IM Fell English Italic']","'text-font':['Inter Light']").replace("'text-font':['IM Fell English']","'text-font':['Inter Regular']")
sub("customAttribution:'Map lettering: IM Fell, by Igino Marini (OFL)'","customAttribution:'Map lettering: Inter, by Rasmus Andersson (OFL)'")

# the route: an oil slick, iridescent along its length, on a dark casing with a soft halo
sub("for(const[id,w,o]of[['court',3,.5],['trail',4,.55],['casing',11,.85],['route',7,1]]){map.addSource(id,{type:'geojson',data:geo([])});map.addLayer({id,type:'line',source:id,layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':id==='casing'?MP.obs:MLINE[id],'line-width':w,'line-opacity':o,...(id==='court'?{'line-dasharray':[1,2]}:{})}})}",
 "for(const[id,w,o]of[['court',3,.5],['trail',4,.55],['casing',12,.9],['route',7.5,1]]){map.addSource(id,{type:'geojson',data:geo([]),...(id==='route'?{lineMetrics:true}:{})});if(id==='route')map.addLayer({id:'route-glow',type:'line',source:'casing',layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#2A2160','line-width':24,'line-blur':14,'line-opacity':.42}});map.addLayer({id,type:'line',source:id,layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':id==='casing'?MP.obs:MLINE[id],'line-width':w,'line-opacity':o,...(id==='court'?{'line-dasharray':[1,2]}:{}),...(id==='route'?{'line-gradient':slick(MP.slick,0)}:{})}});if(id==='route')map.addLayer({id:'route-sheen',type:'line',source:'route',layout:{'line-cap':'round','line-join':'round'},paint:{'line-width':2,'line-opacity':.5,'line-blur':.5,'line-gradient':slick(MP.sheen,.5)}})}")

# the oil film over the whole map: a faint interference sheen that turns with the map, and depth settling toward the top
sub(":root{--cpaper:#0E1217;",
 "#map::after{content:\"\";position:absolute;inset:0;pointer-events:none;z-index:1;background:linear-gradient(180deg,rgba(150,190,225,.07),rgba(150,190,225,0) 38%,rgba(2,3,5,0) 70%,rgba(2,3,5,.32)),conic-gradient(from var(--fb,0deg) at 28% 22%,rgba(255,122,200,.045),rgba(255,211,110,.04),rgba(138,255,193,.035),rgba(110,200,255,.045),rgba(180,140,255,.045),rgba(255,122,200,.045))}\n:root{--cpaper:#0E1217;")
sub("map.on('load',()=>{mapOK=true;","map.on('rotate',()=>$('map').style.setProperty('--fb',(-map.getBearing()).toFixed(1)+'deg'));map.on('load',()=>{mapOK=true;")
sub("const MAPCH={","/* an oil slick on wet asphalt: violet, petrol blue, teal and bronze, twice along the route; the sheen runs half a band out of step */\nconst slick=(cols,ph)=>{const n=cols.length,cyc=2,st=[];for(let k=0;k<=n*cyc;k++){const t=k/(n*cyc);st.push(t,cols[(k+Math.round(ph*n))%n])}return['interpolate',['linear'],['line-progress'],...st]};\nconst MAPCH={")
# the frame when zoomed out: cool shadows, a quieter compass, labels in the phone's own sans
sub("#frame::before{content:\"\";position:absolute;inset:0;background:radial-gradient(ellipse 78% 68% at 50% 46%,transparent 58%,rgba(8,8,10,.5) 86%,rgba(8,8,10,.78) 100%)}",
 "#frame::before{content:\"\";position:absolute;inset:0;background:radial-gradient(ellipse 80% 70% at 50% 46%,transparent 60%,rgba(3,6,10,.45) 87%,rgba(3,6,10,.72) 100%)}")
sub("#frame .rhumb .rh1{opacity:.26;stroke-width:.8}#frame .rhumb .rh2{opacity:.16}#frame .rhumb .rh3{opacity:.09;stroke-dasharray:3 5}",
 "#frame .rhumb .rh1{opacity:.18;stroke-width:.6}#frame .rhumb .rh2{opacity:.1}#frame .rhumb .rh3{opacity:.06;stroke-dasharray:2 6}")
sub("#frame text{font-family:'IM Fell English SC',serif}","#frame text{font-family:-apple-system,'SF Pro Text',system-ui,sans-serif;letter-spacing:.08em}")
sub("font:400 12px/1.3 'IM Fell English SC',serif;color:var(--cink);letter-spacing:.12em;","font:500 11px/1.3 -apple-system,'SF Pro Text',system-ui,sans-serif;color:var(--cink);letter-spacing:.14em;text-transform:uppercase;")
sub("Map lettering: IM Fell, by Igino Marini, under the SIL Open Font License.","Map lettering: Inter, by Rasmus Andersson, and IM Fell, by Igino Marini, both under the SIL Open Font License.")
sub("#frame .cart i{font:italic 13px 'IM Fell English',serif;letter-spacing:.02em}","#frame .cart i{font:300 10px -apple-system,'SF Pro Text',system-ui,sans-serif;letter-spacing:.22em;opacity:.7}")
sub("#frame .cart b{display:block;font-size:18px;font-weight:400;letter-spacing:.28em;line-height:1.25;margin-bottom:2px}","#frame .cart b{display:block;font-size:17px;font-weight:300;letter-spacing:.32em;line-height:1.3;margin-bottom:3px}")
open(f,'w').write(s);print('patched')
