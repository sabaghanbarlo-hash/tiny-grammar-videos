from common import *
BEATS=[
head("e Today: your first everyday verbs.","ます~polite verb ending~y"),
cl("e Polite verbs end in masu.|n いきます。|n きます。|n たべます。|n のみます。","いきます~go~g|きます~come~b|たべます~eat~o|のみます~drink~p"),
cl("e The thing acted on takes o.|n みずを のみます。","みずを のみます~I drink water.~g"),
cl("e Add ka to ask.|n まいにち なにを しますか。","まいにち なにを しますか~What do you do every day?~y"),
*dialogue('first-everyday-verbs'),
q("How do you say: I watch a movie?","I watch a movie.","えいがを みます。","eiga o mimasu"),
q("How do you ask: are you going to school today?","Going to school today?","きょう がっこうに いきますか。","kyou gakkou ni ikimasu ka"),
end(),
]
