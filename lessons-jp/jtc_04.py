from common import *
BEATS=[
head("e Today: asking which country.","くに~kuni · country~y"),
cl("e Ask which country like this.|n どこの くにから きましたか。","どこの くにから きましたか~doko no kuni kara kimashita ka;Which country are you from?~g"),
cl("e Answer with the country.|n にほんから きました。|n アメリカから きました。","にほんから きました~I’m from Japan.~b|アメリカから きました~I’m from America.~o"),
*dialogue('names-and-countries'),
q("How do you say: I am from Canada?","I’m from Canada.","カナダから きました。","Kanada kara kimashita"),
q("How do you ask which country?","Which country?","どこの くに ですか。","doko no kuni desu ka"),
end(),
]
