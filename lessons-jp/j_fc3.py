from common import *
BEATS=[
head("e Today: numbers, ages and phone numbers.",'すうじ~suuji · numbers~y'),
cl("e Above ten, build the number. Ten one is eleven. Two tens is twenty.|n じゅういち。|n にじゅう。|n にじゅうご。","じゅういち~11 = 10+1~g|にじゅう~20 = 2×10~b|にじゅうご~25~o"),
cl("e Some hundreds change their sound.|n ひゃく。|n さんびゃく。|n ろっぴゃく。|n はっぴゃく。","ひゃく~100~g|さんびゃく~300~p|ろっぴゃく~600~p|はっぴゃく~800~p",expr='surprised'),
cl("e For age, add sai.|n ごさい。|e Twenty years old is special.|n はたち。","ご さい~5 years old~b|はたち~20 years old~y"),
cl("e To ask a friend their age:|n なんさい ですか。","なんさい ですか~How old are you?~o"),
cl("e For phone numbers, say each digit, and link the groups with no.|n ゼロ はち ゼロ の いち に さん よん。","ゼロ はち ゼロ の いち に さん よん~080-1234~g"),
cl("e Add ne to share a feeling.|n おなじ ですね。","おなじ です ね~It’s the same, isn’t it!~p"),
*dialogue('numbers-and-counting'),
q("How do you say thirty five?","35","さんじゅうご","sanjuugo"),
q("How do you say: I am twenty?","I’m twenty.","はたち です。","hatachi desu"),
end(),
]
