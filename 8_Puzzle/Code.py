from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inv = sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles)) if tiles[i] > tiles[j])
    return inv % 2 == 0

def neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    for dr, dc, name in [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield tuple(s), name

def solve(start):
    if not is_solvable(start):
        return None
    frontier = deque([start])
    parent = {start: (None, None)}
    while frontier:
        state = frontier.popleft()
        if state == GOAL:
            path = []
            while parent[state][0] is not None:
                state, move = parent[state][0], parent[state][1]
                path.append(move)
            return path[::-1]
        for nxt, move in neighbors(state):
            if nxt not in parent:
                parent[nxt] = (state, move)
                frontier.append(nxt)
    return None

def show(state):
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x else "_" for x in state[i:i + 3]))
    print()

if __name__ == "__main__":
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("Start state:")
    show(start)
    moves = solve(start)
    print("Solution moves:", moves if moves is not None else "Not solvable")
    if moves:
        print("Number of moves:", len(moves))