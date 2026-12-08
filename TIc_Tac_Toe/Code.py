import math

WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for a, c, d in WIN_LINES:
        if b[a] != ' ' and b[a] == b[c] == b[d]:
            return b[a]
    return None

def full(b):
    return ' ' not in b

def minimax(b, player, alpha, beta):
    w = winner(b)
    if w == 'O': return 1       # AI
    if w == 'X': return -1      # Human
    if full(b): return 0
    if player == 'O':
        best = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                best = max(best, minimax(b, 'X', alpha, beta))
                b[i] = ' '
                alpha = max(alpha, best)
                if alpha >= beta: break
        return best
    best = math.inf
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X'
            best = min(best, minimax(b, 'O', alpha, beta))
            b[i] = ' '
            beta = min(beta, best)
            if alpha >= beta: break
    return best

def ai_move(b):
    best_score, best_move = -math.inf, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O'
            score = minimax(b, 'X', -math.inf, math.inf)
            b[i] = ' '
            if score > best_score:
                best_score, best_move = score, i
    return best_move

def show(b):
    for r in range(3):
        print(" " + " | ".join(b[r*3:r*3+3]))
        if r < 2: print("---+---+---")
    print()

def play():
    b = [' '] * 9
    print("You are X, AI is O. Enter positions 1-9:")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9\n")
    while True:
        try:
            m = int(input("Your move (1-9): ")) - 1
        except ValueError:
            print("Enter a number 1-9."); continue
        if m not in range(9) or b[m] != ' ':
            print("Invalid move."); continue
        b[m] = 'X'
        show(b)
        if winner(b) or full(b): break
        b[ai_move(b)] = 'O'
        print("AI plays:")
        show(b)
        if winner(b) or full(b): break
    w = winner(b)
    print(f"{w} wins!" if w else "It's a draw!")

if __name__ == "__main__":
    play()