from itertools import combinations

# Clauses are frozensets of literals; negation is written with a leading '~'.
def negate(lit):
    return lit[1:] if lit.startswith('~') else '~' + lit

def resolve(c1, c2):
    resolvents = []
    for lit in c1:
        if negate(lit) in c2:
            new = (c1 - {lit}) | (c2 - {negate(lit)})
            # skip tautologies
            if not any(negate(l) in new for l in new):
                resolvents.append(frozenset(new))
    return resolvents

def resolution(kb, query):
    clauses = set(frozenset(c) for c in kb)
    clauses.add(frozenset([negate(query)]))        # add negated query
    print("Initial clauses:", [sorted(c) for c in clauses])
    while True:
        new = set()
        for c1, c2 in combinations(list(clauses), 2):
            for r in resolve(c1, c2):
                print(f"Resolve {sorted(c1)} and {sorted(c2)} -> {sorted(r) if r else 'EMPTY CLAUSE'}")
                if not r:
                    return True
                new.add(r)
        if new.issubset(clauses):
            return False
        clauses |= new

if __name__ == "__main__":
    # KB: (P -> Q), (Q -> R), P   in CNF: {~P, Q}, {~Q, R}, {P}
    kb = [{'~P', 'Q'}, {'~Q', 'R'}, {'P'}]
    print("\nKB entails R:", resolution(kb, 'R'))