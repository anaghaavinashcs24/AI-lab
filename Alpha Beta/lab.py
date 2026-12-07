import math

# =====================================================================
# Part A : Tic-Tac-Toe with Alpha-Beta pruning  (X = MAX, O = MIN)
# =====================================================================
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
nodes = 0
pruned = 0


def winner(b):
    for a, c, d in WINS:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return None


def alphabeta(b, is_max, alpha, beta):
    global nodes, pruned
    nodes += 1
    w = winner(b)
    if w == "X":
        return 1
    if w == "O":
        return -1
    if " " not in b:
        return 0
    if is_max:
        best = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                best = max(best, alphabeta(b, False, alpha, beta))
                b[i] = " "
                alpha = max(alpha, best)
                if alpha >= beta:
                    pruned += 1
                    break
        return best
    best = math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            best = min(best, alphabeta(b, True, alpha, beta))
            b[i] = " "
            beta = min(beta, best)
            if alpha >= beta:
                pruned += 1
                break
    return best


def best_move(b, player):
    best_i, best_v = None, None
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            v = alphabeta(b, player == "O", -math.inf, math.inf)
            b[i] = " "
            if best_v is None or (v > best_v if player == "X" else v < best_v):
                best_i, best_v = i, v
    return best_i


def show_ttt(b):
    for r in range(3):
        print(" " + " | ".join(b[3*r:3*r+3]))
        if r < 2:
            print("---+---+---")
    print()


print("PART A: TIC-TAC-TOE (alpha-beta, X = MAX, O = MIN)\n")
board = [" "] * 9
board[0] = "X"            # X opens in a corner
turn = "O"
show_ttt(board)
while winner(board) is None and " " in board:
    nodes = pruned = 0
    m = best_move(board, turn)
    board[m] = turn
    print(f"{turn} plays position {m+1}   (nodes searched = {nodes}, cut-offs = {pruned})")
    show_ttt(board)
    turn = "X" if turn == "O" else "O"
w = winner(board)
print("Result:", f"{w} wins" if w else "Draw")

# =====================================================================
# Part B : 6x6 coloured checkers with Alpha-Beta pruning
#   r / R = red man / king (MAX, moves up)   b / B = black man / king (MIN)
# =====================================================================
N = 6


def new_board():
    g = [["."] * N for _ in range(N)]
    for r in range(2):
        for c in range(N):
            if (r + c) % 2 == 1:
                g[r][c] = "b"
    for r in range(N - 2, N):
        for c in range(N):
            if (r + c) % 2 == 1:
                g[r][c] = "r"
    return g


def moves(g, side):
    mine = "rR" if side == "r" else "bB"
    enemy = "bB" if side == "r" else "rR"
    simple, jumps = [], []
    for r in range(N):
        for c in range(N):
            p = g[r][c]
            if p not in mine:
                continue
            if p.isupper():
                dirs = [(-1,-1),(-1,1),(1,-1),(1,1)]
            elif side == "r":
                dirs = [(-1,-1),(-1,1)]
            else:
                dirs = [(1,-1),(1,1)]
            for dr, dc in dirs:
                r1, c1 = r + dr, c + dc
                if 0 <= r1 < N and 0 <= c1 < N:
                    if g[r1][c1] == ".":
                        simple.append((r, c, r1, c1))
                    elif g[r1][c1] in enemy:
                        r2, c2 = r1 + dr, c1 + dc
                        if 0 <= r2 < N and 0 <= c2 < N and g[r2][c2] == ".":
                            jumps.append((r, c, r2, c2))
    return jumps if jumps else simple          # capture is compulsory


def apply(g, m):
    r, c, r2, c2 = m
    h = [row[:] for row in g]
    p = h[r][c]
    h[r][c] = "."
    if abs(r2 - r) == 2:
        h[(r + r2) // 2][(c + c2) // 2] = "."
    if p == "r" and r2 == 0:
        p = "R"
    if p == "b" and r2 == N - 1:
        p = "B"
    h[r2][c2] = p
    return h


def evaluate(g):
    s = 0
    for row in g:
        for p in row:
            s += {"r": 3, "R": 5, "b": -3, "B": -5}.get(p, 0)
    return s


cn = 0
cp = 0


def ab(g, depth, alpha, beta, side):
    global cn, cp
    cn += 1
    ms = moves(g, side)
    if depth == 0 or not ms:
        if not ms:
            return -100 if side == "r" else 100
        return evaluate(g)
    if side == "r":                       # MAX
        best = -math.inf
        for m in ms:
            best = max(best, ab(apply(g, m), depth - 1, alpha, beta, "b"))
            alpha = max(alpha, best)
            if alpha >= beta:
                cp += 1
                break
        return best
    best = math.inf                       # MIN
    for m in ms:
        best = min(best, ab(apply(g, m), depth - 1, alpha, beta, "r"))
        beta = min(beta, best)
        if alpha >= beta:
            cp += 1
            break
    return best


def show_board(g):
    print("   " + " ".join(str(c) for c in range(N)))
    for r in range(N):
        print(f"{r}  " + " ".join(g[r]))
    print()


print("\n" + "=" * 50)
print("PART B: 6x6 COLOURED CHECKERS (alpha-beta, depth 4)\n")
g = new_board()
show_board(g)
side = "r"
for ply in range(1, 9):
    ms = moves(g, side)
    if not ms:
        print(("Red" if side == "r" else "Black"), "has no moves - game over")
        break
    cn = cp = 0
    scored = []
    for m in ms:
        scored.append((ab(apply(g, m), 3, -math.inf, math.inf,
                          "b" if side == "r" else "r"), m))
    v, m = max(scored) if side == "r" else min(scored)
    g = apply(g, m)
    name = "Red  " if side == "r" else "Black"
    print(f"Ply {ply}: {name} moves ({m[0]},{m[1]}) -> ({m[2]},{m[3]})   "
          f"value = {v}, nodes = {cn}, cut-offs = {cp}")
    show_board(g)
    side = "b" if side == "r" else "r"
print("Final evaluation (red - black):", evaluate(g))
