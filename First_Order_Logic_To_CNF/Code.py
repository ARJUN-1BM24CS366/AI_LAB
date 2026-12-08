
import itertools

counter = itertools.count(1)

def elim_imp(f):
    op = f[0]
    if op == 'pred': return f
    if op == 'not': return ('not', elim_imp(f[1]))
    if op in ('and', 'or'): return (op, elim_imp(f[1]), elim_imp(f[2]))
    if op == 'imp':
        return ('or', ('not', elim_imp(f[1])), elim_imp(f[2]))
    if op == 'iff':
        a, b = elim_imp(f[1]), elim_imp(f[2])
        return ('and', ('or', ('not', a), b), ('or', ('not', b), a))
    return (op, f[1], elim_imp(f[2]))             # quantifiers

def nnf(f):
    op = f[0]
    if op == 'pred': return f
    if op in ('and', 'or'): return (op, nnf(f[1]), nnf(f[2]))
    if op in ('forall', 'exists'): return (op, f[1], nnf(f[2]))
    g = f[1]                                       # op == 'not'
    if g[0] == 'pred': return f
    if g[0] == 'not': return nnf(g[1])
    if g[0] == 'and': return ('or', nnf(('not', g[1])), nnf(('not', g[2])))
    if g[0] == 'or': return ('and', nnf(('not', g[1])), nnf(('not', g[2])))
    if g[0] == 'forall': return ('exists', g[1], nnf(('not', g[2])))
    if g[0] == 'exists': return ('forall', g[1], nnf(('not', g[2])))

def sub_term(t, env):
    if isinstance(t, str): return env.get(t, t)
    return (t[0],) + tuple(sub_term(x, env) for x in t[1:])

def standardize(f, env=None):
    env = env or {}
    op = f[0]
    if op == 'pred':
        return ('pred', f[1]) + tuple(sub_term(a, env) for a in f[2:])
    if op == 'not': return ('not', standardize(f[1], env))
    if op in ('and', 'or'): return (op, standardize(f[1], env), standardize(f[2], env))
    new = f"v{next(counter)}"
    return (op, new, standardize(f[2], {**env, f[1]: new}))

def skolemize(f, univ=(), env=None):
    env = env or {}
    op = f[0]
    if op == 'pred':
        return ('pred', f[1]) + tuple(sub_term(a, env) for a in f[2:])
    if op == 'not': return ('not', skolemize(f[1], univ, env))
    if op in ('and', 'or'): return (op, skolemize(f[1], univ, env), skolemize(f[2], univ, env))
    if op == 'forall':
        return ('forall', f[1], skolemize(f[2], univ + (f[1],), env))
    name = f"SK{next(counter)}"                    # exists
    sk = (name,) + univ if univ else name
    return skolemize(f[2], univ, {**env, f[1]: sk})

def drop_forall(f):
    if f[0] == 'forall': return drop_forall(f[2])
    if f[0] in ('and', 'or'): return (f[0], drop_forall(f[1]), drop_forall(f[2]))
    return f

def distribute(f):
    if f[0] == 'and': return ('and', distribute(f[1]), distribute(f[2]))
    if f[0] == 'or':
        a, b = distribute(f[1]), distribute(f[2])
        if a[0] == 'and': return ('and', distribute(('or', a[1], b)), distribute(('or', a[2], b)))
        if b[0] == 'and': return ('and', distribute(('or', a, b[1])), distribute(('or', a, b[2])))
        return ('or', a, b)
    return f

def term_str(t):
    if isinstance(t, str): return t
    return f"{t[0]}({','.join(term_str(x) for x in t[1:])})"

def lit_str(l):
    if l[0] == 'not': return "~" + lit_str(l[1])
    return f"{l[1]}({','.join(term_str(a) for a in l[2:])})"

def clauses(f):
    if f[0] == 'and': return clauses(f[1]) + clauses(f[2])
    return [literals(f)]

def literals(f):
    if f[0] == 'or': return literals(f[1]) + literals(f[2])
    return [lit_str(f)]

def to_cnf(f):
    f = elim_imp(f)
    f = nnf(f)
    f = standardize(f)
    f = skolemize(f)
    f = drop_forall(f)
    f = distribute(f)
    return clauses(f)

if __name__ == "__main__":
    # forall x (Animal(x) -> exists y Loves(y, x))   and   forall x (forall y Loves(x, y) -> Kind(x))
    f1 = ('forall', 'x', ('imp', ('pred', 'Animal', 'x'),
                          ('exists', 'y', ('pred', 'Loves', 'y', 'x'))))
    f2 = ('forall', 'x', ('imp', ('forall', 'y', ('pred', 'Loves', 'x', 'y')),
                          ('pred', 'Kind', 'x')))
    for i, f in enumerate([f1, f2], 1):
        print(f"Formula {i} in CNF:")
        for c in to_cnf(f):
            print("   ", " v ".join(c))