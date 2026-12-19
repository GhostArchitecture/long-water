# Glyphs on the map at every zoom: the far dots become each seal's own glyph, drawn to images and scaled with the zoom;
# the near marks grow and shrink on the same curve, so nothing jumps when one hands over to the other at zoom 12.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a));s=s.replace(a,b)
OLD_LAYER="""map.addLayer({id:'far',type:'circle',source:'far',paint:{'circle-radius':['interpolate',['linear'],['zoom'],5,2,9,3.2,13,4.5],'circle-color':['case',['==',['get','lit'],1],C.flame,['==',['get','u'],1],CH_DAY.ink,CH_DAY.ink],'circle-opacity':['case',['==',['get','u'],1],.45,.85],'circle-stroke-color':CH_DAY.paper,'circle-stroke-width':.8}});map.on('click','far',e=>{"""
NEW_LAYER="""const GL={layout:{'icon-image':['get','ic'],'icon-size':['interpolate',['linear'],['zoom'],...GSZ.flat()],'icon-padding':1,'symbol-sort-key':['get','k']},paint:{'icon-opacity':['case',['==',['get','u'],1],.5,1]}};
 map.addLayer({id:'far',type:'symbol',source:'far',filter:['==',['get','near'],0],...GL});map.addLayer({id:'farn',type:'symbol',source:'far',maxzoom:12,filter:['==',['get','near'],1],...GL,layout:{...GL.layout,'icon-allow-overlap':true}});
 const gz=()=>document.documentElement.style.setProperty('--gpx',gpx(map.getZoom()).toFixed(1)+'px');map.on('zoom',gz);gz();
 for(const L of['far','farn'])map.on('click',L,e=>{"""
sub(OLD_LAYER,NEW_LAYER)
a=s.index("function farPaint(want){");b=s.index("map.getSource('far').setData({type:'FeatureCollection',features:f})}",a)+len("map.getSource('far').setData({type:'FeatureCollection',features:f})}")
s=s[:a]+r"""/* Each seal's own glyph, drawn once per kind and state to an image the map can scale. Redrawn when the colors change */
const GSZ=[[5,.3],[8,.42],[10,.5],[12,.62],[15,.8],[18,1.05]];
const gpx=z=>{const P=GSZ;if(z<=P[0][0])return 40*P[0][1];for(let i=1;i<P.length;i++)if(z<=P[i][0]){const[a,x]=P[i-1],[b,y]=P[i];return 40*(x+(y-x)*(z-a)/(b-a))}return 40*P[P.length-1][1]};
let GLY={},glyKey='';
function glyIcon(k,o,st){const id='gly:'+k+':'+JSON.stringify(o||{})+':'+st;if(GLY[id]&&map.hasImage(id))return id;
 const t=document.createElement('canvas');t.width=t.height=96;const g=t.getContext('2d');g.scale(2,2);if(!glyphOn(g,k,o||{},24,24,40,st))return null;
 const c=document.createElement('canvas');c.width=c.height=96;const h=c.getContext('2d');h.shadowColor=CH_DAY.paper;h.shadowBlur=3;h.drawImage(t,0,0);h.drawImage(t,0,0);h.shadowBlur=0;h.shadowColor='transparent';h.drawImage(t,0,0);
 const im={width:96,height:96,data:h.getImageData(0,0,96,96).data};if(map.hasImage(id))map.updateImage(id,im);else map.addImage(id,im,{pixelRatio:2});GLY[id]=1;return id}
function farPaint(want){if(!mapOK||!pos||!map.getSource('far'))return;const key=[C.flame,C.deep,CH_DAY.paper,CH_DAY.ink].join();if(key!==glyKey){glyKey=key;GLY={};farAt=null}
 const nf=Object.keys(S.found).length;if(farAt&&dist(farAt,pos)<400&&farAt.n===nf&&farAt.a===S.active)return;farAt={...pos,n:nf,a:S.active};
 const f=[];for(const s of [...STOPS,...WILD]){if(dist(pos,s)>=60*MI)continue;const[k,o]=markKind(s,s.id),l=lit(s.id),u=s.u&&!SNAPC[s.id]?1:0,ic=glyIcon(k,o,l?'lit':'open');if(!ic)continue;
  if(want[s.id]&&S.active===s.id)continue;
  f.push({type:'Feature',properties:{n:s.name,s:s.sub||COURTS[s.court]||'',lit:l?1:0,u,ic,near:want[s.id]?1:0,k:u?2:l?1:0},geometry:{type:'Point',coordinates:[s.lng,s.lat]}})}
 map.getSource('far').setData({type:'FeatureCollection',features:f})}"""+s[b:]
CSS="""
/* near marks follow the map's zoom on the same curve as the far glyphs */
.mk svg.glyph,.mk.relic svg.glyph{width:var(--gpx,30px);height:var(--gpx,30px)}
.mk.on svg.glyph{width:calc(var(--gpx,30px) * 1.27);height:calc(var(--gpx,30px) * 1.27)}
"""
sub("</style>",CSS+"</style>")
open(f,'w').write(s);print('patched')
