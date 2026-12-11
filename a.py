import heapq

def astar(graph, start, goal, h):
    open_list = []
    heapq.heappush(open_list, (0, start))
    g = {start: 0}
    parent = {start: None}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            break

        for neighbor, cost in graph[current]:
            new_g = g[current] + cost

            if neighbor not in g or new_g < g[neighbor]:
                g[neighbor] = new_g
                f = new_g + h[neighbor]
                heapq.heappush(open_list, (f, neighbor))
                parent[neighbor] = current

    path = []
    node = goal
    while node:
        path.append(node)
        node = parent[node]

    return path[::-1]


graph = {
    'A':[('B',1),('C',3)],
    'B':[('D',3),('E',1)],
    'C':[('F',5)],
    'D':[('G',2)],
    'E':[('G',3)],
    'F':[('G',2)],
    'G':[]
}

h = {
    'A':7,'B':6,'C':5,
    'D':3,'E':2,'F':2,'G':0
}

print(astar(graph,'A','G',h))
