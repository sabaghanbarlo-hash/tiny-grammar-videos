from dsl import *
BEATS=[
intro("e Today: counting things.","un → dix~1 → 10~y"),
cl("e The numbers.|n Un, deux, trois, quatre, cinq.|n Six, sept, huit, neuf, dix.","1 un · 2 deux · 3 trois · 4 quatre · 5 cinq~~g/6 six · 7 sept · 8 huit · 9 neuf · 10 dix~~b"),
cl("e Put the number before the noun.|n Il y a trois marches.|n Je vois cinq vélos.","Il y a trois marches.~There are three steps.~o/Je vois cinq vélos.~I see five bikes.~p"),
cl("e Before a vowel, the silent letter wakes up.|n Deux amis.","deux‿amis~DUH-za-MEE~y"),
*dialogue('numbers-1-to-10'),
q("How do you say: three friends?","three friends","Trois amis."),
q("How do you say: there are two books?","There are two books.","Il y a deux livres."),
outro(),
]
