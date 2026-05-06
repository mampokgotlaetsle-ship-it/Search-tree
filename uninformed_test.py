import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# 1. Graph representation based on the PDF diagram
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

# --- Search Algorithms ---

# Breadth-First Search (BFS)
def bfs(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited


# Depth-First Search (DFS)
def dfs(graph, start):
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.append(node)

            # Reverse to keep traversal order predictable
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited


# Depth-Limited Search (DLS) for IDDFS
def depth_limited_search(graph, node, depth_limit, visited):
    if depth_limit < 0:
        return

    visited.append(node)

    if depth_limit == 0:
        return

    for neighbor in graph.get(node, []):
        depth_limited_search(graph, neighbor, depth_limit - 1, visited)


# Iterative Deepening Depth-First Search (IDDFS)
def iddfs(graph, start, max_depth):
    """
    Returns traversal per depth (correct IDDFS behavior)
    """
    result = {}

    for depth in range(max_depth + 1):
        visited = []
        depth_limited_search(graph, start, depth, visited)
        result[depth] = visited

    return result


# --- Graph Visualization ---

G = nx.DiGraph()

# Add edges based on the constructed dictionary
for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

# Set exact positions to mirror the PDF's layout (hierarchical tree)
pos = {
    'A': (0, 0),
    'B': (-1.5, -1),
    'C': (1.5, -1),
    'D': (-2.5, -2),
    'E': (-0.5, -2),
    'F': (1.5, -2),
    'G': (-0.5, -3)
}

# Draw graph
plt.figure(figsize=(6, 5))

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold',
    arrows=True
)

plt.title("Graph Representation")
plt.show()


# --- Algorithm Execution ---
if __name__ == "__main__":
    print("BFS:", bfs(graph, 'A'))
    print("DFS:", dfs(graph, 'A'))
    # The depth limit for IDDFS is 3, based on the deepest path to node G
    print("IDDFS:", iddfs(graph, 'A', max_depth=3))