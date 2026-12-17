# The motif library. Every line is written by hand. Slots bind it to one real place:
#  {name} full name  {short} name without its kind word {reach} "Little Miami Reach", always written after "the"  {year} built or opened  {age} "a hundred and forty years"
# Each motif must use at least one slot besides {name}/{short}, so that it cannot read the same anywhere.
# Myth acts only on the invented Order. It never states a checkable fact about the real place, never hides an object there,
# and never asks the walker to climb, enter, dig, wade, or go after dark.
M=[
# covered bridges
('CB1',['covered bridge'],"The Order paid a toll at {name} every year from {year}, though no keeper ever asked for one. The wardens held that a roof over water deserved rent. They paid it in walking: once across, and back."),
('CB2',['covered bridge'],"{name} has kept its roof for {age}. The Order gave it the instruction it gives all its bridges: stay put, keep dry, say nothing. It is the only one that listened."),
('CB3',['covered bridge'],"In the {reach}, the wardens crossed {name} at a walk and never at a run. A bridge with a roof hears footsteps twice, they said, and the second time it remembers them."),
('CB4',['covered bridge'],"{name} went up in {year}, the year the Order decided that a crossing should have walls. The decision was reversed the next spring. Nobody told the bridge."),
('CB5',['covered bridge'],"Every bridge in the {reach} was asked once what it carried. {name} said: weather, mostly. The Order wrote this down as the correct answer and stopped asking the others."),
('CB6',['covered bridge'],"The Order's surveyor spent a winter inside {name} measuring the dark. {Age} later, the dark has not changed by an inch. The Order counts this among its few successes."),
# bridges
('B1',['bridge'],"The wardens of the {reach} treated {name} as a sentence with water for a full stop. You cross it to finish the thought."),
('B2',['bridge'],"When {name} opened in {year}, the Order sent nobody to the ceremony. It sent a walker the next morning, to see whether the bridge still worked with no one watching. It did."),
('B3',['bridge'],"Every crossing in the {reach} owes the Order one honest footstep. {name} has paid more than most, and complained less."),
('B4',['bridge'],"{name} has held its span for {age}. The Order thinks well of anything that has stood that long between two banks without taking a side."),
('B5',['bridge'],"The {reach} has more water than bridges, and the Order keeps count of both. {name} is in the second column. Cross it and you are briefly in neither."),
# locks and mills
('L1',['lock'],"{name} raised and lowered boats from about {year}. The Order envied it. It had spent its own life trying to do the same with people, and had less to show."),
('L2',['lock'],"A lock is a room that changes the level of whatever is in it. The wardens of the {reach} came to {name} when they could not make up their minds. Most left a few feet higher."),
('M1',['mill'],"{name} dates from about {year}. The Order measured its own work against the mill's and lost every time: the mill made flour, and the Order made progress, which cannot be weighed."),
('M2',['mill'],"Water in the {reach} was expected to do two jobs: go somewhere, and turn something on the way. The Order sent its idle water to {name} to learn the second."),
# water
('W1',['dam'],"The wardens of the {reach} came to {name} to see which way the water wanted to go. It wanted to go everywhere. The dam disagreed, and has gone on disagreeing."),
('W2',['dam'],"{name} was finished in {year}, and the Order sent a letter of complaint. It came back unopened, and the Order kept it as the best thing it ever wrote about water."),
('F1',['falls'],"Falls are where water stops being careful. The Order sent its most careful wardens to {name} as a punishment. They came back from the {reach} with nothing to report and wet sleeves."),
('S1',['spring'],"A spring has not yet decided what it is for. The wardens of the {reach} came to {name} when they had not decided either, and left with the question still open and their hands cold."),
# open ground
('G1',['park','preserve'],"When the canal was drained, a cup of it was carried to {name} and poured out, and a ring was walked around it until the ground held. It is one of the {reach}'s quieter grounds. It has never asked for more."),
('G2',['park','preserve'],"The Order kept a warden at {short} whose whole duty was to notice when nothing had changed. She filed a report each evening for the {reach}. It was always the same report, and always correct."),
('G3',['park','preserve'],"{name} has been open ground since {year}. The Order thinks that a long time to stay open. Most things it has known closed sooner, and for worse reasons."),
('G4',['park','preserve'],"The wardens of the {reach} used {name} to practice walking with nowhere to be. It is harder than it sounds. Most of them never got the hang of it."),
('G5',['preserve'],"A preserve is ground that has been told to stay as it is. {name} took the instruction seriously. The Order, which has never managed it, comes from all over the {reach} to watch it done properly."),
('G6',['park','preserve'],"The Order asked {short} to keep a little of the Long Water for later. It kept it in the trees, which the Order had not thought of, and the {reach} has been greener for it."),
# town
('T1',['district'],"The Long Water could be heard from {name} at night. When it was drained, the streets missed the sound and did not say so. The wardens of the {reach} walked them slowly in the evenings, to keep them company."),
('T2',['district'],"{name} has kept its shape since about {year}. The Order admires a street that knows its own mind, and walks these end to end now and then to make sure they still do."),
('T3',['district'],"The wardens of the {reach} measured a town by how far you could walk in it before anyone asked where you were going. {name} came out well."),
('T4',['courthouse','hall'],"{name} opened its doors in {year}, and the Order sent a clerk to learn what was decided inside. He stayed on the steps. He said the real decisions were made there, by people deciding whether to go in."),
('T5',['hall','courthouse'],"Every town in the {reach} keeps a hall for arguing. The Order keeps a walk for the same purpose. Its wardens began theirs at {name}, so as to start among professionals."),
('T6',['station'],"{name} has been watching departures since {year}. Everyone who passes through a station has somewhere to be. The wardens came anyway, to stand among the purposeful and borrow some."),
('T7',['station'],"Trains carried off most of what the canal used to carry, and the Order has never quite forgiven them. It makes an exception for {name}, which waited on the {reach} with the patience the water had."),
('T8',['library'],"The wardens came to {name} to read, which the Order allowed, and to be quiet, which it required. They found the second easier here than anywhere else in the {reach}."),
('T9',['museum'],"{name} keeps the {reach}'s things in the order they happened. The Order keeps its own in the order it remembers them. Each thinks the other is doing it wrong."),
('T10',['theater'],"{name} has put on shows since {year}. The Order prefers the quarter hour before the doors open, when the street fills, and considers that the best part of any play."),
('T11',['building','tower'],"{name} went up in {year}, and the Order noted it as a good year for corners. The wardens held that a corner is where a town decides which way to grow, and stood at this one to watch."),
('T12',['building','tower','gate'],"The wardens of the {reach} took their bearings from {name}. You need not climb anything. You need only stand where it can see you."),
('T13',['district'],"The Order never drew a map of {name}. Its wardens learned it one doorway at a time, the way the {reach} learned its river: by going along it, and coming back the same way."),
('T14',['district'],"Each district in the {reach} was asked to keep one thing the same while everything else changed. {name} chose its corners. The Order checks them on its walks and has not yet caught one moving."),
('T15',['district'],"The wardens judged a street by its windows. In {name} they counted the lit ones at dusk, and when the count came out even they called the {reach} in good order and went home."),
('T16',['district','building'],"A wall keeps the day's warmth for an hour after the sun goes. The wardens of the {reach} timed their last walk to pass {name} in that hour, and called it the town paying back what it was lent."),
('T17',['building'],"{name} has stood for {age}. The Order never asks what a building is for, only how long it has been willing to keep the same corner. By that measure it outranks most of the {reach}."),
('T18',['building','hall'],"When {name} went up in {year}, the Order sent no gift. It sent a walker past the door every day for a week, which in the {reach} is the older courtesy."),
('T19',['building','tower','gate'],"A town keeps its height in a few places and lends the rest to the sky. {name} is one of the places the {reach} keeps it. The wardens stop at its foot and look up once, which is all it asks."),
('T20',['hall','courthouse','library','museum'],"The Order keeps no archive. It trusts the {reach} to remember for it, and sends its wardens to {name} now and then to check that it still does."),
('T21',['station','building'],"The canal took people where the water went, and the roads that came after took them where they meant to go. The wardens of the {reach} stand at {name} to decide which they prefer, and change their answer every time."),
('T22',['district','building','hall'],"Some places in the {reach} were built to be looked at and some to be used. The wardens could never settle which {name} was. They did both, to be safe."),
]
BANNED=r"\b(ancient|mystic|mystical|whisper\w*|secret\w*|realm|tapestry|journey|embark|delve|timeless|echo\w*|beckon\w*|ethereal|arcane|shroud\w*|enigma\w*|testament|nestled|unveil\w*|tale as old|since time|legend has it|it is said|treasure|hidden|buried|dig|climb up|trespass|after dark|at midnight)\b"
