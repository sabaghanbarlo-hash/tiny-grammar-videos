from dsl import *
BEATS=[
intro("e Today: asking questions.","Où ? Quand ? Comment ?~where · when · how~y"),
cl("e The question word usually comes first.|n Où est la boulangerie ?|n Comment tu vas ?|n Pourquoi tu demandes ?","Où est la boulangerie ?~Where is the bakery?~g/Comment tu vas ?~How are you?~b/Pourquoi tu demandes ?~Why do you ask?~o"),
cl("e More formally, swap the verb and the subject.|n Quand ouvre-t-elle ?","Quand ouvre-t-elle ?~When does it open?~p"),
*dialogue('questions-and-politeness'),
q("Ask: where is the station? Station is la gare.","Where is the station?","Où est la gare ?"),
q("How do you ask why, casually: why are you asking?","Why do you ask?","Pourquoi tu demandes ?"),
outro(),
]
