# Unit Test Modul 2 - Dijkstra & Reconstruct Path
# Smart Campus Navigation - Kelompok 6 UNY 2025/2026
# Unit Test Modul 2 - Dijkstra & Reconstruct Path
# Smart Campus Navigation - Kelompok 6 UNY 2025/2026

import heapq

def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph.adj}
    parent = {node: None for node in graph.adj}

    dist[source] = 0

    pq = [(0, source)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph.neighbors(current_node):

            distance = current_dist + weight

            if distance < dist[neighbor]:
                dist[neighbor] = distance
                parent[neighbor] = current_node

                heapq.heappush(pq, (distance, neighbor))

    return dist, parent


def reconstruct_path(parent, start, end):
    path = []

    current = end

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    if path[0] != start:
        return []

    return path

# Mock Graph sederhana untuk testing
class MockGraphKampus:
    def __init__(self):
        self.adj = {
            'GerbangUtama': None,
            'Rektorat': None,
            'FT_GedungA': None,
            'Perpustakaan': None,
            'Stadion': None
        }
    def neighbors(self, u):
        # Simulasi jalan antar gedung UNY (meter)
        edges = {
            'GerbangUtama': [('Rektorat', 150), ('FT_GedungA', 300)],
            'Rektorat':     [('Perpustakaan', 200), ('FT_GedungA', 100)],
            'FT_GedungA':   [('Stadion', 250)],
            'Perpustakaan': [('Stadion', 180)],
            'Stadion':      []
        }
        return edges.get(u, [])


def test_dijkstra_source_nol():
    """Jarak dari source ke dirinya sendiri harus 0."""
    g = MockGraphKampus()
    dist, _ = dijkstra(g, 'GerbangUtama')
    assert dist['GerbangUtama'] == 0
    print("✅ test_dijkstra_source_nol LULUS")


def test_dijkstra_jarak_langsung():
    """Jarak langsung ke tetangga harus sesuai bobot edge."""
    g = MockGraphKampus()
    dist, _ = dijkstra(g, 'GerbangUtama')
    assert dist['Rektorat'] == 150
    assert dist['FT_GedungA'] == 250  # min(300, 150+100)
    print("✅ test_dijkstra_jarak_langsung LULUS")


def test_dijkstra_jarak_tidak_langsung():
    """Jarak tidak langsung harus lewat jalur terpendek."""
    g = MockGraphKampus()
    dist, _ = dijkstra(g, 'GerbangUtama')
    # GerbangUtama->Rektorat->Perpustakaan = 150+200 = 350
    assert dist['Perpustakaan'] == 350
    print("✅ test_dijkstra_jarak_tidak_langsung LULUS")


def test_dijkstra_jalur_terpendek_stadion():
    """Test jalur terpendek ke Stadion."""
    g = MockGraphKampus()
    dist, _ = dijkstra(g, 'GerbangUtama')
    # GerbangUtama->Rektorat->Perpustakaan->Stadion = 150+200+180 = 530
    # GerbangUtama->Rektorat->FT->Stadion = 150+100+250 = 500
    # GerbangUtama->FT->Stadion = 300+250 = 550
    assert dist['Stadion'] == 500
    print("✅ test_dijkstra_jalur_terpendek_stadion LULUS")


def test_reconstruct_path_normal():
    """Test rekonstruksi jalur dari Gerbang ke Perpustakaan."""
    g = MockGraphKampus()
    _, parent = dijkstra(g, 'GerbangUtama')
    path = reconstruct_path(parent, 'GerbangUtama', 'Perpustakaan')
    assert path[0] == 'GerbangUtama'
    assert path[-1] == 'Perpustakaan'
    assert len(path) > 1
    print(f"✅ test_reconstruct_path_normal LULUS: {' -> '.join(path)}")


def test_reconstruct_path_ke_diri_sendiri():
    """Test rekonstruksi jalur ke node itu sendiri."""
    g = MockGraphKampus()
    _, parent = dijkstra(g, 'GerbangUtama')
    path = reconstruct_path(parent, 'GerbangUtama', 'GerbangUtama')
    assert path == ['GerbangUtama']
    print("✅ test_reconstruct_path_ke_diri_sendiri LULUS")


def test_reconstruct_path_tidak_terhubung():
    """Test jalur ke node yang tidak terhubung mengembalikan list kosong."""
    g = MockGraphKampus()
    # Tambah node terisolasi
    g.adj['NodeTerisolasi'] = None
    _, parent = dijkstra(g, 'GerbangUtama')
    path = reconstruct_path(parent, 'GerbangUtama', 'NodeTerisolasi')
    assert path == []
    print("✅ test_reconstruct_path_tidak_terhubung LULUS")


# Jalankan semua test
if __name__ == '__main__':
    print("=" * 50)
    print("Unit Test Modul 2 - Dijkstra")
    print("Smart Campus Navigation - Kelompok 6 UNY")
    print("=" * 50)

    test_dijkstra_source_nol()
    test_dijkstra_jarak_langsung()
    test_dijkstra_jarak_tidak_langsung()
    test_dijkstra_jalur_terpendek_stadion()
    test_reconstruct_path_normal()
    test_reconstruct_path_ke_diri_sendiri()
    test_reconstruct_path_tidak_terhubung()

    print("=" * 50)
    print("✅ SEMUA TEST MODUL 2 LULUS!")
    print("=" * 50)
