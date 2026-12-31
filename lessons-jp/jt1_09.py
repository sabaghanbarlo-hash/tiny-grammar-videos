from common import *
BEATS=[
head("e Today: counting from one to ten.","いち → じゅう~1 → 10~y"),
cl("e One to five.|n いち、に、さん、よん、ご。","いち · に · さん · よん · ご~1 2 3 4 5~g"),
cl("e Six to ten.|n ろく、なな、はち、きゅう、じゅう。","ろく · なな · はち · きゅう · じゅう~6 7 8 9 10~b"),
cl("e Counting things or people often changes the word.|n ひとつ。ふたつ。|n ひとり。ふたり。","ひとつ · ふたつ~1 thing · 2 things~o|ひとり · ふたり~1 person · 2 people~p"),
cl("e Some clock times are special.|n よじ。しちじ。くじ。","よじ · しちじ · くじ~4, 7, 9 o’clock~y"),
*dialogue('numbers-one-to-ten'),
q("How do you say: there are two people?","There are two people.","ふたり います。","futari imasu"),
q("How do you say: nine o'clock?","9 o’clock","くじです。","kuji desu"),
end(),
]
