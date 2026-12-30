from dsl import *
BEATS=[
intro("e Today: describing words.","grand · vieux~big · old~y"),
cl("e They agree with the noun. Often the feminine adds an E.|n Un grand jardin.|n Une grande maison.","un grand jardin~a big garden~b|une grande maison~a big house~p"),
cl("e Some change more.|n Un vieux livre.|n Une vieille maison.","vieux livre~old book~b|vieille maison~old house~p"),
cl("e Big and old come before the noun. Colours come after.|n Une porte verte.","une porte verte~a green door~g"),
*dialogue('first-adjectives'),
q("How do you say: a big house?","a big house","Une grande maison."),
q("How do you say: a green door?","a green door","Une porte verte."),
outro(),
]
