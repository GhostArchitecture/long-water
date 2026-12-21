# The veil on iPhone: the camera picture is drawn into the veil's own canvas, scaled to cover the whole screen, so it can
# never sit in a smaller window and the route dots always line up with the picture under them. The hint to line a seal up
# with the street shows once a day, not every time the veil is raised.
import sys
f=sys.argv[1];s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
sub("function drawAR(){const[g,W,H]=size($('ar')),f=Math.max(W,H)/2/Math.tan(rad(31)),m=mat(),sa=rad((screen.orientation&&screen.orientation.angle)||0);g.clearRect(0,0,W,H);if(!pos)return;",
 "function drawAR(){const[g,W,H]=size($('ar')),f=Math.max(W,H)/2/Math.tan(rad(31)),m=mat(),sa=rad((screen.orientation&&screen.orientation.angle)||0);g.clearRect(0,0,W,H);\n if(stream){const v=$('cam'),vw=v.videoWidth,vh=v.videoHeight;if(vw&&vh&&v.readyState>=2){const k=Math.max(W/vw,H/vh),dw=vw*k,dh=vh*k;try{g.drawImage(v,(W-dw)/2,(H-dh)/2,dw,dh)}catch{}}}\n if(!pos)return;")
sub("await $('cam').play();toast('Stand still. Drag sideways to line a seal up with the street.')",
 "await $('cam').play();if(S.veilHint!==dayKey()){S.veilHint=dayKey();save();toast('Stand still. Drag sideways to line a seal up with the street.')}")
open(f,'w').write(s);print('patched')
