"""The 18 Water sets: catalog rows 176-283, six to a Water in slot order (head, body, cloak, boots, tool, badge).
Worn pieces drop only in caches opened inside their Water; the badge is given for every keepsake of that Water."""
SL=[('Head','Uncommon'),('Body','Rare'),('Cloak','Rare'),('Boots','Uncommon'),('Weapon','Very rare'),('Trinket','Earned')]
SETS=[
('01','Millrace Keepers',["Millwright's flat cap","Ledger-clerk's waistcoat",'Spray-stained mill cloak','Wet-floor clogs','Sluice-gate wrench','Pewter wheel, one paddle missing']),
('02','Tide-Reckoners',["Oilskin sou'wester","Sloop-hand's smock",'Two-way cloak','Mudflat boots','Tide pole marked both ways','Brass half-moon']),
('03','Fall-Line Porters',["Bateau-hand's straw hat",'Shoal-crossing vest','Canvas rain cape','Shoal-walkers','Bateau setting pole','Stepped-stone badge']),
('04','Lightkeepers',["Lightkeeper's cap",'Lake-freight pea coat','Gale cloak','Ice-cleated boots',"Lamp-trimmer's hook",'A level whose bubble never moves']),
('05','The First Keepers',["Gate-warden's hood",'Gatehouse coat',"Long gatekeeper's cloak",'Towpath brogans','The Level-staff','Tin lock key']),
('06','Stair-Wardens',['Spillway hard hat','Turbine-hall coveralls','Cape banded in steps','Spillway boots','Gate-valve wheel staff','Stair badge']),
('07','Lock-Counters',["Lockmaster's cap","Deckhand's canvas jacket",'Headwaters wading cloak','Wading boots','Pole notched for every lock','Tally badge']),
('08','Old-Channel Pilots',["River pilot's cap","Pilot's coat",'Bottomland mist cloak','Batture boots','Sounding pole with the old marks','Brass oxbow']),
('09','North-Runners',['Wool cap with earflaps','Quilted lake-bed coat','Upside-down compass cloak','Gumbo-mud boots','Ice chisel staff','Upside-down compass']),
('10','Cup-Measurers',['Silt-brimmed hat',"Sandbar-hand's shirt",'River-mud cloak','Sandbar boots',"Marrow's sounding cup",'Silt cup badge']),
('11','High-to-Lock',['Snowmelt toque','Two-climate coat','Switchback cloak','Scree-to-towpath boots','Headwater staff','Mountain-and-lock badge']),
('12','Twelve-Book Readers',["Reader's broad hat",'Vest of twelve pockets','Twelve-stripe cloak','Coastal-prairie boots','Staff of twelve bookmarks','Twelve-ribbon badge']),
('13','Bed-Sweepers',["Sweeper's sun hood",'Dust coat','Shade cloak','Arroyo boots','The Long Broom','Swept-bed badge']),
('14','Compact-Keepers',["Weir-measurer's cap",'Coat lined with promises','Canyon-strata cloak','Slickrock boots','Stream-gauge rod','Split-drop badge']),
('15','Last-Mile Keepers',['Heat veil','Salt-flat smock','Mirage cloak','Delta-mud boots','Dry-gauge staff','Last-drop badge']),
('16','Sink-Wardens',["Cloud-watcher's hat",'Alkali coat','Salt-rimed cloak','Playa boots','Brine staff','A ring with no gap']),
('17','Door-Wardens',['Drip-brim rain hat','Oiled canvas coat','Moss cloak','Fish-ladder boots',"Doorkeeper's key-pole",'Open-door badge']),
('18','Two-Hand Clerks',['Delta fog cap','Coat in two river colours','Tule fog cloak','Slough boots','Two-handed ledger pole','Joined-rivers badge']),
]
LORE={
176:"Every millwright on the falls wore one. The pin marks a wheel set true by ear alone.",
177:"Ink on the left pocket, never the right. A clerk who kept the books of a falls kept them dry.",
178:"Mill wool, darkened at the hem by the spray of the race it was woven beside.",
179:"Mill floors were never dry. Wood does not mind, and the iron band keeps the wood honest.",
180:"It turned the gate stems of a millrace. Two turns let the wheel breathe; three drowned it.",
181:"Given for every keepsake of the Falling Water. The missing paddle is the one the river kept.",
188:"A wide brim against the glare off the shoals, where the Order carries its books round the falls by hand.",
189:"A pocket for every crossing. The cinch is tied with the knot the Order uses to lower books down a bank.",
190:"Waxed canvas that sheds a Piedmont downpour and dries on the shoulders by noon.",
191:"Canvas dries fast and grips wet rock. Nobody crosses a shoal in leather twice.",
192:"Planted in the riverbed and walked along, it moves a boat against the current. The bright places are where the hands go.",
193:"Given for every keepsake of the Fall-Line Water: the line itself, where every river stumbles.",
200:"The wardens of the First Water keep their hoods up at the gate, so the river cannot read their faces.",
201:"Cut for long nights in a gatehouse, with a belt to hang the keys on. The Order's first coats were this blue.",
202:"Black outside so the river cannot see it coming; canal blue inside so the keeper never forgets what it is for.",
203:"Brass eyelets, so a keeper can lace them in the dark by feel.",
204:"The bubble never sits quite in the middle. The wardens say that is the inch the Order still argues about.",
205:"Given for every keepsake of the First Water. It fits the gate where the Order began.",
}
def rows():
    out=[]
    for w,name,ps in SETS:
        base=176+(int(w)-1)*6
        for i,n in enumerate(ps):out.append([str(base+i),n,SL[i][0],SL[i][1],'',LORE.get(base+i,''),'Drawn' if base+i in LORE else 'Proposed',w,name])
    return out
