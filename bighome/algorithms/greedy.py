import math

def distance_matrix(spots):
    n = len(spots)
    dist = [[0] * n for _ in range(n)]
    for i in range(n):
        xi, yi = spots[i]['latitude'], spots[i]['longitude']
        for j in range(n):
            xj, yj = spots[j]['latitude'], spots[j]['longitude']
            dist[i][j] = math.sqrt((xi - xj) ** 2 + (yi - yj) ** 2)
    return dist


def greedy_path(start, dist):
    n = len(dist)
    visited = [False] * n
    path = [start]
    visited[start] = True
    current = start

    for _ in range(n - 1):
        next_node = -1
        min_dist = float("inf")
        for i in range(n):
            if not visited[i] and dist[current][i] < min_dist:
                min_dist = dist[current][i]
                next_node = i
        visited[next_node] = True
        path.append(next_node)
        current = next_node

    path.append(start)
    return path