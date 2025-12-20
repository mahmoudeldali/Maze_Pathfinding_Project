# Maze_Pathfinding_Project
Maze Pathfinding Algorithms

This project demonstrates different search algorithms used to solve a maze pathfinding problem.
Each team member implemented a specific algorithm using the same maze example to allow fair comparison.

🧩 Maze Problem Description

The maze is represented as a 2D grid:
S : Start position
G : Goal position
0 : Free cell
1 : Wall (blocked cell)

The objective is to find a valid path from Start (S) to Goal (G).
maze = [
    ['S', 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 'G']
]

start = (0, 0)
goal = (3, 3)


Allowed moves:(Up-Down-Left-Right)

👥 Team Members & Contributions:

Team Member	Algorithm Implemented
@Abd Elrahman Saad	Depth-First Search (DFS)
@Mostafa Zyada	Breadth-First Search (BFS)
@Shahd Elsawy	A* Search
@Ibrahim Neamatallah	Uniform Cost Search (UCS)
Mahmoud Eldaly	Iterative Deepening Search (IDS)

⚙️ Implemented Algorithms

Each algorithm:
Uses the same maze
Finds a path from S to G
Calculates:
Path Length
Nodes Explored

⭐ Example: A* Search
A* uses the evaluation function:
f(n) = g(n) + h(n)
g(n) → cost from start to node n
h(n) → heuristic estimate from n to goal (Manhattan Distance)
A* always expands the node with the lowest f(n).
