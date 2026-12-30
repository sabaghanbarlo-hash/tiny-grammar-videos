from dsl import *
BEATS=[
intro("e Today: talking about languages.","parler~to speak~y"),
cl("e Put the language right after the verb. No word for the is needed.|n Je parle français.|n Je parle anglais.","Je parle français.~I speak French.~g|Je parle anglais.~I speak English.~b"),
cl("e To say a little:|n Je parle un peu italien.","Je parle un peu italien.~I speak a little Italian.~o"),
cl("e To ask, raise your voice.|n Tu parles français ?","Tu parles français ?~Do you speak French?~y"),
*dialogue('what-languages-do-you-speak'),
q("How do you say: I speak a little French?","I speak a little French.","Je parle un peu français."),
q("Ask a friend: do you speak English?","Do you speak English?","Tu parles anglais ?"),
outro(),
]
