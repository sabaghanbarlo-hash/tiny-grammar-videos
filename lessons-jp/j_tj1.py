from common import *
BEATS=[
head("e Today: getting around by train.",'えき~eki · station~y'),
cl("e Put your destination before made. It means as far as.|n とうきょうまで。|n とうきょうまで いくら ですか。","とうきょう まで~to Tokyo~g/とうきょう まで いくら ですか~How much to Tokyo?~b"),
cl("e Platforms are a number plus bansen.|n いちばんせん。|n さんばんせん。|n なんばんせん ですか。","いちばんせん~platform 1~g|さんばんせん~platform 3~b/なんばんせん ですか~Which platform?~o"),
cl("e To ask what time it leaves:|n なんじに でますか。","なんじ に でますか~What time does it leave?~p"),
cl("e For local trains, a tap card is easiest. For long trips you buy a ticket.|n きっぷ。","きっぷ~kippu · ticket~y"),
*dialogue('at-the-station'),
q("How do you ask the price to Kyoto?","How much to Kyoto?","きょうとまで いくら ですか。","kyouto made ikura desu ka"),
q("How do you ask which platform?","Which platform?","なんばんせん ですか。","nanbansen desu ka"),
end(),
]
