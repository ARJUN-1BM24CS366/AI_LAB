import heapq

graph = {
    'S': {'A': 1, 'B': 4},
    'A': {'B': 2, 'C': 5, 'D': 12},
    'B': {'C': 2},
    'C': {'D': 3, 'G': 7},
    'D': {'G': 2},
    'G': {}
}
h = {'S': 7, 'A': 6, 'B': 4, 'C': 4, 'D': 2, 'G': 0}   # admissible heuristic

def a_star(start, goal):
    open_list = [(h[start], 0, start, [start])]   # (f, g, node, path)
    best_g = {start: 0}
    while open_list:
        f, g, node, path = heapq.heappop(open_list)
        if node == goal:
            return path, g
        if g > best_g.get(node, float('inf')):
            continue
        for nbr, cost in graph[node].items():
            ng = g + cost
            if ng < best_g.get(nbr, float('inf')):
                best_g[nbr] = ng
                heapq.heappush(open_list, (ng + h[nbr], ng, nbr, path + [nbr]))
    return None, float('inf')

if __name__ == "__main__":
    path, cost = a_star('S', 'G')
    print("Path:", " -> ".join(path))
    print("Cost:", cost)