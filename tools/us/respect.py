# Charter rule 6 as a hard drop, by name: battlefields, burial grounds, hospitals, prisons, military works, memorials, campuses, camps, plantations and homes are never play targets.
import re
ALWAYS=re.compile(r"national memorial|flight 93|holocaust|\btomb\b|\bgrave\b|9/11|september 11|memorial (gardens?|chapel|cemetery|grove)|battlefield|battle ?ground|battle site|massacre|archa?eolog|\bruins\b|sacred|trading post|\btreaty\b|medicine rocks|village state historic site|shaker|monaster|convent\b|\bshrine of\b|\bshrine$|grotto|spiritualist|developmental center|state school|training school|relocation|tule lake|manzanar|minidoka|heart mountain|country club|village club of|scout|\bcouncil$|\bbattle of\b|cemeter|graveyard|burying|burial|mausoleum|hospital|infirmary|asylum|sanatori|sanitari|poor ?house|almshouse|orphan|plantation|homesteads?\b|birthplace|boyhood|\bjail\b|prison|penitentiar|reformator|workhouse|armory|arsenal|barracks|\bold post\b|\barmy\b|\bnaval\b|air force|military|camp ?meeting|camp ?ground|confedera|jefferson davis|stonewall jackson|robert e\. lee|\blee memorial\b|war memorial|memorial (building|hall|site|to)\b|state memorial|internment|lynching|veterans memorial( triangle)?$|soldiers and sailors memorial|memorial cross|memorial arch|\bcampus$|campus,|farmsteads?\b|\bseminary$|gonzales memorial",re.I)
TOWN=re.compile(r"commercial|downtown|residential|depot|railroad|heights|stockyards|main street|business|central|warehouse|industrial|courthouse",re.I)
PLACE=re.compile(r"street|avenue|hill|town cent|square|grove|heights|station|park\b",re.I)
SAFE={'dam','bridge','covered bridge','station','lock','mill','falls','spring'}
KEEP={'University Tower'}
NAMES={'Fort McClellan Industrial Historic District','Camp Nelson National Monument','Cesar E. Chavez National Monument','George Washington Carver National Monument','Lava Beds National Monument','El Morro National Monument','Tonto National Monument Visitor Center','Russell Cave National Monument','Cape Krusenstern National Monument','Elden Pueblo','Four Mounds Estate Historic District','Camp Merritt Memorial Circle','William Miller Chapel and Ascension Rock','San Buenaventura Mission Aqueduct','Penn Treaty Park','Booker T. Washington National Monument','Monument Avenue','Tabb Monument','Washington Monument','Atlanta Memorial Park'}
def drop(name,kind):
    n=name.strip()
    if n in KEEP:return ''
    if n in NAMES:return 'named'
    if re.search(r'\bcamp\b',n,re.I) and kind in('district','building','museum','hall','park','preserve') and not re.search(r'ccc|civilian conservation|state park|regional park|canyon|rda|forest camp|auto camp|mining|ranger station|cole camp|snow camp|furniture|camp (branch|creek)',n,re.I):return 'camp'
    if re.search(r'\bmissions?\b',n,re.I) and not re.search(r'mission (hills?|viejo|creek|control|66|playhouse|cinema|dam)|new mission',n,re.I):return 'mission'
    if re.search(r'\bmounds?\b',n,re.I) and kind not in SAFE and not re.search(r'blue mounds',n,re.I):return 'Indigenous ground'
    if re.search(r'^rancho ',n,re.I) and not re.search(r'park|preserve|cucamonga',n,re.I):return 'ranch'
    if ALWAYS.search(n) and not(kind in SAFE and not re.search(r'battle|cemeter|massacre|prison|hospital|plantation',n,re.I)):return 'solemn or private ground'
    if re.search(r'\bfort\b',n,re.I) and kind not in SAFE and not TOWN.search(n):return 'military works'
    if re.search(r'\bmonuments?\b',n,re.I) and kind not in SAFE and not re.search(r'national monument|monument (square|circle|street|avenue|valley|rock)',n,re.I):return 'memorial'
    if re.search(r'\b(college|university|seminary|academy|school)\b',n,re.I) and kind not in SAFE and not PLACE.search(n):return 'campus'
    return ''
