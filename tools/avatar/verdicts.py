"""Verdicts: one choice at the end of each errand, after the reading. Final. Written by hand, for approval.
Each option leans on the compass: h +1 Hold / -1 Release, a +1 Account / -1 Mercy. Or it feeds the Glut (g), which pays thread now.
Courts sit on the compass: Water (Hold, Account), Razor (Release, Account), Masks (Hold, Mercy), Air (Release, Mercy)."""
import json,re
V={
'gate':{'q':'The gate stands a hand’s width open. What do you do with it?','o':[
  {'t':'Open it all the way','r':'The leaning water lets go at once and goes where it was going before the storm. For a moment, somewhere downstream, a boat is expected.','h':-1,'a':-1},
  {'t':'Leave it a hand’s width, and write down why','r':'You enter it in the gate book: open one hand, at the water’s request. The next keeper will know it was a choice and not neglect.','h':1,'a':1},
  {'t':'Shut it again, and keep what pushes back','r':'The gate closes with a satisfied sound. The water behind it leans a little harder, and something in the dark is pleased to be remembered.','g':1}]},
'under':{'q':'Bertrand’s mask has cooled in your hands. Where does it go?','o':[
  {'t':'Back on its nail, ready','r':'It goes up beside his coat. On the next bad night somebody in the wings will glance over and find it there.','h':1,'a':-1},
  {'t':'His name on the playbill, at last','r':'It goes on the bill in small type, under Also. The company reads it aloud before curtain, and then gets on with the play.','h':-1,'a':1},
  {'t':'Wear it to the next show','r':'It fits. The company finds its place by you now, and nobody can remember asking you to stand there.','g':1}]},
'drop':{'q':'It has come down into your hands, a key or a question. What do you do with it?','o':[
  {'t':'Let it go again, a little higher','r':'It rises, pleased, and goes on at the height of a third-floor window. The Court of Air writes: in good hands, briefly.','h':-1,'a':-1},
  {'t':'Take it to the Court to be logged','r':'The Court gives it a number and a shelf. It sits very still there, as things do once they have been counted.','h':1,'a':1},
  {'t':'Keep it, and never say which it was','r':'It clicks once in your pocket now and then, usually when you are being kind. Some things would rather stay a question.','h':1,'a':-1}]},
'sight':{'q':'The last angle is a thumb’s width wide, and it is yours. What do you write under purpose?','o':[
  {'t':'Correct course, and close the log','r':'You walk the thumb’s width and close the book. The sextant goes back in its box with nothing outstanding, which it seems to prefer.','h':-1,'a':1},
  {'t':'Nothing. Leave the line for the next walker','r':'Somebody else will need an angle to close. The Order is not so rich in them that it can spend one on you.','h':-1,'a':-1},
  {'t':'Practice, and start a log of your own','r':'You write the date and a single angle. The hand in the old log would know yours, if not your name.','h':1,'a':1}]},
'crate':{'q':'The crate comes back up the line, empty and warm. Whose name goes in the register?','o':[
  {'t':'Tam Hollis, porter','r':'His name goes in the claimed column at last. The register balances, and the Water, which cannot abide an open line, settles a little.','h':1,'a':1},
  {'t':'Nobody’s. Leave it for the next run','r':'It goes back on the loading stone: warm, do not stack. Somebody tired will lift it tomorrow and feel better, and will not know why.','h':-1,'a':-1},
  {'t':'Yours','r':'You sign for it. It is heavy for a crate with nothing in it, and it is getting heavier.','g':1}]},
'face':{'q':'The clerk offers you the face with the laugh line for an evening. What do you say?','o':[
  {'t':'Yes, for somebody else’s fence','r':'You sign for one evening. The line by the mouth deepens a little, which the Court allows.','h':1,'a':-1},
  {'t':'No. The neighbours manage without it now','r':'The face stays on its hook. Most evenings the two of them lean on the fence bare-faced, which was the point of lending it.','h':-1,'a':1},
  {'t':'Yes, and keep it','r':'It is a good face, and it does not come off as easily as it went on. The clerk writes overdue beside your name, in pencil, for now.','g':1}]},
'map':{'q':'Fenn’s map is going to a new printing. What happens to the lane?','o':[
  {'t':'Keep it. It still has work to do','r':'The lane goes into the new printing, lamp and gate and all. Somewhere an inspector is already admiring it.','h':1,'a':1},
  {'t':'Rub it out. Its work is done','r':'The new printing is right to the inch. The district is slightly smaller and much easier to believe.','h':-1,'a':1},
  {'t':'Tell the three inspectors, gently','r':'Two of them laugh. The third goes and walks the corner at last, and reports that it is charming, and means it this time.','h':-1,'a':-1}]},
'razor':{'q':'The razor hangs beside the Level. Will you carry it this winter?','o':[
  {'t':'Carry it, and cut what has crept back','r':'By spring the book has grown to three lines again, as books do. You cut it back to one and hang the razor up dry.','h':-1,'a':1},
  {'t':'Carry it, and cut nothing','r':'You bring it back clean in spring. Some keepers are chosen for what they leave alone.','h':1,'a':-1},
  {'t':'Carry it past the spring','r':'The edge stays keen. You start to notice how much there is to cut, everywhere, and it is hard to stop noticing.','g':1}]},
'sound':{'q':'Something below is measuring up. What do you send down the cord?','o':[
  {'t':'A sixth knot, neatly made','r':'You lower it. After a while the cord twitches twice. The Order has never had a pen friend before.','h':-1,'a':-1},
  {'t':'Nothing. Write it in the book and board the well','r':'The entry reads: four feet, and company. The well is boarded politely, with a gap for the cord.','h':1,'a':1},
  {'t':'Cut the cord at four feet','r':'It comes up short and dry. Whatever is below keeps its measurement, you keep yours, and that is the end of it.','h':-1,'a':1}]},
'chair':{'q':'The chair is free. What do you do?','o':[
  {'t':'Sit, for as long as you need','r':'Nobody looks at you. The plate goes out at the usual time, and in the morning it is clean.','h':1,'a':-1},
  {'t':'Stay standing, and leave it for someone wearier','r':'Later a lamplighter takes it for ten minutes and is back on the street before the Court notices, which it is careful not to.','h':-1,'a':-1},
  {'t':'Take it home with you','r':'It fits in your hall. It is never empty now, which is not what a chair like that is for.','g':1}]},
'pell':{'q':'The sack is still forty steps from Pell’s door. What do you do?','o':[
  {'t':'Carry it the last forty steps','r':'Pell opens the door, takes the sack and says thank you. It is all he wanted, though it took him eleven years to find out.','h':1,'a':-1},
  {'t':'Pin a note to the sack','r':'The note says: delivered, near enough. Pell frames it and hangs it by the door, where the sack used to be.','h':-1,'a':1},
  {'t':'Empty the sack into the wind','r':'The feathers go over three streets. Nobody can say who was right, and after eleven years nobody needs to.','h':-1,'a':-1}]},
'five':{'q':'You have stood at the point of the V. What becomes of the mark?','o':[
  {'t':'Grind the other four letters smooth','r':'The V is left alone, deep and plain. Anyone who finds it now will know it is a place to stand, and nothing else.','h':-1,'a':1},
  {'t':'Leave it as it is, and say nothing','r':'The letters keep their company. The mark goes on wearing the face it was given, and the V goes on doing the work.','h':1,'a':-1},
  {'t':'Show the next clerk the child’s way','r':'You draw the V first, very large, and fit the rest around it. The clerk says it is obvious, which it is, once.','h':-1,'a':-1}]},
'last':{'q':'You have her leave to stop. What do you do with the distance?','o':[
  {'t':'Stop here','r':'The Water stays at the last inch. Tea is a reasonable next step.','h':-1,'a':-1},
  {'t':'Write it on a ticket for the next keeper, crossed out twice','r':'You leave both crossings showing. The next keeper should know that it came down, and what it cost to bring it down.','h':1,'a':1},
  {'t':'Walk one more','r':'The Water rises no higher. Something under the road takes note of your appetite.','g':1}]},
}
BANNED=r'ancient|mystical|whispers|secrets|realm|tapestry|journey|embark|delve|timeless|echoes|beckons|ethereal|arcane|shrouded|enigmatic|testament|nestled'
CQ={'water':(1,1),'razor':(-1,1),'masks':(1,-1),'air':(-1,-1)}
if __name__=='__main__':
    bad=[]
    for k,v in V.items():
        for o in v['o']:
            for t in(o['t'],o['r']):
                if re.search(BANNED,t,re.I):bad.append((k,t))
            if len(re.findall(r'[.!?](\s|$)',o['r']))>3:bad.append((k,'long',o['r']))
    print('lint',bad or 'clean',len(V),'errands',sum(len(v['o']) for v in V.values()),'options',sum(1 for v in V.values() for o in v['o'] if o.get('g')),'feed the Glut')
    import collections
    c=collections.Counter()
    for v in V.values():
        for o in v['o']:
            if o.get('g'):c['glut']+=1;continue
            for n,(h,a) in CQ.items():
                if o['h']==h and o['a']==a:c[n]+=1
    print('options per Court',dict(c))
    json.dump(V,open('/home/claude/avatar/verdicts.json','w'),ensure_ascii=False)
