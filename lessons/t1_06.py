from dsl import *
BEATS=[
intro("e Today: the word for the, with time words.","le · la~the~y"),
cl("e Masculine and feminine each have their own.|n Le matin.|n La semaine.","le matin~the morning~b|la semaine~the week~p"),
cl("e Before a vowel or silent H, both shrink.|n L'après-midi.|n L'heure.","l'après-midi~the afternoon~g|l'heure~the hour~o"),
cl("e With a time word, the can mean every.|n Le matin, je lis.","Le matin, je lis.~In the mornings, I read.~y"),
*dialogue('time-words'),
q("How do you say: the week?","the week","La semaine."),
q("How do you say: in the evenings, I read? Evening is le soir.","In the evenings I read.","Le soir, je lis."),
outro(),
]
