from dsl import *
BEATS=[
intro("e Today: saying no.","ne … pas~not~y"),
cl("e Wrap the verb with two words.|n Je ne veux pas de pain.|n Je ne parle pas français.","Je ne veux pas de pain.~I don’t want bread.~g|Je ne parle pas français.~I don’t speak French.~b"),
cl("e After not, the word for some becomes de.|n Du pain. Pas de pain.","du pain → pas de pain~some bread → no bread~p"),
cl("e Before a vowel, the first word shortens.|n Je n'ai pas faim.","Je n'ai pas faim.~I’m not hungry.~o"),
*dialogue('little-words'),
q("How do you say: I don't want coffee?","I don’t want coffee.","Je ne veux pas de café."),
q("How do you say: I am not ready?","I’m not ready.","Je ne suis pas prêt."),
outro(),
]
