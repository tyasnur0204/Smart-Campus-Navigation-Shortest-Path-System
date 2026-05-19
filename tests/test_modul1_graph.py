from src.main import Graph

def test_add_node_and_edge():
    g = Graph()
    g.add_node("A", "A1")
    g.add_node("B", "B1")

    g.add_edge("A", "B", 100)

    assert g.is_connected("A", "B") is True
    assert g.is_connected("B", "A") is True


def test_neighbors():
    g = Graph()
    g.add_node("A", "A1")
    g.add_node("B", "B1")

    g.add_edge("A", "B", 50)

    neighbors = g.neighbors("A")
    assert ("B", 50) in neighbors
