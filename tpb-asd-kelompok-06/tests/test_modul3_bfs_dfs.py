from src.main import Graph, bfs, dfs

def test_bfs():
    g = Graph()
    g.add_node("A", "A")
    g.add_node("B", "B")
    g.add_node("C", "C")

    g.add_edge("A", "B", 1)
    g.add_edge("B", "C", 1)

    result = bfs(g, "A")

    assert result[0] == "A"
    assert "C" in result


def test_dfs():
    g = Graph()
    g.add_node("A", "A")
    g.add_node("B", "B")
    g.add_node("C", "C")

    g.add_edge("A", "B", 1)
    g.add_edge("A", "C", 1)

    result = dfs(g, "A")

    assert "A" in result
    assert "B" in result or "C" in result
