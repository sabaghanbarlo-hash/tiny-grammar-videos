from common import *
BEATS=[
head("e Today: asking who, where and when.","どこ · だれ · いつ~where · who · when~y"),
cl("e Put the question word where the answer would go, then add ka.|n えきは どこですか。|n あのひとは だれですか。|n いつですか。","えきは どこですか~Where is the station?~g|あのひとは だれですか~Who is that person?~b|いつですか~When is it?~o"),
cl("e These two words must be followed by a noun.|n このほん。|n そのひと。","この ほん~this book~g|その ひと~that person~b"),
*dialogue('question-words-and-polite-phrases'),
q("How do you ask: where is the toilet?","Where is the toilet?","トイレは どこですか。","toire wa doko desu ka"),
q("How do you say: that person?","that person","そのひと","sono hito"),
end(),
]
