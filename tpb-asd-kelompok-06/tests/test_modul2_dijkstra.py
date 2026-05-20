from src.main import Graph, dijkstra

def test_dijkstra_simple():
    g = Graph()

    g.add_node("A", "A")
    g.add_node("B", "B")
    g.add_node("C", "C")

    g.add_edge("A", "B", 10)
    g.add_edge("B", "C", 20)

    dist, parent = dijkstra(g, "A")

    assert dist["C"] == 30
    assert parent["C"] == "B"
