from dsl import *
BEATS=[
intro("e Today: the word for a.","un · une~a~y"),
cl("e Every French noun is masculine or feminine.|n Un homme.|n Une femme.","un homme~a man~b|une femme~a woman~p"),
cl("e Objects have a gender too.|n Un livre.|n Une maison.","un livre~a book~b|une maison~a house~p"),
cl("e For more than one:|n Des amis.","des amis~some friends · day-za-MEE~g"),
*dialogue('people-and-family'),
q("How do you say: a woman?","a woman","Une femme."),
q("How do you say: a book?","a book","Un livre."),
outro(),
]
