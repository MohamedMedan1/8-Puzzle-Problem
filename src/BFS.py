from collections import deque

GOAL = (1,2,3,4,5,6,7,8,0)

MOVES = {
    "up": -3,
    "down": 3,
    "left": -1,
    "right": 1
}

def valid(i, m):
    return not (
        (m == "left" and i % 3 == 0) or
        (m == "right" and i % 3 == 2) or
        (m == "up" and i < 3) or
        (m == "down" and i > 5)
    )

def bfs(start):
    q = deque([(start, [])])
    visited = {start}

    while q:
        state, path = q.popleft()
        if state == GOAL:
            return path

        i = state.index(0)

        for m, step in MOVES.items():
            if valid(i, m):
                s = list(state)
                j = i + step
                s[i], s[j] = s[j], s[i]
                s = tuple(s)

                if s not in visited:
                    visited.add(s)
                    q.append((s, path + [m]))

    return None

if name == "main":
    start = (1,2,3,,8,6,7,0,5)

    result = bfs(start)

    if result:
        print("Moves:", result)
        print("Steps:", len(result))
    else:
        print("No solution")