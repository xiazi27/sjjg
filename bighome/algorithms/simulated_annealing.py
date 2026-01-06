import math
import random

def path_length(path, dist):
    length = 0
    for i in range(len(path) - 1):
        length += dist[path[i]][path[i + 1]]
    return length


def generate_neighbor(path):
    new_path = path[:]
    n = len(path)
    i = random.randint(1, n - 2)
    j = random.randint(1, n - 2)

    if i == j:
        j = (j + 1) % (n - 1)
        if j == 0:
            j = 1

    new_path[i], new_path[j] = new_path[j], new_path[i]
    return new_path


def simulated_annealing(path, dist, T=1000, T_min=1e-3, alpha=0.98):
    current = path[:]
    best = path[:]
    current_len = best_len = path_length(current, dist)

    while T > T_min:
        new = generate_neighbor(current)
        new_len = path_length(new, dist)
        delta = new_len - current_len

        if delta < 0 or random.random() < math.exp(-delta / T):
            current, current_len = new, new_len
            if current_len < best_len:
                best, best_len = current[:], current_len

        T *= alpha

    return best, best_len