from common import *
BEATS=[
head("e Today: people, and names.","かぞく · ともだち~family · friends~y"),
cl("e Family and friends.|n ともだち。|n かぞく。|n はは。|n ちち。","ともだち~friend~g|かぞく~family~y|はは~my mother~p|ちち~my father~b"),
cl("e Mark the topic with wa and finish with desu.|n わたしの なまえは アレックスです。","わたしの なまえは アレックスです~My name is Alex.~g"),
cl("e Ask politely for a name with an extra o.|n おなまえは なんですか。","おなまえは なんですか~What is your name?~o"),
*dialogue('people'),
q("How do you say: my friend is a student?","My friend is a student.","ともだちは がくせいです。","tomodachi wa gakusei desu"),
q("How do you ask: is that man a teacher?","Is that man a teacher?","あの おとこのひとは せんせいですか。","ano otoko no hito wa sensei desu ka"),
end(),
]
