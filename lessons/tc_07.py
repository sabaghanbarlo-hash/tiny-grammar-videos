from dsl import *
BEATS=[
intro("e Today: two verbs together.","Je peux entrer ?~May I come in?~y"),
cl("e After can or want, the second verb keeps its dictionary form. There is no word for to.|n Je peux entrer ?|n Vous voulez entrer ?","Je peux entrer ?~May I come in?~g|Vous voulez entrer ?~Would you like to come in?~b"),
cl("e It works with any verb.|n Je veux apprendre.|n Tu peux répéter ?","Je veux apprendre.~I want to learn.~o|Tu peux répéter ?~Can you repeat?~p"),
*dialogue('meeting-the-host'),
q("Ask if you may come in.","May I come in?","Je peux entrer ?"),
q("How do you say: I want to learn?","I want to learn.","Je veux apprendre."),
outro(),
]
