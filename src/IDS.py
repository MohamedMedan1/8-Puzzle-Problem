from copy import deepcopy

goal_state = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def depth_limited_search(state, depth, visited):
    if state == goal_state:
        return True

    if depth == 0:
        return False

    visited.add(str(state)) 

    x, y = find_zero(state) 

    for dx, dy in moves:
        nx, ny = x + dx, y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = deepcopy(state)
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y] 

            if str(new_state) not in visited:
                if depth_limited_search(new_state, depth - 1, visited):
                    return True

    return False

def iterative_deepening(start):
    depth = 0
    while True:
        visited = set()
        if depth_limited_search(start, depth, visited):
            print("Solution found at depth:", depth)
            return
        depth += 1 

start_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

iterative_deepening(start_state)