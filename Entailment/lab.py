from itertools import product


def implies(a, b):
    return (not a) or b


def tf(x):
    return "T" if x else "F"


# ---------- truth tables of the basic connectives ----------
print("TRUTH TABLES OF BASIC CONNECTIVES\n")
print("NOT\nP | ~P")
for p in (True, False):
    print(f"{tf(p)} | {tf(not p)}")

tables = [
    ("AND (conjunction)", "P ^ Q", lambda p, q: p and q),
    ("OR (disjunction)", "P v Q", lambda p, q: p or q),
    ("IMPLIES", "P -> Q", implies),
    ("BICONDITIONAL", "P <-> Q", lambda p, q: p == q),
]
for name, head, f in tables:
    print(f"\n{name}\nP Q | {head}")
    for p, q in product((True, False), repeat=2):
        print(f"{tf(p)} {tf(q)} |  {tf(f(p, q))}")


# ---------- entailment by truth-table enumeration ----------
def entails(title, symbols, kb_sentences, query_name, query):
    print("\n" + "=" * 60)
    print(title)
    print("Symbols:", ", ".join(f"{k} = {v}" for k, v in symbols.items()))
    print("KB:", " ; ".join(n for n, _ in kb_sentences))
    print("Query:", query_name)
    names = list(symbols)
    print("\n" + " ".join(names) + " | " +
          " | ".join(n for n, _ in kb_sentences) + " | KB | Query")
    holds = True
    for vals in product((True, False), repeat=len(names)):
        m = dict(zip(names, vals))
        row = [f(m) for _, f in kb_sentences]
        kb = all(row)
        q = query(m)
        print(" ".join(tf(m[n]) for n in names) + " | " +
              "  ".join(" " + tf(r) + " " for r in row) + f" | {tf(kb)}  | {tf(q)}")
        if kb and not q:
            holds = False
    print(f"\nKB entails {query_name}? ->", "YES" if holds else "NO")


entails(
    "Problem 1: rain -> road wet -> accident",
    {"P": "It is raining", "Q": "Road becomes wet", "R": "Accident may occur"},
    [("P->Q", lambda m: implies(m["P"], m["Q"])),
     ("Q->R", lambda m: implies(m["Q"], m["R"])),
     ("P", lambda m: m["P"])],
    "R (accident may occur)", lambda m: m["R"])

entails(
    "Problem 2: student studies -> passes -> gets degree",
    {"P": "The student studies", "Q": "The student passes the exam",
     "R": "Student gets degree"},
    [("P->Q", lambda m: implies(m["P"], m["Q"])),
     ("Q->R", lambda m: implies(m["Q"], m["R"])),
     ("P", lambda m: m["P"])],
    "R (student gets the degree)", lambda m: m["R"])
