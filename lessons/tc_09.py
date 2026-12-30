from dsl import *
BEATS=[
intro("e Today: saying goodbye until later.","À bientôt !~See you soon!~y"),
cl("e Start with the word for until, then say when.|n À bientôt.|n À demain.","À bientôt.~See you soon.~g|À demain.~See you tomorrow.~b"),
cl("e Two more.|n À tout à l'heure.|n À la semaine prochaine.","À tout à l'heure.~See you later today.~o|À la semaine prochaine.~See you next week.~p"),
*dialogue('saying-goodbye'),
q("How do you say: see you tomorrow?","See you tomorrow.","À demain."),
q("How do you say: see you next week?","See you next week.","À la semaine prochaine."),
outro(),
]
