# Terms: variables are lower-case strings (x, y), constants are capitalised
# strings (Ram, Sita), compound terms / predicates are tuples ("f", "x").

def is_var(t):
    return isinstance(t, str) and t[0].islower()


def walk(t, theta):
    while is_var(t) and t in theta:
        t = theta[t]
    return t


def occurs(v, t, theta):
    t = walk(t, theta)
    if t == v:
        return True
    if isinstance(t, tuple):
        return any(occurs(v, a, theta) for a in t[1:])
    return False


def unify(x, y, theta):
    if theta is None:
        return None
    x, y = walk(x, theta), walk(y, theta)
    if x == y:
        return theta
    if is_var(x):
        return None if occurs(x, y, theta) else {**theta, x: y}
    if is_var(y):
        return None if occurs(y, x, theta) else {**theta, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def show(t):
    if isinstance(t, tuple):
        return t[0] + "(" + ", ".join(show(a) for a in t[1:]) + ")"
    return t


def resolve_all(theta):
    def sub(t):
        t = walk(t, theta)
        if isinstance(t, tuple):
            return (t[0],) + tuple(sub(a) for a in t[1:])
        return t
    return {v: sub(v) for v in theta}


problems = [
    (("knows", "x", "y"), ("knows", "Ram", "Sita")),
    (("P", ("f", "x"), "y"), ("P", ("f", "Ram"), "Sita")),
    (("P", "x", "x"), ("P", "Ram", "y")),
    (("P", ("f", "x"), ("g", "y")), ("P", ("f", "Ram"), ("g", "Sita"))),
    (("P", "x"), ("P", ("f", "x"))),
]

for i, (a, b) in enumerate(problems, 1):
    print(f"{i}. Unify  {show(a)}  and  {show(b)}")
    theta = unify(a, b, {})
    if theta is None:
        print("   Unification FAILS (x = f(x) is not possible: occurs check)\n")
    else:
        s = resolve_all(theta)
        print("   Unification successful, theta = {" +
              ", ".join(f"{k}|{show(v)}" for k, v in s.items()) + "}\n")
