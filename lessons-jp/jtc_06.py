from common import *
BEATS=[
head("e Today: likes and invitations.","すき~suki · like~y"),
cl("e The thing you like takes ga.|n おちゃが すきですか。","おちゃが すきですか~ocha ga suki desu ka;Do you like tea?~g"),
cl("e Invite with the negative question. Suggest with let’s.|n コーヒーを のみませんか。|n いっしょに のみましょう。","コーヒーを のみませんか~koohii o nomimasen ka;Would you like a coffee?~b|いっしょに のみましょう~issho ni nomimashou;Let’s drink together.~o"),
*dialogue('meeting-a-friend-s-friend'),
q("How do you ask: do you like coffee?","Do you like coffee?","コーヒーが すきですか。","koohii ga suki desu ka"),
q("How do you say: let's eat together?","Let’s eat together.","いっしょに たべましょう。","issho ni tabemashou"),
end(),
]
