from dsl import *
BEATS=[
intro("e Today: offering something.","Tu veux… ?~Do you want…?~y"),
cl("e With a friend, name what you offer after this.|n Tu veux un café ?|n Tu veux un thé ?","Tu veux un café ?~a coffee?~g|Tu veux un thé ?~a tea?~b"),
cl("e To accept or refuse:|n Oui, je veux bien.|n Non, merci.","Oui, je veux bien.~Yes, I’d love to.~g|Non, merci.~No, thank you.~p"),
cl("e Politely:|n Vous voulez un café ?","Vous voulez un café ?~polite~o"),
*dialogue('meet-my-friend'),
q("Offer a friend a tea.","Would you like a tea?","Tu veux un thé ?"),
q("How do you refuse politely?","No, thank you.","Non, merci."),
outro(),
]
