from common import *
BEATS=[
head("e Today: your first describing words.","いい · おおきい~good · big~y"),
cl("e These end in i.|n おおきい。|n ちいさい。|n たかい。|n やすい。","おおきい~big~g|ちいさい~small~b|たかい~expensive~p|やすい~cheap~o"),
cl("e They can go before a noun.|n あたらしい みせ。","あたらしい みせ~a new shop~g"),
cl("e Or end the sentence with desu.|n この ほんは たかいです。","この ほんは たかいです~This book is expensive.~b"),
*dialogue('first-adjectives'),
q("How do you say: it is a small dog?","It’s a small dog.","ちいさい いぬです。","chiisai inu desu"),
q("How do you say: Japanese is fun?","Japanese is fun.","にほんごは たのしいです。","nihongo wa tanoshii desu"),
end(),
]
