from dsl import *
BEATS=[
intro("e Today: saying your name, and choosing the right word for you.",'Je m\u2019appelle…~My name is…~g'),
cl("e French has two words for you. With friends, family and children:|n Tu.|e With strangers, older people, or a group:|n Vous.",'tu~one person you know well~b|vous~polite, or a group~o'),
cl("e To give your name, French says: I call myself.|n Je m'appelle Marinette.|n Tu t'appelles Adrien.|n Il s'appelle Paul.","je m'appelle~my name is~g|tu t'appelles~your name is~b|il s'appelle~his name is~o"),
x('street',"e To ask a friend:|f Comment tu t'appelles ?|e To ask politely:|n Comment vous appelez-vous ?","Comment tu t'appelles ?~friendly~b/Comment vous appelez-vous ?~polite~o",friend='Adrien'),
cl("e In a relaxed chat, you can simply say this.|n Moi, c'est Marinette.","Moi, c'est Marinette.~I’m Marinette.~y"),
cl("e Nice to meet you. A woman writes an extra E, but it sounds exactly the same.|n Enchantée.|f Enchanté.",'Enchantée~written by a woman~p|Enchanté~written by a man~b',expr='surprised'),
*dialogue('my-name-is'),
q("Ask a friend their name.","What’s your name?","Comment tu t'appelles ?"),
q("How do you say: my name is Paul?","My name is Paul.","Je m'appelle Paul."),
q("Ask a stranger their name, politely.","What’s your name? (polite)","Comment vous appelez-vous ?"),
outro(),
]
