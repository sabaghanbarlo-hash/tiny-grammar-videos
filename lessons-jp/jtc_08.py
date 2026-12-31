from common import *
BEATS=[
head("e Today: how long ago.","まえに~mae ni · ago~y"),
cl("e Put the amount of time before the word for before.|n さんじかん まえに きました。","さんじかん まえに きました~sanjikan mae ni kimashita;I arrived three hours ago.~g"),
cl("e Invite someone with the negative question.|n いっしょに さんぽしませんか。","いっしょに さんぽしませんか~issho ni sanpo shimasen ka;Shall we take a walk?~b"),
*dialogue('when-did-you-get-here'),
q("How do you say: I came two hours ago?","I came two hours ago.","にじかん まえに きました。","nijikan mae ni kimashita"),
q("How do you invite someone to have a meal?","Shall we eat together?","いっしょに しょくじしませんか。","issho ni shokuji shimasen ka"),
end(),
]
