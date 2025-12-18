import random

GOAL = [1, 2, 3,4, 5, 6,7, 8, 0]
MOVES = ['U', 'D', 'L', 'R']

def move(state, m):
    s = state[:]
    i = s.index(0)

    if m == 'U' and i > 2:
        s[i], s[i-3] = s[i-3], s[i]
    elif m == 'D' and i < 6:
        s[i], s[i+3] = s[i+3], s[i]
    elif m == 'L' and i % 3 != 0:
        s[i], s[i-1] = s[i-1], s[i]
    elif m == 'R' and i % 3 != 2:
        s[i], s[i+1] = s[i+1], s[i]

    return s

def fitness(state):
    return sum(state[i] != GOAL[i] for i in range(9))

def apply_moves(start, chromosome):
    state = start[:]
    for m in chromosome:
        state = move(state, m)
    return state

def genetic_algorithm(start):
    population = [[random.choice(MOVES) for _ in range(15)] for _ in range(100)]

    for generation in range(300):
        scores = [(fitness(apply_moves(start, c)), c) for c in population]
        scores.sort(key=lambda x: x[0])

        if scores[0][0] == 0:
            print("Solved!")
            return scores[0][1]

        # Keep best 20
        best = [c for _, c in scores[:20]]

        # Create new population
        population = best[:]
        while len(population) < 100:
            p1, p2 = random.sample(best, 2)
            cut = random.randint(1, 14)
            child = p1[:cut] + p2[cut:]

            if random.random() < 0.1:
                child[random.randint(0, 14)] = random.choice(MOVES)

            population.append(child)

    print("No perfect solution")
    return None


start_state = [1, 2, 3, 4, 0, 6, 7, 5, 8]

solution = genetic_algorithm(start_state)
print("Moves:", solution)