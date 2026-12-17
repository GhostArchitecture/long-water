# Reach lore: facts are sourced, myth is hand-written and marked. Writes reach_lore.json.
import json
L={
'05080001':{'facts':[
 ("The Great Miami rises at the outflow of Indian Lake in Logan County, and takes in the Mad River and the Stillwater on its way to Dayton.","https://en.wikipedia.org/wiki/Great_Miami_River"),
 ("The Mad River was named for its rapid, broken current. It is described as the largest coldwater fishery in Ohio.","https://en.wikipedia.org/wiki/Mad_River_(Ohio)"),
 ("After the flood of March 1913, the Miami Conservancy District built five dry dams. Four of them, Englewood, Huffman, Lockington and Taylorsville, stand in this Reach.","https://en.wikipedia.org/wiki/Miami_Conservancy_District"),
 ("The Miami and Erie Canal's Loramie Summit ran 19 miles from New Bremen to lock 1-S at Lockington. Lock 15 survives complete at Tipp City.","https://en.wikipedia.org/wiki/Miami_and_Erie_Canal")],
 'myth':"The Upper Reach is where the Long Water came down from its height. The Order kept its stair at Lockington, the first step off the summit, and judged its wardens by how gently they could bring a thing down. After the flood the Reach built four dams that hold nothing until they must. The Order counts them its best students: they wait, and when the time comes they do not hurry."},
'05080002':{'facts':[
 ("Below Dayton the Great Miami runs past Miamisburg, Franklin, Middletown and Hamilton, and bends briefly into Indiana before it meets the Ohio.","https://en.wikipedia.org/wiki/Great_Miami_River"),
 ("The river is named for the Miami people. The French called it the River of the Rocks, a name taken from the Myaamia language.","https://en.wikipedia.org/wiki/Great_Miami_River"),
 ("The Miami and Erie Canal followed it through Dayton, West Carrollton, Miamisburg, Franklin, Middletown and Hamilton. Lock 17 stands at Carillon Historical Park, and the Excello lock in Butler County.","https://en.wikipedia.org/wiki/Miami_and_Erie_Canal"),
 ("Germantown Dam holds back Twin Creek. Hamilton's Two-mile Dam is a low recreational dam that also protects against floods.","https://en.wikipedia.org/wiki/Miami_Conservancy_District")],
 'myth':"The Lower Reach is where the Long Water went to work. The Order kept no house here, because the towns were busy and had no time for visitors. Its wardens learned the Reach the way the boats did, at a mule's pace beside the water, and were paid, like the mules, in distance."},
'05090202':{'facts':[
 ("The Little Miami rises in Clark County and drops about 705 feet over 111 miles to the Ohio at Cincinnati.","https://en.wikipedia.org/wiki/Little_Miami_River"),
 ("Glacial meltwater cut Clifton Gorge into Silurian dolomite about 15,000 years ago. The gorge adjoins John Bryan State Park and Glen Helen, where the Yellow Spring gave Yellow Springs its name.","https://en.wikipedia.org/wiki/Clifton_Gorge_State_Nature_Preserve"),
 ("It was Ohio's first State Scenic River, and parts of it are a National Wild and Scenic River.","https://en.wikipedia.org/wiki/Little_Miami_River"),
 ("The Little Miami Scenic Trail runs 78.1 miles from Springfield to Cincinnati on the old Little Miami Railroad grade. It carries the Buckeye Trail and the southern leg of the Ohio to Erie Trail.","https://en.wikipedia.org/wiki/Little_Miami_Scenic_Trail"),
 ("The river is named for the Miami people. Fort Ancient stands above it. Its heritage belongs to the peoples who built it, so the game shows its record and adds nothing.","https://en.wikipedia.org/wiki/Little_Miami_River")],
 'myth':"The Order treats the Little Miami as the river it never asked anything of. Its wardens walk the rail grade beside it, because a railroad keeps its slopes modest and that suits a walker. The Order has one rule in this Reach: nothing is added. A walker leaves the gorge as they found it, and the gorge does the same for them."}}
if __name__=='__main__':
    import re,gen
    for r,l in L.items():
        m=re.search(gen.BANNED,l['myth'],re.I);assert not m,(r,m[0]);assert not re.search(r'\d',l['myth']),r
    json.dump(L,open('reach_lore.json','w'),indent=1);print('lore',len(L),'Reaches, myth lint clean')
