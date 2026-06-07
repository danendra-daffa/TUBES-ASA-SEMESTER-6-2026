import heapq
import time
from functools import lru_cache


def reconstruct_path(parent, start, goal):
    path = []

    current = goal

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)

    return path[::-1]


# =====================
# UCS
# =====================

def ucs(graph, start, goal):

    start_time = time.perf_counter()

    pq = [(0, start)]

    visited = set()

    parent = {}

    node_count = 0

    while pq:

        cost, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        node_count += 1

        if node == goal:

            exec_time = time.perf_counter() - start_time

            return (
                reconstruct_path(parent, start, goal),
                cost,
                node_count,
                exec_time
            )

        for neighbor, weight in graph[node].items():

            if neighbor not in visited:

                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (cost + weight, neighbor)
                )


# =====================
# GREEDY BFS
# =====================

def greedy_bfs(graph, heuristic, start, goal):

    start_time = time.perf_counter()

    pq = [(heuristic[start], start)]

    visited = set()

    parent = {}

    node_count = 0

    while pq:

        _, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        node_count += 1

        if node == goal:

            path = reconstruct_path(parent, start, goal)

            cost = 0

            for i in range(len(path)-1):
                cost += graph[path[i]][path[i+1]]

            exec_time = time.perf_counter() - start_time

            return path, cost, node_count, exec_time

        for neighbor in graph[node]:

            if neighbor not in visited:

                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (heuristic[neighbor], neighbor)
                )


# =====================
# A STAR
# =====================

def astar(graph, heuristic, start, goal):

    start_time = time.perf_counter()

    pq = [(heuristic[start], 0, start)]

    parent = {}

    visited = set()

    node_count = 0

    while pq:

        f, g, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        node_count += 1

        if node == goal:

            exec_time = time.perf_counter() - start_time

            return (
                reconstruct_path(parent, start, goal),
                g,
                node_count,
                exec_time
            )

        for neighbor, cost in graph[node].items():

            if neighbor not in visited:

                parent[neighbor] = node

                new_g = g + cost

                new_f = new_g + heuristic[neighbor]

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor)
                )


# =====================
# BELLMAN FORD
# =====================

def bellman_ford(graph, start, goal):

    start_time = time.perf_counter()

    dist = {
        node: float('inf')
        for node in graph
    }

    parent = {}

    dist[start] = 0

    vertices = list(graph.keys())

    for _ in range(len(vertices)-1):

        for u in graph:

            for v, w in graph[u].items():

                if dist[u] + w < dist[v]:

                    dist[v] = dist[u] + w

                    parent[v] = u

    exec_time = time.perf_counter() - start_time

    return (
        reconstruct_path(parent, start, goal),
        dist[goal],
        len(vertices),
        exec_time
    )


# =====================
# DYNAMIC PROGRAMMING
# =====================

def dynamic_programming(graph, heuristic, start, goal):

    start_time = time.perf_counter()

    visited_counter = [0]

    @lru_cache(None)
    def solve(node):

        visited_counter[0] += 1

        if node == goal:
            return 0, [goal]

        best_cost = float('inf')
        best_path = []

        for nxt, cost in graph[node].items():

            if heuristic[nxt] < heuristic[node]:

                nxt_cost, nxt_path = solve(nxt)

                total = cost + nxt_cost

                if total < best_cost:

                    best_cost = total

                    best_path = [node] + nxt_path

        return best_cost, best_path

    cost, path = solve(start)

    exec_time = time.perf_counter() - start_time

    return (
        path,
        cost,
        visited_counter[0],
        exec_time
    )