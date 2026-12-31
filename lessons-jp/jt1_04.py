from common import *
BEATS=[
head("e Today: time words.","きょう · あした · きのう~today · tomorrow · yesterday~y"),
cl("e The three days.|n きょう。|n あした。|n きのう。","きょう~today~g|あした~tomorrow~b|きのう~yesterday~o"),
cl("e Make one the topic with wa.|n きょうは げつようびです。","きょうは げつようびです~Today is Monday.~g"),
cl("e Or just drop it in before the verb, with no particle.|n あした いきます。","あした いきます~I’ll go tomorrow.~b"),
*dialogue('time-words'),
q("How do you say: it was rainy yesterday?","It rained yesterday.","きのうは あめでした。","kinou wa ame deshita"),
q("How do you ask what time it is now?","What time is it now?","いま なんじですか。","ima nanji desu ka"),
end(),
]
