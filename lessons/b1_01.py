from dsl import *
BEATS=[
intro("e Today: telling the story of your life.",'ma vie~my life~y'),
cl("e For the events that moved your life forward, use the compound past.|n Je suis né en deux mille six.|n J'ai quitté la maison.","Je suis né en 2006.~I was born in 2006.~g/J'ai quitté la maison.~I left home.~b"),
cl("e For what was going on around them, use the imperfect.|n Nous habitions dans un village.|n Je travaillais le soir.","Nous habitions dans un village.~We lived in a village.~o/Je travaillais le soir.~I worked evenings.~p"),
cl("e Being born takes to be, and agrees. Growing up takes to have.|n Elle est née à Paris.|n J'ai grandi à Lyon.","Elle est née à Paris.~She was born in Paris.~p/J'ai grandi à Lyon.~I grew up in Lyon.~g"),
cl("e For a year or a month, one short word. For an exact day, the word the.|n En mai.|n Le trois mars.","en 2006 · en mai~in 2006 · in May~b/le 3 mars~on 3 March~o"),
cl("e For your age at the time, and for how long ago:|n À seize ans.|n Il y a dix ans.","à seize ans~at sixteen~y|il y a dix ans~ten years ago~g"),
*dialogue('the-story-of-my-life'),
q("A woman says: I was born in Lyon. How?","I was born in Lyon.","Je suis née à Lyon."),
q("How do you say: at eighteen, I left home?","At 18, I left home.","À dix-huit ans, j'ai quitté la maison."),
q("How do you say: we lived in a village, back then?","We used to live in a village.","Nous habitions dans un village."),
outro(),
]
