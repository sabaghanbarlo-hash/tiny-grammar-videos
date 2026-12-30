from common import *
BEATS=[
head("e Today: taking a taxi.",'タクシー~takushii · taxi~y'),
cl("e The simplest sentence: the place, made, then please.|n えきまで おねがいします。","えき まで おねがいします~To the station, please.~g"),
cl("e To ask how long it takes:|n どのくらい かかりますか。","どのくらい かかりますか~How long does it take?~b"),
cl("e Add gurai after a number to mean about.|n じゅうごふん ぐらい。|n いくら ぐらい ですか。","じゅうごふん ぐらい~about 15 minutes~o|いくら ぐらい ですか~About how much?~p"),
cl("e Learn these two requests as whole phrases.|n ここで とめて ください。|n まっすぐ いって ください。","ここで とめて ください~Stop here, please.~g/まっすぐ いって ください~Go straight, please.~b"),
*dialogue('taking-a-taxi'),
q("Ask to go to the hotel.","To the hotel, please.","ホテルまで おねがいします。","hoteru made onegaishimasu"),
q("Ask the driver to stop here.","Stop here, please.","ここで とめて ください。","koko de tomete kudasai"),
end(),
]
