from common import *
BEATS=[
head("e Today: greetings from morning to night.",'あいさつ~aisatsu · greetings~y'),
cl("e In the morning, with friends:|n おはよう。|e Politely:|n おはよう ございます。","おはよう~ohayou · casual~b|おはよう ございます~ohayou gozaimasu · polite~g"),
cl("e Later in the day, then in the evening.|n こんにちは。|n こんばんは。|e The last character is written ha, but said wa.","こんにちは~konnichiwa · hello~y|こんばんは~konbanwa · good evening~o"),
cl("e For saying goodbye until tomorrow, and for going to bed.|n また あした。|n おやすみなさい。","また あした~mata ashita · see you tomorrow~g|おやすみなさい~oyasuminasai · good night~p"),
cl("e This one word can mean excuse me, sorry, or even thank you.|n すみません。","すみません~sumimasen · excuse me · sorry~y"),
cl("e Thank you, casual and polite.|n ありがとう。|n ありがとう ございます。","ありがとう~arigatou · casual~b|ありがとう ございます~polite~g"),
*dialogue('greetings-through-the-day'),
q("It is morning. Greet your teacher.","Good morning! (polite)","おはよう ございます。","ohayou gozaimasu"),
q("Get a stranger’s attention politely.","Excuse me.","すみません。","sumimasen"),
end(),
]
