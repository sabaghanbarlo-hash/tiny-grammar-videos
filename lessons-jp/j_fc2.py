from common import *
BEATS=[
head("e Today: introducing yourself.",'はじめまして~hajimemashite · nice to meet you~y'),
cl("e Give your name like this. You do not need a word for I.|n アレックス です。","アレックス です~I’m Alex.~g"),
cl("e Say where you came from with this word.|n アメリカから きました。","アメリカ から きました~amerika kara kimashita;I came from America.~b"),
cl("e Add this ending to a country for the person.|n アメリカじん。|n にほんじん。","アメリカ じん~American~b|にほん じん~Japanese person~g"),
cl("e For a question, add one sound.|n がくせい ですか。|e And for too:|n わたしも がくせい です。","がくせい です か~Are you a student?~o/わたし も がくせい です~I’m a student too.~p"),
cl("e End with this pair of phrases.|n よろしく おねがいします。|n こちらこそ。","よろしく おねがいします~pleased to meet you~y|こちらこそ~likewise~g"),
*dialogue('introducing-yourself'),
q("How do you say: I came from Canada?","I came from Canada.","カナダから きました。","kanada kara kimashita"),
q("How do you say: I am a student too?","I’m a student too.","わたしも がくせい です。","watashi mo gakusei desu"),
end(),
]
