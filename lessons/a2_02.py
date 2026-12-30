from dsl import *
BEATS=[
intro("e Today: saying how long.",'depuis · il y a · pendant~since · ago · for~y'),
cl("e If something started in the past and is still true, use the present tense with this word.|n J'habite ici depuis deux ans.","J'habite ici depuis deux ans.~I have lived here for two years.~g"),
cl("e It works with a length of time or a starting point.|n Depuis trois mois.|n Depuis lundi.","depuis trois mois~for three months~b|depuis lundi~since Monday~o"),
cl("e For how long ago, use this phrase with the past.|n Je suis arrivée il y a quatre jours.","Je suis arrivée il y a quatre jours.~I arrived four days ago.~p"),
cl("e For something that lasted and is now over:|n J'ai vécu à Paris pendant deux ans.","J'ai vécu à Paris pendant deux ans.~I lived in Paris for two years.~o"),
cl("e Compare the three.|n Depuis.|n Il y a.|n Pendant.","depuis~still true~g|il y a~ago~p|pendant~it is over~o",expr='thinking'),
*dialogue('how-long-have-you-lived-here'),
q("How do you say: I have worked here for a year?","I've worked here for a year.","Je travaille ici depuis un an."),
q("How do you say: he left an hour ago?","He left an hour ago.","Il est parti il y a une heure."),
q("How do you say: I studied for six months, and stopped?","I studied for six months.","J'ai étudié pendant six mois."),
outro(),
]
