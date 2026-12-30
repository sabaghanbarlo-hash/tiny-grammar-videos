from dsl import *
BEATS=[
intro("e Today: never, very and too.","ne … jamais~never~y"),
cl("e For never, swap the second negative word.|n Je ne viens jamais le dimanche.","Je ne viens jamais le dimanche.~I never come on Sundays.~g"),
cl("e Very, quite, and too much.|n Très bien.|n Assez bien.|n Trop tard.","très~very~b|assez~quite~o|trop~too~p"),
cl("e In relaxed speech the first word often disappears.|n Je sais jamais.","Je sais jamais.~informal: I never know~w"),
*dialogue('degree-words-and-connectors'),
q("How do you say: he never works on Sundays?","He never works on Sundays.","Il ne travaille jamais le dimanche."),
q("How do you say: it is too late?","It’s too late.","C'est trop tard."),
outro(),
]
