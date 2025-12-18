import heapq

GOAL = ((1, 2, 3), (4, 5, 6), (7, 8, 0))

def manhattan(state):
    dist = 0
    for r in range(3):
        for c in range(3):
            val = state[r][c]
            if val != 0:
                target_r, target_c = (val - 1) // 3, (val - 1) % 3
                dist += abs(r - target_r) + abs(c - target_c)
    return dist

def solve_puzzle(start):
    queue = [(manhattan(start), 0, start, [])]
    visited = set()
    nodes_expanded = 0

    while queue:
        f, g, current, path = heapq.heappop(queue)
        nodes_expanded += 1

        if current == GOAL:
            return path, nodes_expanded

        if current in visited:
            continue
        visited.add(current)

        zero_r, zero_c = next((r, c) for r in range(3) for c in range(3) if current[r][c] == 0)

        moves = [('Up', -1, 0), ('Down', 1, 0), ('Left', 0, -1), ('Right', 0, 1)]

        for move, dr, dc in moves:
            nr, nc = zero_r + dr, zero_c + dc
            
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_rows = [list(row) for row in current]
                new_rows[zero_r][zero_c], new_rows[nr][nc] = new_rows[nr][nc], new_rows[zero_r][zero_c]
                new_state = tuple(tuple(row) for row in new_rows)

                if new_state not in visited:
                    new_g = g + 1
                    new_f = new_g + manhattan(new_state)
                    heapq.heappush(queue, (new_f, new_g, new_state, path + [move]))

    return None, nodes_expanded

start_board = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
)

print("Solving...")
path, expanded = solve_puzzle(start_board)

if path:
    print(f"Algorithm: A* Search")
    print(f"Nodes Expanded: {expanded}")
    print(f"Number of Moves: {len(path)}")
    print(f"Path: {path}")
else:
    print("No solution found.")