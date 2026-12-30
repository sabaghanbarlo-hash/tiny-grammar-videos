from dsl import *
BEATS=[
intro("e Today: the past tense of movement.",'je suis arrivée~I arrived~y'),
cl("e Most verbs build the past with to have. A small group of coming and going verbs uses to be.|n Je suis allée.|n Il est venu.|n Nous sommes partis.","je suis allée~I went~g|il est venu~he came~b|nous sommes partis~we left~o"),
cl("e The same group includes these.|n Arriver, partir, entrer, sortir.|n Monter, descendre, rester, rentrer.|n Naître, mourir.","arriver · partir · entrer · sortir~arrive · leave · enter · go out~g/monter · descendre · rester · rentrer~go up · go down · stay · return~b/naître · mourir~be born · die~p"),
cl("e With to be, the past form agrees, like a describing word.|n Il est arrivé.|n Elle est arrivée.|n Elles sont parties.","arrivé~he~b|arrivée~she · same sound~p|parties~they, women~o"),
cl("e Careful. If a thing follows the verb directly, these verbs switch to to have.|n Je suis sortie.|n J'ai sorti le chien.","Je suis sortie.~I went out.~g/J'ai sorti le chien.~I took the dog out.~o",expr='surprised'),
cl("e Already goes in the middle. For not yet, use this pair around the first verb.|n Il est déjà parti.|n Je ne suis pas encore arrivée.","Il est déjà parti.~He has already left.~b/Je ne suis pas encore arrivée.~I haven't arrived yet.~p"),
*dialogue('arriving-in-a-new-city'),
q("A woman says she arrived. How?","I arrived.","Je suis arrivée."),
q("How do you say: we left yesterday?","We left yesterday.","Nous sommes partis hier."),
q("How do you say: he has not arrived yet?","He hasn't arrived yet.","Il n'est pas encore arrivé."),
outro(),
]
