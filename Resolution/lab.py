C1 = [(True, "Food", ("?x",)),
      (False, "Likes", ("John", "?x"))]

C2 = [(False, "Food", ("Apple",))]

C3 = [(False, "Food", ("Vegetables",))]

C4 = [(True, "Eats", ("?x", "?y")),
      (False, "Killed", ("?x",)),
      (False, "Food", ("?y",))]

C5 = [(False, "Eats", ("Anil", "Peanuts"))]

C6 = [(False, "Alive", ("Anil",))]

C7 = [(True, "Eats", ("Anil", "?x")),
      (False, "Eats", ("Harry", "?x"))]

C8 = [(True, "Alive", ("?x",)),
      (True, "Killed", ("?x",))]

C9 = [(False, "Killed", ("?x",)),
      (False, "Alive", ("?x",))]



C10 = [(True, "Likes", ("John", "Peanuts"))]

KB = [C1, C2, C3, C4, C5,
      C6, C7, C8, C9, C10]




def format_literal(literal):
    neg, predicate, args = literal

    text = predicate + "(" + ", ".join(args) + ")"

    if neg:
        return "~" + text

    return text


def format_clause(clause):
    if not clause:
        return "EMPTY CLAUSE (□)"

    return " OR ".join(
        format_literal(lit) for lit in clause
    )


print("KNOWLEDGE BASE IN CNF\n")

for i, clause in enumerate(KB, 1):
    print("C" + str(i) + ":", format_clause(clause))




def is_variable(term):
    return term.startswith("?")


def substitute(term, substitution):

    while is_variable(term) and term in substitution:
        term = substitution[term]

    return term


def unify(term1, term2, substitution):

    term1 = substitute(term1, substitution)
    term2 = substitute(term2, substitution)

    if term1 == term2:
        return True

    if is_variable(term1):
        substitution[term1] = term2
        return True

    if is_variable(term2):
        substitution[term2] = term1
        return True

    return False




def apply_substitution(literal, substitution):

    neg, predicate, args = literal

    new_args = tuple(
        substitute(arg, substitution) for arg in args
    )

    return (neg, predicate, new_args)




def resolve(clause1, clause2):

    for i, lit1 in enumerate(clause1):

        for j, lit2 in enumerate(clause2):

            neg1, pred1, args1 = lit1
            neg2, pred2, args2 = lit2

            
            if pred1 != pred2 or neg1 == neg2:
                continue

            if len(args1) != len(args2):
                continue

            substitution = {}
            success = True

          
            for a, b in zip(args1, args2):

                if not unify(a, b, substitution):
                    success = False
                    break

            if success:

                
                remaining = (
                    clause1[:i] + clause1[i+1:] +
                    clause2[:j] + clause2[j+1:]
                )

                result = [
                    apply_substitution(lit, substitution)
                    for lit in remaining
                ]

                
                result = list(dict.fromkeys(result))

                return result

    return None




print("\nRESOLUTION PROCESS\n")

proof = []

def perform_resolution(id1, id2, clause1, clause2, new_id):

    result = resolve(clause1, clause2)

    print("Resolving C" + str(id1) +
          " and C" + str(id2))

    if result is None:
        print("Resolution failed!")
        return None

    print("C" + str(new_id) + ":",
          format_clause(result))

    print()

    proof.append(
        (new_id, id1, id2, result)
    )

    return result



C11 = perform_resolution(6, 8, C6, C8, 11)


C12 = perform_resolution(4, 5, C4, C5, 12)


C13 = perform_resolution(12, 11, C12, C11, 13)



C14 = perform_resolution(1, 13, C1, C13, 14)




C15 = perform_resolution(14, 10, C14, C10, 15)




print("FINAL RESULT")

if C15 == []:

    print("Empty clause generated: □")
    print("Contradiction obtained.")
    print("QUERY PROVED SUCCESSFULLY!")
    print("\nJohn likes peanuts.")

else:

    print("Query could not be proved.")

