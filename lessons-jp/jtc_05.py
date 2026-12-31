from common import *
BEATS=[
head("e Today: meeting a neighbour.","となり~tonari · next door~y"),
cl("e Ask about something that happened with the past ending and ka.|n さいきん ひっこしましたか。","さいきん ひっこしましたか~saikin hikkoshimashita ka;Did you move recently?~g"),
cl("e To say where you live:|n となりに すんでいます。","となりに すんでいます~tonari ni sunde imasu;I live next door.~b"),
cl("e For directions, this word means if you do that.|n まっすぐ いくと、みせが あります。","まっすぐ いくと みせが あります~massugu iku to mise ga arimasu;Go straight and there’s a shop.~o"),
*dialogue('a-new-neighbor'),
q("How do you say: I live in Tokyo?","I live in Tokyo.","とうきょうに すんでいます。","Toukyou ni sunde imasu"),
q("How do you ask: did you eat?","Did you eat?","たべましたか。","tabemashita ka"),
end(),
]
