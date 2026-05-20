import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import BSTGedung

def test_bst_insert_search():
    bst = BSTGedung()

    bst.insert("A2", "Rektorat")
    bst.insert("A1", "Gerbang")

    assert bst.search("A2") == "Rektorat"
    assert bst.search("A1") == "Gerbang"


def test_bst_inorder():
    bst = BSTGedung()

    bst.insert("B", "B")
    bst.insert("A", "A")
    bst.insert("C", "C")

    result = bst.inorder()

    assert result[0].startswith("[A]")
