from dsl import *
BEATS=[
intro("e Today: polite questions.","Vous ?~you, politely~o"),
cl("e With a new neighbour, use the polite word for you.|n Vous habitez ici ?","Vous habitez ici ?~Do you live here?~g"),
cl("e The word order does not change. Just let your voice rise.|n Vous habitez ici.|n Vous habitez ici ?","Vous habitez ici.~statement~w|Vous habitez ici ?~question · voice up~y"),
cl("e To offer help:|n Vous voulez que je vous aide ?","Vous voulez que je vous aide ?~Would you like me to help?~b"),
*dialogue('new-neighbor'),
q("Ask a stranger: do you live here?","Do you live here?","Vous habitez ici ?"),
q("Ask politely: do you speak English?","Do you speak English?","Vous parlez anglais ?"),
outro(),
]
