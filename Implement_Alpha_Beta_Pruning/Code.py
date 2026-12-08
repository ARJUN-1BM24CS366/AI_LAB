import math

# Game tree as nested lists; integers are leaf utilities.
tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

pruned = 0
visited = 0

def count_leaves(node):
    return 1 if isinstance(node, int) else sum(count_leaves(c) for c in node)

def alpha_beta(node, alpha, beta, maximizing):
    global pruned, visited
    if isinstance(node, int):
        visited += 1
        return node
    if maximizing:
        value = -math.inf
        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)
            if alpha >= beta:
                pruned += sum(count_leaves(c) for c in node[i + 1:])
                break
        return value
    else:
        value = math.inf
        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)
            if alpha >= beta:
                pruned += sum(count_leaves(c) for c in node[i + 1:])
                break
        return value

if __name__ == "__main__":
    result = alpha_beta(tree, -math.inf, math.inf, True)
    print("Optimal value for MAX:", result)
    print("Leaf nodes evaluated:", visited)
    print("Leaf nodes pruned:", pruned)