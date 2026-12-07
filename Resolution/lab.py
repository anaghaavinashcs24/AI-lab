# First order resolution refutation.
# Literal  = (negated?, predicate, args);  variables start with '?'
# Function terms are tuples:  ("f", "?x")
import itertools

counter = itertools.count(1)


def is_var(t):
    return isinstance(t, str) and t.startswith("?")


def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t


def occurs(v, t, s):
    t = walk(t, s)
    if t == v:
        return True
    return isinstance(t, tuple) and any(occurs(v, a, s) for a in t[1:])


def unify(x, y, s):
    if s is None:
        return None
    x, y = walk(x, s), walk(y, s)
    if x == y:
        return s
    if is_var(x):
        return None if occurs(x, y, s) else {**s, x: y}
    if is_var(y):
        return None if occurs(y, x, s) else {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        for a, b in zip(x[1:], y[1:]):
            s = unify(a, b, s)
            if s is None:
                return None
        return s
    return None


def subst(t, s):
    t = walk(t, s)
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(a, s) for a in t[1:])
    return t


def rename(clause, tag):
    def r(t):
        if is_var(t):
            return t + "_" + str(tag)
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return frozenset((n, p, tuple(r(a) for a in args)) for n, p, args in clause)


def term_str(t):
    if isinstance(t, tuple):
        return t[0] + "(" + ",".join(term_str(a) for a in t[1:]) + ")"
    return t.split("_")[0]


def lit_str(l):
    return ("~" if l[0] else "") + l[1] + "(" + ",".join(term_str(a) for a in l[2]) + ")"


def clause_str(c):
    return " v ".join(sorted(lit_str(l) for l in c)) if c else "[] (empty clause)"


def resolvents(c1, c2):
    out = []
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1[2]) == len(l2[2]):
                s = {}
                for a, b in zip(l1[2], l2[2]):
                    s = unify(a, b, s)
                    if s is None:
                        break
                if s is None:
                    continue
                new = {(n, p, tuple(subst(a, s) for a in args))
                       for n, p, args in (c1 - {l1}) | (c2 - {l2})}
                out.append(frozenset(new))
    return out


def key(c):
    names = {}

    def r(t):
        if is_var(t):
            return names.setdefault(t, "?v" + str(len(names)))
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return tuple(sorted((n, p, tuple(r(a) for a in args))
                        for n, p, args in sorted(c, key=str)))


def prove(title, kb, negated_goal):
    print("=" * 66)
    print(title)
    print("\nKnowledge base in CNF:")
    clauses = []
    for c in kb:
        clauses.append(c)
        print(f"  C{len(clauses)}: {clause_str(c)}")
    clauses.append(negated_goal)
    print(f"  C{len(clauses)}: {clause_str(negated_goal)}   <- negated goal\n")
    seen = {key(c) for c in clauses}
    i = 0
    while i < len(clauses):
        for j in range(i):
            for r in resolvents(rename(clauses[j], next(counter)),
                                rename(clauses[i], next(counter))):
                if key(r) in seen:
                    continue
                seen.add(key(r))
                clauses.append(r)
                print(f"  C{len(clauses)}: Resolve C{j+1} and C{i+1} -> {clause_str(r)}")
                if not r:
                    print("\nEmpty clause derived: the goal is PROVED by resolution.\n")
                    return True
        i += 1
    print("\nNo empty clause: goal cannot be proved.\n")
    return False


def L(neg, pred, *args):
    return (neg, pred, tuple(args))


# ---------------- Problem 1: authentication / transaction ----------------
x = "?x"
kb1 = [
    frozenset({L(True, "Username", x), L(True, "Password", x), L(False, "Auth", x)}),
    frozenset({L(True, "Auth", x), L(True, "OTP", x), L(False, "Access", x)}),
    frozenset({L(True, "Access", x), L(False, "Transaction", x)}),
    frozenset({L(False, "Username", x)}),
    frozenset({L(False, "Password", x)}),
    frozenset({L(False, "OTP", x)}),
]
prove("Problem 1: prove Transaction(x)", kb1, frozenset({L(True, "Transaction", x)}))

# ---------------- Problem 2: employee / project / manager ----------------
x, y = "?x", "?y"
fx, gxy = ("f", x), ("g", x, y)
pre = [L(True, "E", x), L(True, "P", y), L(True, "A", x, y)]
kb2 = [
    frozenset(pre + [L(False, "M", fx)]),
    frozenset(pre + [L(False, "S", fx, x)]),
    frozenset(pre + [L(False, "R", gxy)]),
    frozenset(pre + [L(False, "Alloc", fx, gxy, y)]),
    frozenset({L(False, "E", "Ravi")}),
    frozenset({L(False, "P", "Apollo")}),
    frozenset({L(False, "A", "Ravi", "Apollo")}),
]
prove("Problem 2: employee Ravi is assigned to project Apollo.\n"
      "Prove: Alloc(f(Ravi), g(Ravi,Apollo), Apollo)  (his manager allocates a resource)",
      kb2, frozenset({L(True, "Alloc", ("f", "Ravi"), ("g", "Ravi", "Apollo"), "Apollo")}))
