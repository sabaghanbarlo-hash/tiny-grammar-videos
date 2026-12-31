from common import *
BEATS=[
head("e Today: a shared hobby.","おんがく~ongaku · music~y"),
cl("e The thing you like takes ga.|n おんがくが すきです。","おんがくが すきです~ongaku ga suki desu;I like music.~g"),
cl("e For too, use mo.|n わたしも おんがくが すきです。","わたしも~watashi mo;me too~b"),
cl("e Then invite.|n いっしょに うたいませんか。","いっしょに うたいませんか~issho ni utaimasen ka;Shall we sing together?~o"),
*dialogue('a-shared-hobby'),
q("How do you say: I like movies?","I like movies.","えいがが すきです。","eiga ga suki desu"),
q("How do you say: I like movies too?","I like movies too.","わたしも えいがが すきです。","watashi mo eiga ga suki desu"),
end(),
]
