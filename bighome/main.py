import math
import random

spots = [
    {"name": "南门校史长廊", "latitude": 119.94412051678121, "longitude":31.866171545717513},
    {"name": "文新楼", "latitude": 119.94493308355900, "longitude": 31.866744456773304},
    {"name": "明湖", "latitude": 119.94486277882051, "longitude": 31.868543754722413},
    {"name": "图书馆", "latitude":119.94521818125855, "longitude": 31.869695171772970},
    {"name": "体育馆", "latitude": 119.94021622101931, "longitude": 31.868465502556152},
    {"name": "驿站", "latitude": 119.94610010574846, "longitude": 31.872825164840340},
    {"name": "北门小吃街", "latitude": 119.94561307276275, "longitude": 31.877251687870952},
    {"name": "钟楼", "latitude": 119.94569205107288, "longitude": 31.874121845166723},
    {"name": "常工明都酒店", "latitude": 119.94758929833213, "longitude": 31.872653802794250},
    {"name": "文化艺术中心", "latitude": 119.94316886851232, "longitude": 31.868461538710292},
    {"name": "镜湖", "latitude": 119.94509672116305, "longitude": 31.875456807897045},
    {"name": "生活区商业街", "latitude": 119.94279887661779, "longitude": 31.871512732033032}
]

def distance_matrix(spots):
    n=len(spots)
    dist=[[0]*n for _ in range(n)]
    for i in range (n):
        xi,yi=spots[i]['latitude'],spots[i]['longitude']
        for j in range(n):
            xj,yj=spots[j]['latitude'],spots[j]['longitude']
            dist[i][j]=math.sqrt((xi - xj) ** 2 + (yi - yj) ** 2)
    return dist
dist_matrix = distance_matrix(spots)

def path_length(path, dist_matrix):
    total_length = 0
    for i in range(len(path) - 1):
        total_length += dist_matrix[path[i]][path[i + 1]]
    return total_length

def generate_neighbor(path):
    new_path = path[:]
    i, j = random.sample(range(1, len(path) - 1), 2)
    new_path[i], new_path[j] = new_path[j], new_path[i]
    return new_path

def greedy_path(start, dist):
    n = len(dist)
    visited = [False] * n
    path = [start]
    visited[start] = True
    current = start

    for _ in range(n - 1):
        next_node = None
        min_dist = float("inf")

        for j in range(n):
            if not visited[j] and dist[current][j] < min_dist:
                min_dist = dist[current][j]
                next_node = j

        path.append(next_node)
        visited[next_node] = True
        current = next_node

    # 回到起点，形成闭合路径
    path.append(start)
    return path

# if __name__ == "__main__":
#     dist_matrix = distance_matrix(spots)

#     start_node = 0  # 从校门出发
#     greedy_result = greedy_path(start_node, dist_matrix)

#     length = path_length(greedy_result, dist_matrix)

#     print("贪心路径:", greedy_result)
#     print("贪心路径长度:", round(length, 2))

def simulated_annealing(initial_path, dist,
                        T=1000.0,
                        T_min=1e-3,
                        alpha=0.995,
                        max_iter=1000):
    """
    模拟退火算法
    """
    current_path = initial_path[:]
    current_length = path_length(current_path, dist)

    best_path = current_path[:]
    best_length = current_length

    while T > T_min:
        for _ in range(max_iter):
            new_path = generate_neighbor(current_path)
            new_length = path_length(new_path, dist)

            delta = new_length - current_length

            if delta < 0 or random.random() < math.exp(-delta / T):
                current_path = new_path
                current_length = new_length

                if current_length < best_length:
                    best_path = current_path[:]
                    best_length = current_length

        T *= alpha  # 降温

    return best_path, best_length

if __name__ == "__main__":
    dist_matrix = distance_matrix(spots)

    start = 0
    greedy_result = greedy_path(start, dist_matrix)
    greedy_length = path_length(greedy_result, dist_matrix)

    print("贪心路径长度:", round(greedy_length, 2))

    best_path, best_length = simulated_annealing(greedy_result, dist_matrix)

    print("模拟退火路径长度:", round(best_length, 2))
    print("优化后路径:", best_path)

def path_to_coords(path, spots):
    """
    把路径编号序列转成 Leaflet 可用的坐标
    """
    coords = []
    for idx in path:
        spot = spots[idx]
        coords.append([spot["longitude"], spot["latitude"]])
    return coords
