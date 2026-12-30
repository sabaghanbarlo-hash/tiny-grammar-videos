from dsl import *
BEATS=[
intro("e Today: saying who you are.","être~to be~y"),
cl("e For I, and for you politely:|n Je suis nouveau dans la classe.|n Vous êtes professeur ?","Je suis nouveau.~I’m new.~g|Vous êtes professeur ?~Are you a teacher?~o"),
cl("e A woman changes the word for new.|n Je suis nouvelle.","nouveau~a man~b|nouvelle~a woman~p"),
cl("e With a job, leave out the word a.|n Je suis étudiant.","Je suis étudiant.~I’m a student.~g"),
*dialogue('first-day-in-class'),
q("A woman says she is new. How?","I’m new.","Je suis nouvelle."),
q("Ask politely: are you a teacher?","Are you a teacher?","Vous êtes professeur ?"),
outro(),
]
