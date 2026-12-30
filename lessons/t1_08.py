from dsl import *
BEATS=[
intro("e Today: a, or the?","un · une · le · la~a · the~y"),
cl("e Use a when it is any one of them, and the when we know which.|n Un livre.|n Le livre.","un livre~a book~g|le livre~the book~b"),
cl("n Une maison.|n La maison.","une maison~a house~g|la maison~the house~b"),
cl("e For several:|n Des livres.|n Les livres.","des livres~some books~o|les livres~the books~p"),
*dialogue('places-and-things'),
q("How do you say: the house?","the house","La maison."),
q("How do you say: some books?","some books","Des livres."),
outro(),
]
