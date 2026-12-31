from common import *
BEATS=[
head("e Today: linking ideas, and saying how much.","でも · とても~but · very~y"),
cl("e Degree words.|n とても おいしいです。|n すこし まちます。|n たくさん あります。","とても~very~g|すこし~a little~b|たくさん~a lot~o"),
cl("e But, and so.|n でも、たかいです。|n だから、いきません。","でも~but~p|だから~so~g"),
cl("e Still and already are a useful pair.|n まだ わかりません。|n もう たべました。","まだ~not yet · still~b|もう~already~o"),
*dialogue('connectors-and-degree-words'),
q("How do you say: but it is a little hot?","But it’s a little hot.","でも、すこし あついです。","demo, sukoshi atsui desu"),
q("How do you say: I already ate?","I already ate.","もう たべました。","mou tabemashita"),
end(),
]
