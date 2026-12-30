from dsl import *
BEATS=[
intro("e Today: asking a friend if they want to do something.","Tu veux + verb~Do you want to…?~y"),
cl("e After you want, use the dictionary form of the verb.|n Tu veux parler ?|n Tu veux donner le numéro ?","Tu veux parler ?~Do you want to talk?~g|Tu veux donner le numéro ?~give the number?~b"),
cl("e French phone numbers are said two digits at a time.|n Zéro six, douze, trente.","06 · 12 · 30~zéro six, douze, trente~o"),
*dialogue('exchanging-numbers'),
q("Ask a friend if they want to talk.","Do you want to talk?","Tu veux parler ?"),
q("Say the pair: twelve.","12","Douze."),
outro(),
]
