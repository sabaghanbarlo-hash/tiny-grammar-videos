from common import *
BEATS=[
head("e Today: talking about work.","しごと~shigoto · work~y"),
cl("e Ask about someone’s job.|n しごとは なんですか。","しごとは なんですか~shigoto wa nan desu ka;What’s your job?~g"),
cl("e The place where you do something takes de.|n かいしゃで はたらいています。","かいしゃで はたらいています~kaisha de hataraite imasu;I work at a company.~b"),
cl("e Ask if it is busy.|n せんせいの しごとは いそがしいですか。","いそがしい ですか~isogashii desu ka;Is it busy?~o"),
*dialogue('what-do-you-do'),
q("How do you say: I work at a school?","I work at a school.","がっこうで はたらいています。","gakkou de hataraite imasu"),
q("How do you ask: what is your job?","What’s your job?","しごとは なんですか。","shigoto wa nan desu ka"),
end(),
]
