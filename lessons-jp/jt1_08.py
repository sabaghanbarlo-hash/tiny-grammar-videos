from common import *
BEATS=[
head("e Today: states that continue.","ています~ongoing state~y"),
cl("e Some verbs describe a state with this ending.|n とうきょうに すんでいます。|n ノートを もっています。","とうきょうに すんでいます~I live in Tokyo.~g|ノートを もっています~I have a notebook.~b"),
cl("e More verbs.|n ほんを よみます。|n おんがくを ききます。|n えきで まちます。","よみます~read~g|ききます~listen~b|まちます~wait~o"),
*dialogue('everyday-verbs-2'),
q("How do you say: I live in Kyoto?","I live in Kyoto.","きょうとに すんでいます。","Kyouto ni sunde imasu"),
q("How do you ask where someone lives?","Where do you live?","どこに すんでいますか。","doko ni sunde imasu ka"),
end(),
]
