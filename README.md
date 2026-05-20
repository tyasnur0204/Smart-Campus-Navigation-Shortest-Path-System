# 🏫 Smart Campus Navigation — Shortest Path System
### Sistem Navigasi Kampus Cerdas berbasis Struktur Data Graf

---

## 📋 Informasi Proyek

| | |
|---|---|
| **Mata Kuliah** | Algoritma dan Struktur Data |
| **Universitas** | Universitas Negeri Yogyakarta (UNY) |
| **Program Studi** | Teknik Elektro |
| **Dosen Pengampu** | Dr. Eng. Aji Ery Burhandenny, S.T., M.AIT. |

---

## 👥 Anggota Kelompok 6

| No | Nama | NIM |
|---|---|---|
| 1 | Edwar Ardhianto | 25051030045 |
| 2 | Achmad Fauzi | 25051030050 |
| 3 | Tyas Nur Hidayat | 25051030070 |
| 4 | Naufal August May | 25051030071 |

---

## 📌 Deskripsi Proyek

Smart Campus Navigation adalah sistem navigasi kampus berbasis CLI yang mensimulasikan pencarian jalur terpendek antar gedung di lingkungan kampus UNY. Sistem ini dibangun menggunakan struktur data fundamental seperti **Graf Adjacency List berbasis Linked List**, **BST**, **Queue**, dan **Stack** — tanpa menggunakan library graph eksternal.

---

## 🗂️ Struktur Proyek

```
📦 Smart-Campus-Navigation/
├── 📁 src/
│   ├── 📁 data_structures/
│   │   ├── bst.py                # Binary Search Tree
│   │   ├── graph.py              # Graf Adjacency List Linked List
│   │   ├── linked_list.py        # Linked List
│   │   ├── queue_ll.py           # Queue berbasis Linked List
│   │   └── stack.py              # Stack berbasis Linked List
│   ├── 📁 modules/
│   │   ├── __init__.py
│   │   ├── modul1_graph.py       # Implementasi Graf + EdgeNode
│   │   ├── modul2_dijkstra.py    # Algoritma Dijkstra (O(V²+E))
│   │   ├── modul3_bfs_dfs.py     # BFS & DFS berbasis Queue/Stack LL
│   │   ├── modul4_bst.py         # BST Direktori Gedung
│   │   ├── modul5_isolasi.py     # Deteksi Gedung Terisolasi
│   │   └── modul6_cli navigasi.py# CLI Navigasi Interaktif
│   └── main.py                   # Entry point utama
├── 📁 experiments/
│   ├── benchmark.py              # Script eksperimen runtime
│   ├── runtime_results.csv       # Data hasil benchmark
│   └── runtime_plot.png          # Grafik perbandingan runtime
├── 📁 tests/
│   ├── test_modul1_graph.py
│   ├── test_modul2_dijkstra.py
│   ├── test_modul3_bfs_dfs.py
│   ├── test_modul4_bst.py
│   ├── test_modul5_isolasi.py
│   └── test_modul6_cli_navigasi.py
├── 📁 docs/                      # Laporan & dokumentasi
├── 📁 AI_Log/                    # Log penggunaan AI
├── .gitignore
└── README.md
```

---

## ⚙️ Algoritma & Struktur Data

### 1. Graf — Adjacency List Linked List (`modul1_graph.py`)
- Representasi graf berbobot tak-berarah menggunakan linked list
- Tiap node menyimpan linked list tetangga (`EdgeNode`)
- `add_node(id, nama)` → O(1)
- `add_edge(u, v, bobot)` → O(1)
- `neighbors(u)` → O(deg(u))

### 2. Dijkstra — O(V² + E) (`modul2_dijkstra.py`)
- Mencari jalur terpendek dari satu sumber ke semua node
- Implementasi dengan array sederhana (tanpa heap library)
- `dijkstra(graph, source)` → `(dist, parent)`
- `reconstruct_path(parent, source, target)` → `List[str]`

