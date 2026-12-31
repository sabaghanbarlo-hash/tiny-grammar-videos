from common import *
BEATS=[
head("e Today: your first words, and two ways to say there is.","いる · ある~there is~y"),
cl("e Start with these pointers.|n これは ほんです。|n それは わたしのです。|n これは なんですか。","これは ほんです~This is a book.~g|それは わたしのです~That is mine.~b|これは なんですか~What is this?~o"),
cl("e For people and animals, use this verb.|n ひとが います。|n いぬが います。","ひとが います~There’s a person.~g|いぬが います~There’s a dog.~b"),
cl("e For things, use this one.|n ほんが あります。","ほんが あります~There’s a book.~o"),
*dialogue('first-10-words'),
q("How do you say: there is a cat?","There is a cat.","ねこが います。","neko ga imasu"),
q("How do you say: there is a car?","There is a car.","くるまが あります。","kuruma ga arimasu"),
end(),
]
