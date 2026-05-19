import time
from src.main import Graph, GEDUNG_DATA, generate_edges, dijkstra, bfs, dfs


def build_graph(n):
    g = Graph()

    nodes = GEDUNG_DATA[:n]

    for nid, name in nodes:
        g.add_node(nid, name)

    edges = generate_edges(nodes)

    for u, v, w in edges:
        g.add_edge(u, v, w)

    return g


def measure(func, *args):
    start = time.perf_counter()
    func(*args)
    end = time.perf_counter()
    return (end - start) * 1000  # ms


sizes = [10, 30, 60]

print("\n=== EXPERIMENT RUNTIME SMART CAMPUS ===\n")

print("=== DIJKSTRA ===")
for s in sizes:
    g = build_graph(s)
    print(f"{s} nodes -> {measure(dijkstra, g, 'A1'):.4f} ms")

print("\n=== BFS ===")
for s in sizes:
    g = build_graph(s)
    print(f"{s} nodes -> {measure(bfs, g, 'A1'):.4f} ms")

print("\n=== DFS ===")
for s in sizes:
    g = build_graph(s)
    print(f"{s} nodes -> {measure(dfs, g, 'A1'):.4f} ms")
