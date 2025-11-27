def dfs(graph, start):
    """
    graph: adjacency list
    start: starting node index
    returns: a list of nodes in the order they are first visited (preorder)
    """
    n = len(graph)
    visited = [False] * n
    stack = [start]
    order = []
    while stack:
        u = stack.pop()
        if not visited[u]:
            visited[u] = True
            order.append(u)
            # Push neighbors in reverse order so that smaller indices are processed first
            for v in graph[u][::-1]:
                if not visited[v]:
                    stack.append(v)
    return order

# Example usage
if __name__ == "__main__":
    graph = [
        [1, 3],    # 0
        [0, 2],    # 1
        [1],       # 2
        [0]          # 3
    ]
    print("DFS visitation order from node 0:", dfs(graph, 0))