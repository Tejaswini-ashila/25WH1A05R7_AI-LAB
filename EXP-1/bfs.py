from collections import deque

maze = [
    ['S', 'E', 'B', 'E', 'E'],
    ['E', 'E', 'B', 'E', 'B'],
    ['B', 'E', 'E', 'E', 'E'],
    ['B', 'B', 'B', 'E', 'B'],
    ['E', 'E', 'E', 'E', 'G']
]
rows = 5
col = 5
queue = deque()
v = [[False] * col for _ in range(rows)]
p= {}
start = (0, 0)
goal = (4, 4)
queue.append(start)
v[start[0]][start[1]] = True
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while queue:
    current = queue.popleft()

    if current == goal:
        break

    r, c = current

    for dr, dc in directions:
        nr = r + dr
        nc = c + dc

        if (0 <= nr < rows and
            0 <= nc < col and
            maze[nr][nc] != 'B' and
            not v[nr][nc]):

            v[nr][nc] = True
            p[(nr, nc)] = current
            queue.append((nr, nc))

if v[goal[0]][goal[1]]:
    path = []
    current = goal

    while current != start:
        path.append(current)
        current = p[current]

    path.append(start)
    path.reverse()

    print("Shortest Path:")
    for p in path:
        print(p)

    print("Shortest Distance:", len(path) - 1)

else:
    print("No path found")