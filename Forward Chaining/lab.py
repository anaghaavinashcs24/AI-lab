KB = {
    ("American", "Robert"),
    ("Owns", "A", "T1"),
    ("Missile", "T1"),
    ("Enemy", "A", "America")
}


def forward_chaining(KB, query):

    while True:
        new_facts = set()

        for fact in KB:

            
            if fact[0] == "Missile":
                new_facts.add(("Weapon", fact[1]))

          
            if fact[0] == "Enemy" and fact[2] == "America":
                new_facts.add(("Hostile", fact[1]))

       
        for missile in KB:
            if missile[0] == "Missile":
                x = missile[1]

                if ("Owns", "A", x) in KB:
                    new_facts.add(("Sells", "Robert", x, "A"))

  
        for american in KB:
            if american[0] == "American":
                person = american[1]

                for weapon in KB:
                    if weapon[0] == "Weapon":
                        item = weapon[1]

                        for sale in KB:
                            if sale[0] == "Sells":
                                seller, sold_item, country = sale[1:]

                                if seller == person and sold_item == item:
                                    if ("Hostile", country) in KB:
                                        new_facts.add(
                                            ("Criminal", person)
                                        )

        
        new_facts = new_facts - KB

        
        if not new_facts:
            break

        
        KB.update(new_facts)

        
        if query in KB:
            return True

    return query in KB



query = ("Criminal", "Robert")

if forward_chaining(KB, query):
    print("Query proved: Robert is a criminal.")
else:
    print("Query could not be proved.")
