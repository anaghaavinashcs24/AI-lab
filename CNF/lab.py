from nltk.sem.logic import Expression
from nltk.sem.skolemize import skolemize

def convert_to_cnf(statement):
    expression = Expression.fromstring(statement)
    return skolemize(expression)

statement = input("Enter FOL statement: ")

cnf = convert_to_cnf(statement)

print("CNF:", cnf)
