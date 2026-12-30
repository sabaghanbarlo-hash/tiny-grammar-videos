from dsl import *
BEATS=[
intro("e Today: talking about what is about to happen.","aller + verb~going to~y"),
cl("e Use the verb to go, then a second verb in its dictionary form.|n Je vais parler.|n Tu vas voir.|n On va prendre un café.","je vais parler~I’m going to speak~g|tu vas voir~you’ll see~b/on va prendre un café~we’re going to have a coffee~o"),
cl("e The plural forms.|n Nous allons, vous allez, ils vont.","nous allons · vous allez · ils vont~we · you · they go~p"),
cl("e For not, wrap only the first verb.|n Je ne vais pas sortir.","Je ne vais pas sortir.~I’m not going to go out.~y"),
*dialogue('first-verbs'),
q("How do you say: I am going to eat?","I’m going to eat.","Je vais manger."),
q("How do you say: we are going to do it, using on?","We’re going to do it.","On va le faire."),
outro(),
]
