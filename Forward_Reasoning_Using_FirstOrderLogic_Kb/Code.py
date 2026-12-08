

def is_var(t):
    return isinstance(t, str) and t[0].islower()

def unify(x, y, theta):
    if theta is None: return None
    if x == y: return theta
    if is_var(x): return unify_var(x, y, theta)
    if is_var(y): return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            theta = unify(a, b, theta)
            if theta is None: return None
        return theta
    return None

def unify_var(v, x, theta):
    if v in theta: return unify(theta[v], x, theta)
    if is_var(x) and x in theta: return unify(v, theta[x], theta)
    return {**theta, v: x}

def substitute(fact, theta):
    return tuple(theta.get(a, a) if is_var(a) else a for a in fact)

def match_premises(premises, facts, theta):
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for fact in facts:
        t = unify(substitute(first, theta), fact, dict(theta))
        if t is not None:
            yield from match_premises(rest, facts, t)

def forward_chain(rules, facts, query):
    facts = set(facts)
    while True:
        new = set()
        for premises, conclusion in rules:
            for theta in match_premises(premises, facts, {}):
                inferred = substitute(conclusion, theta)
                if inferred not in facts and inferred not in new:
                    new.add(inferred)
                    print("Inferred:", inferred)
                    if unify(query, inferred, {}) is not None:
                        return True, facts | new
        if not new:
            return False, facts
        facts |= new

if __name__ == "__main__":
    rules = [
        ([('American', 'x'), ('Weapon', 'y'), ('Sells', 'x', 'y', 'z'), ('Hostile', 'z')],
         ('Criminal', 'x')),
        ([('Missile', 'x'), ('Owns', 'Nono', 'x')], ('Sells', 'West', 'x', 'Nono')),
        ([('Missile', 'x')], ('Weapon', 'x')),
        ([('Enemy', 'x', 'America')], ('Hostile', 'x')),
    ]
    facts = [('American', 'West'), ('Missile', 'M1'), ('Owns', 'Nono', 'M1'),
             ('Enemy', 'Nono', 'America')]
    result, _ = forward_chain(rules, facts, ('Criminal', 'West'))
    print("Query Criminal(West) entailed:", result)