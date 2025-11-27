from collections import deque
from typing import List

def bfs(graph: List[List[int]], start: int) -> List[int]:
    """
    graph: adjacency list, graph[u] contains all neighbors v of u
    start: starting node index
    returns: list of distances from start to every node ( -1 if unreachable )
    """
    n = len(graph)
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

# Example usage
if __name__ == "__main__":
    # Graph: 0-1-2 with 0 connected to 3
    graph = [
        [1, 3],    # neighbors of 0
        [0, 2],    # neighbors of 1
        [1],       # neighbors of 2
        [0]          # neighbors of 3
    ]
    print("BFS distances from node 0:", bfs(graph, 0))
    # Expected: [0, 1, 2, 1]