from common import *
BEATS=[
head("e Today: saying what is where.","に · が~in · subject~y"),
cl("e Put the place first, with ni, then the thing with ga.|n いえに ほんが あります。","いえに ほんが あります~There’s a book at home.~g"),
cl("e To say where a thing is, start with the thing.|n かいしゃは えきの まえです。","かいしゃは えきの まえです~The company is in front of the station.~b"),
cl("e Some places.|n がっこう。|n えき。|n みせ。","がっこう~school~g|えき~station~o|みせ~shop~p"),
*dialogue('places-and-things'),
q("How do you say: there is a shop at the station?","There’s a shop at the station.","えきに みせが あります。","eki ni mise ga arimasu"),
q("How do you ask: is there a book at home?","Is there a book at home?","いえに ほんが ありますか。","ie ni hon ga arimasu ka"),
end(),
]
