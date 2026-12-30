from dsl import *
BEATS=[
intro("e Today: the past before the past. In English: had done.",'j’avais mangé~I had eaten~y'),
cl("e Take the imperfect of to have, then the past form.|n J'avais mangé.|n Tu avais fini.","j'avais mangé~I had eaten~g|tu avais fini~you had finished~b"),
cl("e Verbs that use to be in the past still use it here.|n Il était parti.|n Elles étaient sorties.|n Je m'étais levé.","il était parti~he had left~o|elles étaient sorties~they had gone out~p/je m'étais levé~I had got up~g"),
cl("e It marks what happened first.|n Quand je suis arrivée, le train était parti.","le train était parti~1. first~o|je suis arrivée~2. then~g/Quand je suis arrivée, le train était parti.~The train had left when I arrived.~w"),
cl("e It often gives the reason.|n J'étais en retard parce que j'avais raté le bus.","J'étais en retard parce que j'avais raté le bus.~I was late because I had missed the bus.~b"),
*dialogue('what-had-happened'),
q("How do you say: he had already left?","He had already left.","Il était déjà parti."),
q("How do you say: I had forgotten?","I had forgotten.","J'avais oublié."),
q("How do you say: we had arrived?","We had arrived.","Nous étions arrivés."),
outro(),
]
