

maze = [
    ['S', 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 'G']
]
start = (0, 0)
goal = (3, 3)

ROWS, COLS = len(maze), len(maze[0])
moves = [(0,1), (1,0), (0,-1), (-1,0)]  
#============================================
# Depth-First Search (DFS) Implementation
def dfs(r, c, visited, path):
    # خارج الحدود أو حائط أو اتزار قبل كده
    if r < 0 or r >= ROWS or c < 0 or c >= COLS or maze[r][c] == 1 or (r,c) in visited:
        return False

    visited.add((r, c))
    path.append((r, c))

    # لو وصلنا للهدف
    if maze[r][c] == 'G':
        return True

    # جرّب كل الاتجاهات
    for dr, dc in moves:
        if dfs(r + dr, c + dc, visited, path):
            return True

    # رجوع للخلف (dead end)
    path.pop()
    return False

# تشغيل DFS
visited = set()
path = []

dfs(0, 0, visited, path)

print("Path found:", path)
print("=================================")
##########################################
# Maze Pathfinding using Breadth-First Search (BFS)
from collections import deque

def bfs_maze(maze, start, goal):
    rows = len(maze)
    cols = len(maze[0])

    # الاتجاهات: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    queue = deque()
    queue.append((start, [start]))  # (current_position, path)
    visited = set()
    visited.add(start)

    while queue:
        (x, y), path = queue.popleft()

        # لو وصلنا للهدف
        if (x, y) == goal:
            return path

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if (0 <= nx < rows and
                0 <= ny < cols and
                maze[nx][ny] == 0 and
                (nx, ny) not in visited):

                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None
# Run BFS
path = bfs_maze(maze, start, goal)

if path:
    print("Path found:")
    print(path)
else:
    print("No path found")
print("=================================")

####################################################
# Maze Pathfinding using Uniform Cost Search (UCS)
import heapq

def ucs_maze(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    
    # الاتجاهات: فوق، تحت، يسار، يمين
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    
    # Priority Queue: كل عنصر (تكلفة، موقع، path)
    pq = []
    heapq.heappush(pq, (0, start, [start]))
    
    visited = set()
    
    while pq:
        cost, (x, y), path = heapq.heappop(pq)
        
        # لو وصلنا الهدف
        if (x, y) == goal:
            return cost, path
        
        if (x, y) in visited:
            continue
        
        visited.add((x, y))
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # نتأكد داخل حدود المتاهة ومش حائط
            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] != 1:
                    heapq.heappush(
                        pq,
                        (cost + 1, (nx, ny), path + [(nx, ny)])
                    )
    
    return None, None  

# -----------------------------

cost, path = ucs_maze(maze, start, goal)

if path:
    print("Cost:", cost)
    print("Path:", path)
else:
    print("No path found!")
print("=================================")
####################################################
# Maze Pathfinding using A* Search Algorithm
import heapq

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0
        self.h = 0
        self.f = 0

    def __lt__(self, other):
        return self.f < other.f


def astar(maze, start, goal):
    open_list = []
    closed_list = set()

    start_node = Node(start)
    goal_node = Node(goal)

    heapq.heappush(open_list, start_node)

    while open_list:
        current = heapq.heappop(open_list)
        closed_list.add(current.position)

        if current.position == goal_node.position:
            path = []
            while current:
                path.append(current.position)
                current = current.parent
            return path[::-1]

        moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for move in moves:
            new_pos = (
                current.position[0] + move[0],
                current.position[1] + move[1]
            )

            if (new_pos[0] < 0 or new_pos[0] >= len(maze) or
                new_pos[1] < 0 or new_pos[1] >= len(maze[0])):
                continue

            if maze[new_pos[0]][new_pos[1]] == 1:
                continue

            if new_pos in closed_list:
                continue

            child = Node(new_pos, current)
            child.g = current.g + 1
            child.h = abs(new_pos[0] - goal[0]) + abs(new_pos[1] - goal[1])
            child.f = child.g + child.h

            heapq.heappush(open_list, child)

    return None

# Run A* Search

path = astar(maze, start, goal)
print("Shortest Path:", path)

####################################################
print("=================================")

##########################################
# Maze Pathfinding using Iterative Deepening Search (IDS)


# Directions: Right, Left, Down, Up

def find_start(maze):
    for r in range(ROWS):
        for c in range(COLS):
            if maze[r][c] == 'S':
                return (r, c)

def is_valid(r, c, visited):
    return (
        0 <= r < ROWS and
        0 <= c < COLS and
        maze[r][c] != 1 and
        (r, c) not in visited
    )

def depth_limited_search(r, c, depth, visited, path):
    if maze[r][c] == 'G':
        path.append((r, c))
        return True

    if depth == 0:
        return False

    visited.add((r, c))
    path.append((r, c))

    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if is_valid(nr, nc, visited):
            if depth_limited_search(nr, nc, depth - 1, visited, path):
                return True

    path.pop()
    return False

def iterative_deepening_search():
    start = find_start(maze)

    for depth in range(ROWS * COLS):
        visited = set()
        path = []
        if depth_limited_search(start[0], start[1], depth, visited, path):
            return path

    return None

# Run IDS
result = iterative_deepening_search()

if result:
    print("Path found:")
    print(result)
else:
    print("No path found")

##########################################
