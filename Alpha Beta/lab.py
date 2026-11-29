def alpha_beta_search(state):
    return max_value(state, float('-inf'), float('inf'))


def max_value(state, alpha, beta):
    if isinstance(state, int):
        return state

    v = float('-inf')

    for a in state:
        v = max(v, min_value(a, alpha, beta))

        if v >= beta:
            return v

        alpha = max(alpha, v)

    return v


def min_value(state, alpha, beta):
    if isinstance(state, int):
        return state

    v = float('inf')

    for a in state:
        v = min(v, max_value(a, alpha, beta))

        if v <= alpha:
            return v

        beta = min(beta, v)

    return v



tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

print("Optimal value:", alpha_beta_search(tree))
