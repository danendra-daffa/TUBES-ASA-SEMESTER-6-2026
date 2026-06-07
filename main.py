from graph_data import graph, heuristic

from algoritma import (
    ucs,
    greedy_bfs,
    astar,
    bellman_ford,
    dynamic_programming
)

start = "KNO"
goal = "UPG"

results = []

results.append(
    ("UCS", *ucs(graph, start, goal))
)

results.append(
    ("Greedy BFS",
     *greedy_bfs(
         graph,
         heuristic,
         start,
         goal
     ))
)

results.append(
    ("A*",
     *astar(
         graph,
         heuristic,
         start,
         goal
     ))
)

results.append(
    ("Bellman-Ford",
     *bellman_ford(
         graph,
         start,
         goal
     ))
)

results.append(
    ("Dynamic Programming",
     *dynamic_programming(
         graph,
         heuristic,
         start,
         goal
     ))
)

print("=" * 60, flush=True)
print("OPTIMASI RUTE PENERBANGAN INDONESIA", flush=True)
print(f"{start} -> {goal}", flush=True)
print("=" * 60, flush=True)

for name, path, cost, nodes, t in results:

    print(flush=True)

    print(name, flush=True)

    print(
        "Rute       :",
        " -> ".join(path),
        flush=True
    )

    print(
        f"Jarak      : {cost} km",
        flush=True
    )

    print(
        f"Node Visit : {nodes}",
        flush=True
    )

    print(
        f"Waktu      : {t:.8f} detik",
        flush=True
    )

from visualisasi import *
visualize_graph(graph)
plot_nodes()
plot_execution_time()