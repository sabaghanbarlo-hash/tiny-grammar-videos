from common import *
BEATS=[
head("e Today: where you came from, and what you want to do.","どこから~doko kara · from where~y"),
cl("e Ask and answer with the word for from.|n どこから きましたか。|n きょうとから きました。","どこから きましたか~doko kara kimashita ka;Where are you from?~g|きょうとから きました~Kyouto kara kimashita;I’m from Kyoto.~b"),
cl("e To say you want to do something, replace masu with tai.|n いきます。|n いきたいです。","いきます~ikimasu · go~w|いきたいです~ikitai desu;I want to go.~o"),
*dialogue('where-are-you-from'),
q("How do you say: I come from Tokyo?","I’m from Tokyo.","とうきょうから きました。","Toukyou kara kimashita"),
q("How do you say: I want to go to Kyoto?","I want to go to Kyoto.","きょうとに いきたいです。","Kyouto ni ikitai desu"),
end(),
]
