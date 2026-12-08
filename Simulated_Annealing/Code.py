import math
import random

random.seed(42)
N = 12
cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(N)]

def tour_length(tour):
    return sum(math.dist(cities[tour[i]], cities[tour[(i + 1) % N]]) for i in range(N))

def neighbor(tour):
    i, j = sorted(random.sample(range(N), 2))
    return tour[:i] + tour[i:j + 1][::-1] + tour[j + 1:]     # 2-opt reversal

def simulated_annealing(T=1000.0, cooling=0.995, T_min=1e-3):
    current = list(range(N))
    random.shuffle(current)
    best = current[:]
    while T > T_min:
        cand = neighbor(current)
        delta = tour_length(cand) - tour_length(current)
        if delta < 0 or random.random() < math.exp(-delta / T):
            current = cand
            if tour_length(current) < tour_length(best):
                best = current[:]
        T *= cooling
    return best

if __name__ == "__main__":
    start = list(range(N))
    print("Initial tour length:", round(tour_length(start), 2))
    best = simulated_annealing()
    print("Best tour:", best)
    print("Best tour length:", round(tour_length(best), 2))