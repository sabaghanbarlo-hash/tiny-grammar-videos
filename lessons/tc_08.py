from dsl import *
BEATS=[
intro("e Today: a friendly introduction.","Et toi ?~And you?~b"),
cl("e Name yourself, then give the question back.|n Je m'appelle Marinette. Et toi ?","Je m'appelle…~My name is…~g|Et toi ?~And you?~b"),
cl("e This little pronoun shortens before a vowel.|n Je m'appelle.|n Tu t'appelles.|n Elle s'appelle Léa.","me → m'~je m'appelle~g|te → t'~tu t'appelles~b|se → s'~elle s'appelle~p"),
*dialogue('a-friendly-introduction'),
q("How do you say: her name is Léa?","Her name is Léa.","Elle s'appelle Léa."),
q("Say your name is Adrien, and ask back.","I’m Adrien. And you?","Je m'appelle Adrien. Et toi ?"),
outro(),
]
