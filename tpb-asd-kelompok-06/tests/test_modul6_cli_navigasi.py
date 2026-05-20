import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import Graph, BSTGedung, bfs

def test_cli_components_exist():
    g = Graph()
    bst = BSTGedung()

    g.add_node("A1", "Test")
    bst.insert("A1", "Test")

    assert "A1" in g.adj
    assert bst.search("A1") == "Test"
