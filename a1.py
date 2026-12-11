import heapq
import matplotlib.pyplot as plt

# 1. Create grid
grid = [
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,1,0],
    [1,1,0,0,0],
    [0,0,0,1,0]
]

start = (0,0)
goal = (4,4)

# 2. Heuristic function (Manhattan distance)
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# 3. A* algorithm
def astar(grid, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_cost = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            break

        x, y = current

        # 4 directions
        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x+dx, y+dy

            if 0 <= nx < 5 and 0 <= ny < 5:
                if grid[nx][ny] == 1:
                    continue

                new_cost = g_cost[current] + 1

                if (nx, ny) not in g_cost or new_cost < g_cost[(nx, ny)]:
                    g_cost[(nx, ny)] = new_cost
                    f_cost = new_cost + heuristic((nx, ny), goal)
                    heapq.heappush(open_list, (f_cost, (nx, ny)))
                    came_from[(nx, ny)] = current

    # Build path
    path = []
    node = goal
    while node != start:
        path.append(node)
        node = came_from[node]
    path.append(start)
    path.reverse()

    return path

# Run
path = astar(grid, start, goal)

# 4. Visualization
plt.imshow(grid, cmap='gray_r')

for (x,y) in path:
    plt.text(y, x, '•', color='red', fontsize=20, ha='center')

plt.title("A* Path Finding")
plt.show()
