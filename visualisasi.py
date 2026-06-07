import networkx as nx
import matplotlib.pyplot as plt


def visualize_graph(graph):

    G = nx.Graph()

    for node in graph:
        for neighbor, weight in graph[node].items():
            G.add_edge(node, neighbor, weight=weight)

    plt.figure(figsize=(10, 7))

    pos = nx.spring_layout(
        G,
        seed=42
    )

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2500,
        node_color="lightblue",
        font_size=10,
        font_weight="bold"
    )

    edge_labels = nx.get_edge_attributes(
        G,
        'weight'
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    plt.title(
        "Representasi Graf Jaringan Penerbangan Indonesia"
    )

    plt.savefig(
        "graf_penerbangan.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

def plot_nodes():

    algorithms = [
        "UCS",
        "Greedy BFS",
        "A*",
        "Bellman-Ford",
        "Dynamic Programming"
    ]

    nodes = [
        7,
        5,
        5,
        10,
        9
    ]

    plt.figure(figsize=(8,5))

    plt.bar(
        algorithms,
        nodes
    )

    plt.ylabel("Jumlah Node")

    plt.title(
        "Perbandingan Node yang Dikunjungi"
    )

    plt.savefig(
        "node_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

def plot_execution_time():

    algorithms = [
        "A*",
        "Greedy BFS",
        "UCS",
        "Dynamic Programming",
        "Bellman-Ford"
    ]

    execution_time = [
        0.00001030,
        0.00001510,
        0.00002180,
        0.00004250,
        0.00010120
    ]

    plt.figure(figsize=(8,5))

    plt.bar(
        algorithms,
        execution_time
    )

    plt.ylabel("Detik")

    plt.title(
        "Perbandingan Waktu Eksekusi"
    )

    plt.savefig(
        "execution_time.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()