"""Tam Hollis's arc in the Fall-Line Water (South Atlantic-Gulf, HUC2 03). Three errands, offered in order, only inside that Water.
The first one opens differently depending on the verdict you gave in Cargo Without a Name. Written for approval."""
import json,re
ARC=[
{'id':'fall','court':'water','w':'03','arc':'tam','name':'The Head of Navigation',
 'openV':{'x':'Tam Hollis, porter, came down from the Long Water when it was drained and found work where boats can go no further.',
          '0':'Tam Hollis has his name in a register now, and came south to see whether it is any use here.',
          '1':'Tam Hollis left the warm crate on the loading stone for the next run and came south with nothing on his back, which he found he did not like.',
          '2':'Tam Hollis heard that somebody else had signed for the warm crate. He came south to find work nobody else wanted.'},
 'openRest':'Boats on this river come up only as far as the falls. Above them, everything goes on somebody’s back. Walk the carry with him.',
 'legs':[['The Last Landing','This is as far as a boat can bring anything. Tam keeps a slate here with two columns, what came up and what went over, and he has never let them disagree.'],
         ['The Carry','Halfway round the falls he stops at the same stone every trip and sets the load down for the count of ten. Asked why, he says the stone was here first and deserves to be consulted.'],
         ['The Upper Landing','At the top he hands the load to a stranger with a boat and takes nothing for it. The carry was paid for at the bottom, he says, by whoever decided it should go up at all.']],
 'ask':'What does Tam charge for the carry?','opts':['A coin a load','Nothing. It was paid for at the bottom','The count of ten at the stone'],'ans':1,
 'right':'He nods. The slate’s two columns agree again, and the river goes on doing what it cannot help.',
 'wrong':'He charges nothing. Whoever wanted it carried paid at the bottom, when they decided. Tam only keeps the count.'},
{'id':'grain','court':'razor','w':'03','arc':'tam','name':'Stones and Grains',
 'open':'Above the fall line the wardens count in stones, below it in grains, and each side says the other is wasting its time. Tam has been asked to carry the two counts to one table.',
 'legs':[['The Stone Count','Above the falls a warden named Ruel counts the stones in the river bed. He has reached a figure he will not say aloud, and gives Tam one stone to carry down as a sample.'],
         ['The Fall','On the way down the stone knocks against everything. By the bottom of the carry Tam’s pocket is lighter, and gritty.'],
         ['The Grain Count','Below the falls a warden named Hesper counts the grains on the sand bar. She looks in Tam’s pocket, nods, and adds what she finds to her total without a word.']],
 'ask':'What are the two wardens counting?','opts':['Two different things','The same river, at different ages','Each other’s mistakes'],'ans':1,
 'right':'The stone at the top is the sand at the bottom, given time. The counts go to one table, and neither warden will ever finish.',
 'wrong':'It is one river, counted at two ages. Ruel’s stones become Hesper’s grains on the way down, a pocketful at a time.'},
{'id':'second','court':'air','w':'03','arc':'tam','name':'The Second Load',
 'open':'At the last landing a merchant asked Tam to take a second crate, since he was going up anyway. Tam has carried it ever since. Walk the carry and find out what is in it.',
 'legs':[['Since You Are Going','The merchant’s reasoning was sound. The carry was the same length either way, and the second crate was small. Tam said yes the way you say yes to weather.'],
         ['The Stone Again','At the stone he set both loads down for the count of ten and found he could only lift one at a time now. He carried them in turns, and the carry became twice as long.'],
         ['The Empty Hook','At the top nobody was waiting for the second crate. It had no name and no address. Inside was a smaller crate, with a note: since you are going anyway.']],
 'ask':'What made the second load heavy?','opts':['Its weight','That it was never his to carry','The stone at the halfway'],'ans':1,
 'right':'The crate weighed almost nothing. Carrying it was the weight, and he had never decided to.',
 'wrong':'Open it and you will find it nearly empty. What doubled the carry was saying yes to something that was never his.'},
]
VERD={
'fall':{'q':'Tam lends you the slate for a day. What do you write in it?','o':[
  {'t':'Everything, in both columns','r':'The columns agree at sundown, as they always do. Tam reads them twice and hands the slate back, warm.','h':1,'a':1},
  {'t':'Only what went over','r':'One column, nothing wasted. Tam looks at it a long time and says it is the first honest slate he has seen, and also the shortest.','h':-1,'a':1},
  {'t':'Nothing. Carry instead of counting','r':'You take a load round the falls with no count kept. At the stone you set it down for ten, out of courtesy, and it feels lighter after.','h':-1,'a':-1}]},
'grain':{'q':'Both wardens want the stone back, and what remains of it is a pocketful of grit. Who gets it?','o':[
  {'t':'Ruel, so his count stays whole','r':'He takes the grit, says nothing, and counts it as one stone. Some kindnesses are a matter of rounding.','h':1,'a':-1},
  {'t':'Hesper, where it was going anyway','r':'She adds it to the bar. The count goes up by a number nobody will ever say, and it is correct.','h':-1,'a':1},
  {'t':'Keep it, in case either count needs checking','r':'It sits in your pocket and is never needed. There is a little more of it each time you look.','g':1}]},
'second':{'q':'The smaller crate is still at the top of the carry. What do you do with it?','o':[
  {'t':'Leave it, and walk down with your hands free','r':'You go down light. The crate stays at the top to ask the next porter, and maybe the next one will say no.','h':-1,'a':-1},
  {'t':'Carry it back to the merchant, with the note','r':'He reads the note, laughs, and pays Tam for every second load he ever carried. It comes to a surprising sum.','h':1,'a':1},
  {'t':'Open the smaller crate','r':'Inside is a smaller crate, and a note. You find you have already picked it up.','g':1}]},
}
BANNED=r'ancient|mystical|whispers|secrets|realm|tapestry|journey|embark|delve|timeless|echoes|beckons|ethereal|arcane|shrouded|enigmatic|testament|nestled'
if __name__=='__main__':
    txt=json.dumps([ARC,VERD],ensure_ascii=False)
    print('lint',re.findall(BANNED,txt,re.I) or 'clean')
    json.dump({'arc':ARC,'verd':VERD},open('/home/claude/avatar/arc_tam.json','w'),ensure_ascii=False)
