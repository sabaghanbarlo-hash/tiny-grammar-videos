from common import *
BEATS=[
head("e Today: asking about studies, and inviting.","いっしょに~issho ni · together~y"),
cl("e The thing you study takes this particle, said like o.|n にほんごを べんきょうしますか。","にほんごを べんきょうしますか~nihongo o benkyou shimasu ka;Do you study Japanese?~g"),
cl("e To invite someone politely, ask with the negative.|n いっしょに はなしませんか。|e Accept like this.|n いいですね。","いっしょに はなしませんか~issho ni hanashimasen ka;Won’t you talk with me?~b|いいですね~ii desu ne;Sounds good.~y"),
*dialogue('at-the-language-exchange'),
q("How do you ask: do you study English?","Do you study English?","えいごを べんきょうしますか。","eigo o benkyou shimasu ka"),
q("Invite someone to study together.","Shall we study together?","いっしょに べんきょうしませんか。","issho ni benkyou shimasen ka"),
end(),
]
