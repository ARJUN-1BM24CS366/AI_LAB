import random

N = 8   # 8-Queens, state[i] = row of queen in column i

def conflicts(state):
    count = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                count += 1
    return count

def best_neighbor(state):
    best, best_h = None, conflicts(state)
    for col in range(N):
        for row in range(N):
            if row != state[col]:
                nb = state[:]
                nb[col] = row
                h = conflicts(nb)
                if h < best_h:
                    best, best_h = nb, h
    return best

def hill_climb(state):
    while True:
        nb = best_neighbor(state)
        if nb is None:
            return state          # local optimum
        state = nb

def random_restart():
    restarts = 0
    while True:
        state = [random.randrange(N) for _ in range(N)]
        result = hill_climb(state)
        if conflicts(result) == 0:
            return result, restarts
        restarts += 1

if __name__ == "__main__":
    solution, restarts = random_restart()
    print("Solution (row per column):", solution)
    print("Restarts needed:", restarts)
    for r in range(N):
        print(" ".join("Q" if solution[c] == r else "." for c in range(N)))