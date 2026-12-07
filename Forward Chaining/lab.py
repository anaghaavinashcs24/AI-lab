# Knowledge base (First Order Logic, rules are universally quantified over p)
#   R1: Fever(p) ^ Cough(p) -> Flu(p)
#   R2: Infection(p)        -> Fever(p)
#   R3: SoreThroat(p)       -> Cough(p)
# Facts: Infection(Priyanka), SoreThroat(Priyanka)

facts = {("Infection", "Priyanka"), ("SoreThroat", "Priyanka")}

rules = [
    ("R1", [("Fever", "p"), ("Cough", "p")], ("Flu", "p")),
    ("R2", [("Infection", "p")], ("Fever", "p")),
    ("R3", [("SoreThroat", "p")], ("Cough", "p")),
]


def fmt(f):
    return f"{f[0]}({f[1]})"


def forward_chaining(query):
    print("Initial facts:", ", ".join(fmt(f) for f in sorted(facts)))
    print("Query        :", fmt(query), "\n")
    step = 0
    while query not in facts:
        added = False
        for name, premises, (cpred, _) in rules:
            for person in {f[1] for f in facts}:
                if all((pr, person) in facts for pr, _ in premises):
                    new = (cpred, person)
                    if new not in facts:
                        step += 1
                        facts.add(new)
                        added = True
                        used = " ^ ".join(fmt((pr, person)) for pr, _ in premises)
                        print(f"Step {step}: {name} fires: {used} -> {fmt(new)}")
        if not added:
            return False
    return True


q = ("Flu", "Priyanka")
if forward_chaining(q):
    print(f"\nQuery proved: {fmt(q)} is TRUE (the person may have flu)")
else:
    print("\nQuery cannot be proved")
