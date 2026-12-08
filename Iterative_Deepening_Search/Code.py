graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [], 'E': ['H'], 'F': [], 'G': [], 'H': []
}

def depth_limited_search(node, goal, limit, path):
    if node == goal:
        return path
    if limit == 0:
        return None
    for child in graph[node]:
        if child not in path:                     # avoid cycles
            result = depth_limited_search(child, goal, limit - 1, path + [child])
            if result:
                return result
    return None

def iterative_deepening_search(start, goal, max_depth=20):
    for depth in range(max_depth + 1):
        print(f"Searching with depth limit {depth}")
        result = depth_limited_search(start, goal, depth, [start])
        if result:
            return result, depth
    return None, None

if __name__ == "__main__":
    path, depth = iterative_deepening_search('A', 'H')
    if path:
        print("Goal found at depth", depth)
        print("Path:", " -> ".join(path))
    else:
        print("Goal not found")