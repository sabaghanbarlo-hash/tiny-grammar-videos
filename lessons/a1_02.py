from dsl import *
BEATS=[
intro("e Today: your nationality, where you are from, and where you live.",'Tu es d\u2019où ?~Where are you from?~y'),
cl("e For a woman, most nationalities add an E, and you hear a new sound.|n Français. Française.|n Espagnol. Espagnole.","français → française~French~g/espagnol → espagnole~Spanish · same sound~b"),
cl("e Endings in I E N double the N.|n Italien. Italienne.|e Nationalities take a small letter.","italien → italienne~Italian~p"),
cl("e To say where you are from:|n Je suis de Paris.|n Je suis d'Italie.","Je suis de Paris.~I’m from Paris.~g/Je suis d'Italie.~d’ before a vowel~o"),
cl("e To say where you live, a city takes this.|n J'habite à Lyon.|e A feminine country takes this.|n J'habite en France.|e And a masculine country takes this.|n J'habite au Canada.","J'habite à Lyon.~city~b/J'habite en France.~feminine country~p/J'habite au Canada.~masculine country~o"),
*dialogue('nationality-and-home'),
q("A woman says she is Italian. How?","I’m Italian.","Je suis italienne."),
q("How do you say: I live in France?","I live in France.","J'habite en France."),
q("Ask a friend where they are from.","Where are you from?","Tu es d'où ?"),
outro(),
]
