# From the drive through North Carolina: seals read more strongly on the chart (heavier ink, lighter body, faint ones less faint),
# and the tree pattern waits for zoom 12 so wooded country no longer reads as a field of specks.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
sub("{id:'wood',type:'fill',source:'omt','source-layer':'landcover',minzoom:9,filter:['==',['get','class'],'wood'],paint:{'fill-pattern':'tree','fill-opacity':Z(9,.25,15,.3)}}",
    "{id:'wood',type:'fill',source:'omt','source-layer':'landcover',minzoom:12,filter:['==',['get','class'],'wood'],paint:{'fill-pattern':'tree','fill-opacity':Z(12,0,12.8,.18,15,.26)}}")
sub("'icon-opacity':['case',['==',['get','u'],1],.5,1]","'icon-opacity':['case',['==',['get','u'],1],.72,1]")
sub("['case',['==',['get','u'],1],.45,.85]","['case',['==',['get','u'],1],.68,.95]")
sub("body:'#272421',","body:'#332E28',")
sub("--m-body:#272421;","--m-body:#332E28;")
# heavier ink on the chart, where a glyph is drawn small
sub("function glyphOn(g,k,o,x,y,size,state,chart){const P=gParts(k,o);if(!P)return false;","function glyphOn(g,k,o,x,y,size,state,chart){const P=gParts(k,o);if(!P)return false;const W=chart?1.4:1;")
a=s.index("function glyphOn(");b=s.index("g.restore();return true}",a)
seg=s[a:b].replace("g.lineWidth=1.9","g.lineWidth=1.9*W").replace("g.lineWidth=1.7","g.lineWidth=1.7*W").replace("g.lineWidth=1.6","g.lineWidth=1.6*W").replace("g.lineWidth=5;","g.lineWidth=5*W;")
s=s[:a]+seg+s[b:]
sub(".mk svg.glyph .gf,.kg svg.glyph .gf{fill:var(--m-body);stroke:var(--m-vel)}",".mk svg.glyph .gf,.kg svg.glyph .gf{fill:var(--m-body);stroke:var(--m-vel)}\n.mk svg.glyph .gf{stroke-width:2.4}.mk svg.glyph .go{stroke-width:2.1}")
open(f,'w').write(s);print('patched')