### 3. BFS & DFS — O(V + E) (`modul3_bfs_dfs.py`)
- BFS menggunakan **Queue berbasis Linked List** (bukan `collections.deque`)
- DFS menggunakan **Stack berbasis Linked List** (bukan list Python)

### 4. BST Direktori Gedung — O(log V) (`modul4_bst.py`)
- Menyimpan dan mencari data gedung berdasarkan kode
- Operasi: insert, search, delete, inorder traversal

### 5. Deteksi Isolasi — O(V + E) (`modul5_isolasi.py`)
- Mendeteksi gedung yang tidak terjangkau dari gateway utama
- Berbasis BFS dari node `A1` (Gerbang Utama)

---

## 🗺️ Data Kampus

Sistem mensimulasikan **30 gedung UNY** yang mencakup:

| Kode | Gedung |
|---|---|
| A1 | Gerbang Utama |
| A2 | Rektorat |
| B1–B4 | Fakultas Teknik |
| C1–C2 | FMIPA |
| D1–D2 | Stadion & GOR |
| E1–E8 | FISIP & Fasilitas |
| F1–F6 | FEB |
| G1–G6 | FIKK |

---

## 🚀 Cara Menjalankan

### Prerequisites
```bash
pip install numpy matplotlib
```

### Jalankan Sistem Navigasi
```bash
python src/main.py
```

### Perintah CLI yang Tersedia
```
BANTUAN                          → Lihat semua perintah
JALUR <sumber> <tujuan>          → Cari rute terpendek (Dijkstra)
JELAJAH_BFS <sumber>             → Eksplorasi BFS
JELAJAH_DFS <sumber>             → Eksplorasi DFS
CARI_GEDUNG <kode>               → Cari gedung di BST
DIREKTORI                        → Lihat semua gedung (inorder BST)
TERISOLASI                       → Deteksi gedung tidak terjangkau
TAMBAH_GEDUNG <kode> <nama>      → Tambah gedung baru
TAMBAH_JALAN <u> <v> <meter>     → Tambah koridor baru
LAPORAN_GRAPH                    → Statistik lengkap graf
KELUAR
```

### Contoh Penggunaan
```
[SmartCampus] > JALUR A1 G6
Jalur: A1 -> B2 -> E7 -> G6
Total Jarak: 842 meter
[Big-O: O(V^2 + E) | Waktu Eksekusi: 0.1823 ms]

[SmartCampus] > JELAJAH_BFS A1
Kunjungan BFS: A1 -> A2 -> B1 -> ...
[Big-O: O(V + E)]
```

### Menjalankan Tests
```bash
pytest tests/
```

### Menjalankan Benchmark
```bash
python experiments/benchmark.py
```

---

## 📊 Eksperimen Runtime

Benchmark dijalankan pada 5 ukuran graf berbeda dengan 5 ulangan per skenario (seed=7):

| V | E | Dijkstra (ms) | BFS (ms) | DFS (ms) |
|---|---|---|---|---|
| 10 | 29 | 0.0311 | 0.0260 | 0.0255 |
| 30 | 89 | 0.1362 | 0.0456 | 0.0757 |
| 60 | 179 | 0.3077 | 0.0898 | 0.1444 |
| 100 | 299 | 0.7011 | 0.1446 | 0.2315 |
| 200 | 599 | 2.3739 | 0.3043 | 0.4687 |

![Runtime Plot](experiments/runtime_plot.png)

---

## 📝 Kompleksitas Algoritma

| Algoritma | Time Complexity | Space Complexity |
|---|---|---|
| Dijkstra | O(V² + E) | O(V) |
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| BST Search | O(log V) | O(V) |
| BST Insert | O(log V) | O(1) |
| add_node | O(1) | O(1) |
| add_edge | O(1) | O(1) |

---

## 🤖 Penggunaan AI

Proyek ini menggunakan bantuan AI (Claude - Anthropic) sebagai alat bantu pembelajaran. Log lengkap penggunaan AI tersedia di folder `AI_Log/`.
