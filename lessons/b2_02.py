from dsl import *
BEATS=[
intro("e Today: talking about people without overgeneralising.",'pas forcément~not necessarily~y'),
cl("e Soften a claim with: to tend to.|n On a tendance à exagérer.|n La plupart des gens sont nuancés.","On a tendance à exagérer.~We tend to exaggerate.~g/La plupart des gens sont nuancés.~Most people are nuanced.~b"),
cl("e Contrast two groups.|n Certains râlent, d'autres pas du tout.","Certains râlent, d'autres pas du tout.~Some grumble, others not at all.~o"),
cl("e Correct yourself.|n Pas toujours.|n Pas forcément.|n Loin de là.","pas toujours~not always~b|pas forcément~not necessarily~g|loin de là~far from it~p"),
cl("e With not a single, keep the short negative word before the verb.|n Aucun peuple ne correspond à son cliché.","Aucun peuple ne correspond à son cliché.~No people matches its cliché.~p"),
cl("e Each one and everyone are singular. Several is plural.|n Chacun a ses habitudes.|n Tout le monde parle vite.|n Plusieurs études le montrent.","chacun a~each one has~g|tout le monde parle~everyone speaks~b/plusieurs études montrent~several studies show~o",expr='surprised'),
*dialogue('stereotypes-and-identity'),
q("How do you say: not necessarily?","not necessarily","Pas forcément."),
q("How do you say: everyone speaks fast?","Everyone speaks fast.","Tout le monde parle vite."),
q("How do you say: each one has his habits?","Each one has his habits.","Chacun a ses habitudes."),
outro(),
]
