from common import *
BEATS=[
head("e Today: checking in at a hotel.",'チェックイン~check-in~y'),
cl("e Kara means from, and made means until.|n しちじから くじまで です。","しちじ から くじ まで~from 7 to 9~g"),
cl("e Nights take haku, and floors take kai. Some sounds change.|n いっぱく。|n にはく。|n ごかい。","いっぱく~1 night~b|にはく~2 nights~g|ごかい~5th floor~o"),
cl("e To ask someone to tell you something:|n ワイファイの パスワードを おしえて ください。","ワイファイの パスワードを おしえて ください~Please tell me the Wi-Fi password.~p"),
cl("e Staff add a polite o to your things. You do not use it about yourself.|n おなまえ。|n おへや。","お なまえ~your name~y|お へや~your room~y"),
*dialogue('hotel-check-in'),
q("How do you ask for check-in?","Check-in, please.","チェックインを おねがいします。","chekkuin o onegaishimasu"),
q("How do you say: from eight to ten?","from 8 to 10","はちじから じゅうじまで","hachiji kara juuji made"),
end(),
]
