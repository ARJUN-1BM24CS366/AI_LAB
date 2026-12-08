# Propositional KB entailment by truth-table enumeration (model checking).
# Sentences are Python expressions using: and, or, not, implies(a,b), iff(a,b)
from itertools import product

def implies(a, b): return (not a) or b
def iff(a, b): return a == b

symbols = ['P', 'Q', 'R']
kb = [
    "implies(P, Q)",
    "implies(Q, R)",
    "P",
]
query = "R"

def holds(sentence, model):
    return eval(sentence, {"implies": implies, "iff": iff}, model)

def tt_entails(kb, query, symbols):
    print(" | ".join(symbols) + " | KB true | Query")
    entails = True
    for values in product([True, False], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        kb_true = all(holds(s, model) for s in kb)
        q_true = holds(query, model)
        print(" | ".join("T" if v else "F" for v in values),
              "|   ", "T" if kb_true else "F", "   |  ", "T" if q_true else "F")
        if kb_true and not q_true:
            entails = False
    return entails

if __name__ == "__main__":
    print("KB:", kb)
    print("Query:", query)
    result = tt_entails(kb, query, symbols)
    print("KB entails query:", result)