from dsl import *
BEATS=[
intro("e Today: how to say your name.","Je m’appelle~My name is~g"),
cl("e French says: I call myself. Before a vowel, me loses its E.|n Je m'appelle Marinette.|n Tu t'appelles Adrien.","je m'appelle~I’m called~g|tu t'appelles~you’re called~b"),
cl("e Politely, the word you appears twice.|n Vous vous appelez comment ?","Vous vous appelez comment ?~What’s your name?~o"),
*dialogue('a-first-hello'),
q("How do you say: my name is Adrien?","My name is Adrien.","Je m'appelle Adrien."),
q("Ask someone politely for their name.","What’s your name?","Vous vous appelez comment ?"),
outro(),
]
