import copy

GOAL_STATE = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

def print_board(board):
    for row in board:
        print(row)
    print("-" * 10)

def find_blank(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                return i, j
    return None

def calculate_manhattan(board):
    distance = 0
    goal_positions = {
        1: (0, 0), 2: (0, 1), 3: (0, 2),
        4: (1, 0), 5: (1, 1), 6: (1, 2),
        7: (2, 0), 8: (2, 1), 0: (2, 2)
    }
    
    for i in range(3):
        for j in range(3):
            val = board[i][j]
            if val != 0:
                target_x, target_y = goal_positions[val]
                distance += abs(i - target_x) + abs(j - target_y)
    return distance

def get_neighbors(board):
    neighbors = []
    x, y = find_blank(board)
    
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_board = copy.deepcopy(board)
            new_board[x][y], new_board[nx][ny] = new_board[nx][ny], new_board[x][y]
            neighbors.append(new_board)
            
    return neighbors

def hill_climbing(start_board):
    current_board = start_board
    current_heuristic = calculate_manhattan(current_board)
    
    step = 0
    print("Start State:")
    print_board(current_board)
    
    while True:
        if current_heuristic == 0:
            print(f"Goal Reached successfully in {step} steps!")
            return True
        
        print(f"Step {step}: Current Heuristic = {current_heuristic}")
        
        neighbors = get_neighbors(current_board)
        
        best_neighbor = None
        best_neighbor_heuristic = float('inf')
        
        for neighbor in neighbors:
            h = calculate_manhattan(neighbor)
            if h < best_neighbor_heuristic:
                best_neighbor_heuristic = h
                best_neighbor = neighbor
        
        if best_neighbor_heuristic >= current_heuristic:
            print("Stuck at local maximum (No better neighbor found).")
            print("Final State Reached (Not Goal):")
            print_board(current_board)
            return False
        
        current_board = best_neighbor
        current_heuristic = best_neighbor_heuristic
        step += 1
        
        print("Moving to best neighbor:")
        print_board(current_board)

initial_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

print("--- 8-Puzzle Solver using Hill Climbing ---")
hill_climbing(initial_state)
