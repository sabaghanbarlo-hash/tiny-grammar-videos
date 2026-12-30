from dsl import *
BEATS=[
intro("e Today: saying where you come from.","venir de~to come from~y"),
cl("e Ask a friend like this.|n Tu viens d'où ?","Tu viens d'où ?~Where are you from?~y"),
cl("e The short word changes with the country.|n Je viens de France.|n Je viens du Canada.|n Je viens d'Italie.|n Je viens des États-Unis.","de France~feminine~p|du Canada~masculine~b/d'Italie~before a vowel~g|des États-Unis~plural~o"),
*dialogue('where-are-you-from'),
q("How do you say: I come from Canada?","I come from Canada.","Je viens du Canada."),
q("Ask a friend where they are from.","Where are you from?","Tu viens d'où ?"),
outro(),
]
