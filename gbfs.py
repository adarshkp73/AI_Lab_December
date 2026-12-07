import heapq

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Manhattan Distance heuristic
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = state[i] - 1
            distance += abs(i // 3 - goal_pos // 3)
            distance += abs(i % 3 - goal_pos % 3)

    return distance


# Generate possible moves
def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    moves = [-3, 3, -1, 1]

    for move in moves:
        new_pos = zero + move

        if 0 <= new_pos < 9:
            if move == -1 and zero % 3 == 0:
                continue
            if move == 1 and zero % 3 == 2:
                continue

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero])

            neighbors.append(tuple(new_state))

    return neighbors


# Greedy Best-First Search
def greedy_bfs(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), start))

    visited = set()
    parent = {start: None}

    while pq:
        h, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                if neighbor not in parent:
                    parent[neighbor] = current
                heapq.heappush(
                    pq, (heuristic(neighbor), neighbor))

    return None


# Initial state
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

# Run search
path = greedy_bfs(start)

if path:
    print("Solution found!")
    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution found")
