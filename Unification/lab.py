def unify(x, y, subst=None):
    if subst is None:
        subst = {}

    
    while isinstance(x, str) and x in subst:
        x = subst[x]

    while isinstance(y, str) and y in subst:
        y = subst[y]

    
    if x == y:
        return subst

   
    if isinstance(x, str) and x.islower():
        if occurs(x, y, subst):
            return None
        subst[x] = y
        return subst

    
    if isinstance(y, str) and y.islower():
        if occurs(y, x, subst):
            return None
        subst[y] = x
        return subst

    
    if isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y) or x[0] != y[0]:
            return None

        
        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst

    
    return None


def occurs(var, expr, subst):
    """Check whether a variable occurs in an expression."""
    if isinstance(expr, str):
        while expr in subst:
            expr = subst[expr]
        return expr == var

    if isinstance(expr, list):
        return any(occurs(var, item, subst) for item in expr)

    return False




expr1 = ["P", "a", "S"]
expr2 = ["P", "R", "x"]

result = unify(expr1, expr2)

if result is not None:
    print("Unification Successful!")
    print("Substitution Set:", result)
else:
    print("Unification Failed!")
     
