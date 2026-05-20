# 🏫 Smart Campus Navigation — Shortest Path System
### Sistem Navigasi Kampus Cerdas berbasis Struktur Data Graf

---

## 📋 Informasi Proyek

- Mata Kuliah    : Data Struktur & Algoritma 
- Universitas    : Universitas Negeri Yogyakarta  
- Program Studi  : Teknik Elektro 
- Dosen Pengampu : Dr. Eng. Aji Ery Burhandenny, S.T., M.AIT 

---

## 👥 Anggota Kelompok 6

- Edwar Ardhianto (25051030045)  
- Achmad Fauzi (25051030050)  
- Tyas Nur Hidayat (25051030070)  
- Naufal August May (25051030071)

---

## 📌 Deskripsi Proyek

Smart Campus Navigation adalah sistem navigasi kampus berbasis CLI yang mensimulasikan pencarian jalur terpendek antar gedung di lingkungan kampus UNY. Sistem ini dibangun menggunakan struktur data fundamental seperti **Graf Adjacency List berbasis Linked List**, **BST**, **Queue**, dan **Stack** — tanpa menggunakan library graph eksternal.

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

GEDUNG_DATA = [
    ('A1', 'Gerbang Utama'),           ('A2', 'Rektorat'),
    ('B1', 'FT-Gedung A'),             ('B2', 'FT-Gedung B'),
    ('B3', 'Lab Elektronika'),         ('B4', 'Lab Komputer'),
    ('C1', 'FMIPA-Gedung A'),          ('C2', 'Lab Fisika'),
    ('D1', 'Stadion'),                 ('D2', 'GOR'),
    ('E1', 'PKM FT UNY'),              ('E2', 'LPTK FT UNY'),
    
    ('E3', 'FISIP-Gedung A'),          ('E4', 'FISIP-Gedung B'),
    ('E5', 'Ruang Seminar FISIP'),     ('E6', 'Pusat Kajian Sosial'),
    ('E7', 'Perpustakaan'),              ('E8', 'Ruang Sidang FISIP'),

    ('F1', 'FEB-Gedung A'),            ('F2', 'FEB-Gedung B'),
    ('F3', 'Lab Akuntansi'),           ('F4', 'Lab Manajemen'),
    ('F5', 'Pojok Bursa Efek'),        ('F6', 'Ruang Sidang FEB'),

    ('G1', 'FIKK-Gedung A'),           ('G2', 'FIKK-Gedung B'),
    ('G3', 'Laboratorium Olahraga'),   ('G4', 'Lapangan Atletik'),
    ('G5', 'Kolam Renang FIKK'),       ('G6', 'Lapangan Sepak Bola'),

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
