import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import Graph, deteksi_terisolasi

def test_isolated():
    g = Graph()

    g.add_node("A1", "Gateway")
    g.add_node("B1", "Terisolasi")

    # hanya A1 terhubung
    g.add_edge("A1", "A1", 1)

    result = deteksi_terisolasi(g, "A1")

    # B1 harus terdeteksi terisolasi
    assert any(x[0] == "B1" for x in result)
