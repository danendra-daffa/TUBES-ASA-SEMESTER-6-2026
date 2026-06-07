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

print("=" * 60)
print("OPTIMASI RUTE PENERBANGAN INDONESIA")
print(f"{start} -> {goal}")
print("=" * 60)

for name, path, cost, nodes, t in results:

    print()

    print(name)

    print(
        "Rute       :",
        " -> ".join(path)
    )

    print(
        f"Jarak      : {cost} km"
    )

    print(
        f"Node Visit : {nodes}"
    )

    print(
        f"Waktu      : {t:.8f} detik"
    )

from visualisasi import *
visualize_graph(graph)
plot_nodes()
plot_execution_time()