from common import *
BEATS=[
head("e Today: introducing yourself.","じこしょうかい~jikoshoukai · self introduction~y"),
cl("e Give your name with this pattern.|n わたしは ミカ です。|e You can also drop the first part.|n ミカ です。","わたしは ミカ です~watashi wa Mika desu;I am Mika.~g|ミカ です~Mika desu;I’m Mika.~b"),
cl("e For a question, add one sound to the end.|n がくせい ですか。","がくせい ですか~gakusei desu ka;Are you a student?~o"),
*dialogue('first-introductions'),
q("How do you say: I am Alex?","I am Alex.","わたしは アレックス です。","watashi wa Arekkusu desu"),
q("How do you ask: are you a student?","Are you a student?","がくせい ですか。","gakusei desu ka"),
end(),
]
