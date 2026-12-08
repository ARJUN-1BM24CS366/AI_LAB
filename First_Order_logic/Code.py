

domain = {"Socrates", "Plato", "Fido"}
predicates = {
    "Human":  {("Socrates",), ("Plato",)},
    "Mortal": {("Socrates",), ("Plato",), ("Fido",)},
    "Dog":    {("Fido",)},
    "Teaches": {("Socrates", "Plato")},
}

def evaluate(f, env=None):
    env = env or {}
    op = f[0]
    if op == 'pred':
        args = tuple(env.get(a, a) for a in f[2:])
        return args in predicates[f[1]]
    if op == 'not':
        return not evaluate(f[1], env)
    if op == 'and':
        return evaluate(f[1], env) and evaluate(f[2], env)
    if op == 'or':
        return evaluate(f[1], env) or evaluate(f[2], env)
    if op == 'imp':
        return (not evaluate(f[1], env)) or evaluate(f[2], env)
    if op == 'forall':
        return all(evaluate(f[2], {**env, f[1]: d}) for d in domain)
    if op == 'exists':
        return any(evaluate(f[2], {**env, f[1]: d}) for d in domain)
    raise ValueError("Unknown operator " + str(op))

if __name__ == "__main__":
    queries = {
        "forall x (Human(x) -> Mortal(x))":
            ('forall', 'x', ('imp', ('pred', 'Human', 'x'), ('pred', 'Mortal', 'x'))),
        "exists x (Dog(x) and Human(x))":
            ('exists', 'x', ('and', ('pred', 'Dog', 'x'), ('pred', 'Human', 'x'))),
        "exists x exists y Teaches(x, y)":
            ('exists', 'x', ('exists', 'y', ('pred', 'Teaches', 'x', 'y'))),
        "forall x Human(x)":
            ('forall', 'x', ('pred', 'Human', 'x')),
    }
    for text, formula in queries.items():
        print(f"{text:45s} -> {evaluate(formula)}")