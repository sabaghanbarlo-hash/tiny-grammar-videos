from common import *
BEATS=[
head("e Today: saying where you are going, and meeting again.","また~mata · again~y"),
cl("e The particle of direction is written he, but said e.|n どこへ いきますか。","どこへ いきますか~doko e ikimasu ka;Where are you going?~g"),
cl("e Suggest a time and place to meet.|n らいしゅう、えきで あいませんか。","らいしゅう えきで あいませんか~raishuu eki de aimasen ka;Shall we meet at the station next week?~b"),
*dialogue('see-you-again'),
q("How do you ask: where are you going?","Where are you going?","どこへ いきますか。","doko e ikimasu ka"),
q("How do you say: shall we meet tomorrow?","Shall we meet tomorrow?","あした あいませんか。","ashita aimasen ka"),
end(),
]
