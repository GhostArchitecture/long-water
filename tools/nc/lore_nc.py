# Hand-written lore for the Upper Tar Reach: sourced facts, a marked myth, and two relics. Waiting on approval before it ships
import json
REACH={'03020101':{
 'facts':[
  ['At Rocky Mount a granite ledge across the Tar River forms a natural dam at the falls. Its water power ran a gristmill there from about 1807.','https://digital.lib.ecu.edu/16842'],
  ['A post office opened at the falls of the Tar in 1816 under the name Rocky Mount, for the rocky mound at the falls.','https://en.wikipedia.org/wiki/Rocky_Mount,_North_Carolina'],
  ['From the 1720s North Carolina led in naval stores, the tar, pitch and turpentine drawn from longleaf pine. By the 1770s the colony shipped 70 percent of the tar exported from North America.','https://ncpedia.org/node/13462'],
  ['Much of that work was done by enslaved people, who sometimes resisted by running away or by setting the forest alight so the turpentine could not be gathered.','https://ncpedia.org/node/3003'],
  ['Spring Hope moved about four miles to the end of a railroad spur from Rocky Mount, built in 1886 and 1887, and was incorporated in 1889. Nobody knows why it was given its name.','https://www.ncgenweb.us/nash/?page_id=2622']],
 'myth':'The wardens of the Upper Tar Reach do their reckoning at the fall line, where the river drops off hard rock onto sand. Above it they count in stones and below it in grains. Neither side has finished.'}}
RELICS=[
 {'id':'relic-uptar-falls','reach':'03020101','name':'The Fall-Line Stone','place':'Battle Park, Rocky Mount','at':[35.96059,-77.79838],'radius':45,
  'detail':'A granite ledge across the Tar here makes a natural dam. A gristmill ran on its fall from about 1807, and the town took its name from the rocky mound at the falls when the post office opened in 1816.',
  'source':'https://digital.lib.ecu.edu/16842',
  'myth':'A flat stone with one wet side. The Order keeps it to settle arguments about which way is downhill, and it has never once agreed with the loser.'},
 {'id':'relic-uptar-plat','reach':'03020101','name':'The Grid Pencil','place':'Spring Hope Historic District','at':[35.94471,-78.11016],'radius':45,
  'detail':'Spring Hope moved about four miles to meet a railroad spur from Rocky Mount, and its first plat, in 1889, laid the streets in a grid squared to the tracks and the depot.',
  'source':'https://files.nc.gov/ncdcr/nr/NS0941.pdf',
  'myth':'A carpenter\'s pencil worn down to a square stub. The Order lends it to any town that means to move, on the condition that it draws straight lines afterwards.'}]
BANNED=r'ancient|mystical|whispers|secrets|realm|tapestry|journey|embark|delve|timeless|echoes|beckons|ethereal|arcane|shrouded|enigmatic|testament|nestled'
import re
for t in [REACH['03020101']['myth']]+[r['myth'] for r in RELICS]+[r['detail'] for r in RELICS]:
    assert not re.search(BANNED,t,re.I),t
    assert len(re.findall(r'[.!?](\s|$)',t))<=3,t
json.dump({'reach':REACH,'relics':RELICS},open('lore_nc.json','w'),indent=1);print('lore ok')
