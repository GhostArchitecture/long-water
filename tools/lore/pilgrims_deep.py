# Deeper records for the 14 pilgrimages: record only, sourced, the nations' own words where there are any. Appended to
# each site's record; the lines already there stay. Safe to run again.
import json
P='/home/claude/blueblaze/app/pilgrims.json'
D={
'woodside':[("Families moved some graves here from Middletown's older pioneer burying ground on First Street.",'Cemeteries of Middletown','https://sites.rootsweb.com/~ohbutcem/LemonTwpCem/MTCem/MTCem.htm'),
 ("More than 37,000 burials have been made here, among them the Ohio politicians Paul Sorg and John E. Harding.",'Landscape Architect','https://landscapearchitect.com/landscape-articles/from-mausoleum-to-arboretum-woodside-cemetery-and-arboretum-middletown-ohio'),
 ("A Second World War memorial chapel and plaza stands in Section 3, and a veterans memorial begun in 2001 honours the area's veterans.",'The Historical Marker Database','https://www.hmdb.org/m.asp?m=29979')],
'greenwood':[("Hamilton first buried its dead in town plots such as the Third Ward ground, now a park; more than 1,800 burials from the two pioneer grounds were later moved here.",'Waymarking','https://www.waymarking.com/waymarks/wm722V_Greenwood_Cemetery_Hamilton_OH'),
 ("It was modelled on Mount Auburn in Boston and Spring Grove in Cincinnati.",'Waymarking','https://www.waymarking.com/waymarks/wm722V_Greenwood_Cemetery_Hamilton_OH'),
 ("Its listing counts five contributing buildings, in Romanesque and Exotic Revival styles.",'National Park Service','https://npgallery.nps.gov/AssetDetail/NRIS/94000771')],
'lebanon':[("By 1881 it held 1,913 burials, 208 of them moved from older graveyards.",'Warren County OHGenWeb','https://warren.ohgenweb.org/Cemetery/Lebanon/index.html'),
 ("The entrance arch dates from 1909.",'National Park Service','https://npgallery.nps.gov/AssetDetail/NRIS/84000157'),
 ("It covers about 35 acres, with more than 15,000 plots.",'City of Lebanon','https://www.lebanonohio.gov/departments/cemetery/')],
'woodland':[("Its founders paid 60 dollars an acre for forty acres of steep, uncleared ground a mile south of town.",'Dayton.com','https://www.dayton.com/local/woodland-cemetery-the-place-to-go-for-a-sunday-stroll-commemorates-180-years/TX4QKWBK4F345ALYHXY3EG4IC4/'),
 ("It was dedicated on 21 June 1843, and the first burial followed that July.",'Woodland Cemetery','https://woodlandcemetery.org/?p=1223'),
 ("The gateway, chapel and office were built from the stone of the original cemetery wall, and the chapel keeps an original Tiffany window.",'Wright State University Libraries','https://www.libraries.wright.edu/community/outofthebox/2012/05/01/woodland-cemetery/'),
 ("The highest point in Dayton lies inside it.",'Wikipedia','https://en.wikipedia.org/wiki/Woodland_Cemetery_and_Arboretum')],
'springgrove':[("It was founded in years when cholera kept returning to Cincinnati, and many burials from older grounds were moved here.",'Cincinnati Magazine','https://www.cincinnatimagazine.com/article/15-curious-facts-about-spring-grove-cemetery/'),
 ("In 2007 it became a National Historic Landmark, one of very few American rural cemeteries so named.",'National Park Service','https://www.nps.gov/articles/adolph-strauch-and-spring-grove-cemetery.htm'),
 ("It took the name Cemetery and Arboretum in 1987, for its plant collections and champion trees.",'Spring Grove','https://www.springgrove.org/history/?mID=33')],
'emmanuelg':[("The congregation formed in 1809. That year Philip Gunckel bought an acre for a graveyard, where the church's front lawn is now, for the Lutheran and Reformed congregations together.",'Germantown Union Cemetery','https://germantowncemeteryoh.gov/wp-content/uploads/2025/09/Germantown-Union-Cemetery-History.pdf'),
 ("It is listed with the Pennsylvania German churches of Ohio.",'National Park Service','https://npgallery.nps.gov/AssetDetail/NRIS/90001292'),
 ("Its front is split in three, each part with an arched door and a tall arched window, under a many-sided steeple.",'Wikipedia','https://en.wikipedia.org/wiki/Emmanuel%27s_Evangelical_Lutheran_Church')],
'jacobs':[("Its full name is St. Jacob's Evangelical Lutheran Church, and it is listed with the Pennsylvania German churches of Ohio.",'National Park Service','https://npgallery.nps.gov/AssetDetail/NRIS/90001290'),
 ("The Grobys were counted among the best builders in the area; their firm later moved from lumber into banking.",'Montgomery County Genealogical Society','https://sites.rootsweb.com/~ohmontgs/1875bios/bio_grove.html')],
'ststephen':[("German settlers founded the parish in 1830, the oldest Catholic parish in Butler County, and its first church was dedicated in 1836.",'Butler County Catholic history','https://sites.rootsweb.com/%7Eohsbcgs/butlercatholic.html'),
 ("It became the mother church for parishes across Butler, Preble and Miami counties and part of Shelby.",'Butler County Catholic history','https://sites.rootsweb.com/%7Eohsbcgs/butlercatholic.html'),
 ("Its English-speaking members later left to form St. Mary's downtown, first dedicated in 1848.",'Catholic Church in Butler County','https://sites.rootsweb.com/%7Eohsbcgs/bclisting.html')],
'emmanuelc':[("Its founder was the Flemish missionary Father Emanuel Thienpont, and the first church was dedicated on 26 November 1837.",'The Catholic Telegraph','https://www.thecatholictelegraph.com/emmanuel-parish-celebrates-175-years/11670'),
 ("It is the mother church of every Catholic parish in Montgomery County.",'The Catholic Telegraph','https://www.thecatholictelegraph.com/emmanuel-parish-celebrates-175-years/11670'),
 ("Marianist priests served it from 1956 to 2011.",'Emmanuel Catholic Church','https://www.emmanuelcatholic.com/?p=599')],
'miamisburg':[("At about 65 feet it is the largest conical mound in Ohio. The 1869 dig, a shaft from top to base with tunnels off it, lowered it by about three feet.",'The Historical Marker Database','https://www.hmdb.org/m.asp?m=166080'),
 ("The diggers found a layer of flat stones, laid like roof shingles, 24 feet down.",'Ohio History Connection','https://www.ohiohistory.org/?p=782'),
 ("That dig disturbed burials and took ceremonial objects from them, and the crowds were large enough that police were posted.",'Wikipedia','https://en.wikipedia.org/wiki/Miamisburg_Mound')],
'fortancient':[("Its walls run along a bluff high above the Little Miami and enclose about 126 acres.",'Ohio Magazine','https://ohiomagazine.com/travel/article/ohio-s-ancient-american-indian-sites'),
 ("It joined the World Heritage List in September 2023 with seven other Hopewell earthworks.",'National Park Service','https://nps.gov/hocu/historyculture/hopewell-ceremonial-earthworks.htm'),
 ("The nomination describes these places as built for ceremonial gatherings that often involved burials, with walled enclosures and carefully placed gateways.",'UNESCO','https://whc.unesco.org/document/205766'),
 ("In the Park Service's welcome to the earthworks, a Shawnee writer recalls her ancestors protecting such places.",'National Park Service','https://www.nps.gov/places/welcome-message.htm')],
'miamifort':[("Its trail passes walls and burial mounds on the ridge called Fort Hill.",'Geology of National Parks','https://gotbooks.miracosta.edu/gonp/hocu/html/shawnee0085.html'),
 ("The 2008 survey found the site nearly twice the size of Fort Ancient.",'University of Cincinnati','https://www.uc.edu/news/articles/legacy/enews/2008/09/revising-and-re-sizing-history--new-work-showsohio-site-to-beancient-water-works-not-a-fort.html'),
 ("In the 1700s the Shawnee, Wyandot, Mingo, Miami and other nations hunted this country.",'Geology of National Parks','https://gotbooks.miracosta.edu/gonp/hocu/html/shawnee0082.html'),
 ("The park's stone springhouse is where the Treaty of Fort Finney was signed in 1786.",'Great Parks of Hamilton County','https://greatparks.org/parks/shawnee-lookout')],
'sunwatch':[("Archaeologists know it as the Incinerator Site, 33-MY-57. Two amateurs, John Allman and Charles Smith, first reported finds there in the 1960s.",'Boonshoft Museum','https://boonshoft.org/?p=457'),
 ("The village was lived in for about twenty years, by perhaps 250 people who farmed and hunted beside the Great Miami.",'Wikipedia','https://en.wikipedia.org/wiki/SunWatch_Indian_Village'),
 ("Fragile things survived in its soil: fish scales, crayfish pincers, scraps of turkey eggshell and unburned wood.",'EXARC','https://EXARC.net/venues/sunwatch-indian-village-us'),
 ("After seventeen years of excavation it opened to the public in July 1988.",'Boonshoft Museum','https://boonshoft.org/?p=457'),
 ("Its Landmark nomination records burials among the site's uses, one reason to keep to the paths.",'National Park Service','https://npgallery.nps.gov/GetAsset/f62ccc40-bf3b-4188-a26a-b9d73a323692'),
 ("Its builders left no record of their own name for it. Some scholars count the Shawnee among the Fort Ancient people's descendants, a link not everyone accepts, and the Shawnee Tribe writes about its ancestral Ohio Valley in its own publications.",'Shawnee Tribe','https://shawnee-nsn.gov/news/weemeyakwe-scioto-river/')],
'daytonnational':[("Congress created the national asylum for disabled volunteer soldiers in March 1865, after a campaign Delphine Baker helped lead.",'Veterans Affairs history','https://department.va.gov/history/?p=113197'),
 ("Dayton's Central Branch opened in 1867 as one of the system's first three branches, laid out like a village rather than a ward.",'National Park Service','https://www.nps.gov/nr/travel/national_cemeteries/ohio/Dayton_National_Cemetery.html'),
 ("The first burial, that September, was a corporal of the 104th Pennsylvania Infantry.",'National Park Service','https://www.nps.gov/nr/travel/national_cemeteries/ohio/Dayton_National_Cemetery.html'),
 ("Veterans who served as early as the Revolutionary War lie here, and so do the first United States Colored Troops admitted to a National Home branch.",'National Park Service','https://www.nps.gov/places/central-branch-dayton-ohio.htm'),
 ("A tunnel about 300 feet long once ran from the Home to the edge of the cemetery.",'Veterans Affairs history','https://department.va.gov/history/object-40-daytons-tunnel/')],
}
p=json.load(open(P));n=0
for s in p['sites']:
    for t,name,url in D.get(s['id'],[]):
        if t not in s['rec']:s['rec'].append(t);n+=1
        if not any(u==url for _,u in s['src']):s['src'].append([name,url])
json.dump(p,open(P,'w'),ensure_ascii=False,indent=0);print('lines added',n,'sites',len([s for s in p['sites'] if s['id'] in D]))
