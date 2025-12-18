import heapq
import copy

GOAL = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def moves(state):
    x, y = find_zero(state)
    dirs = [(-1,0), (1,0), (0,-1), (0,1)]
    result = []

    for dx, dy in dirs:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new = [list(row) for row in state]
            new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
            result.append(tuple(tuple(r) for r in new))

    return result

def ucs(start):
    pq = []
    heapq.heappush(pq, (0, start))
    visited = set()

    while pq:
        cost, state = heapq.heappop(pq)

        if state == GOAL:
            print("Solved with cost:", cost)
            return

        if state in visited:
            continue

        visited.add(state)

        for nxt in moves(state):
            if nxt not in visited:
                heapq.heappush(pq, (cost + 1, nxt))

    print("No solution")

start_state = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
)

ucs(start_state)