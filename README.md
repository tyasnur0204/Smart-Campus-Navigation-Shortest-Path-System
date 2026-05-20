# 🏫 Smart Campus Navigation System  
### *Graph-Based Shortest Path Simulation for Campus Navigation*

---

## 🎯 Project Overview

Smart Campus Navigation System adalah aplikasi berbasis CLI yang digunakan untuk mensimulasikan pencarian jalur tercepat antar gedung di lingkungan kampus UNY.

Sistem ini dibangun menggunakan implementasi manual struktur data inti seperti:
- Graph (Adjacency List berbasis Linked List)
- Binary Search Tree (BST)
- Queue & Stack
- Algoritma Dijkstra, BFS, dan DFS

Fokus utama proyek ini adalah penerapan struktur data dan analisis kompleksitas algoritma tanpa library graph eksternal.

---

## 👤 Project Information & Contributors

- Course: Data Structures & Algorithms  
- University: Universitas Negeri Yogyakarta  
- Major: Electrical Engineering  
- Lecturer: Dr. Eng. Aji Ery Burhandenny, S.T., M.AIT  

---

### 👥 Contributors

- Edwar Ardhianto (25051030045)  
- Achmad Fauzi (25051030050)  
- Tyas Nur Hidayat (25051030070)  
- Naufal August May (25051030071)

---

## 💡 Key Features

- Shortest Path Finder (Dijkstra Algorithm)
- Graph Traversal (BFS & DFS)
- BST-based Campus Directory System
- Isolation Detection (Unreachable Nodes)
- Interactive CLI System
- Runtime Performance Benchmarking

---

## 🧠 Data Structures Used

- Graph (Linked List) → Campus connectivity representation  
- Queue → BFS traversal  
- Stack → DFS traversal  
- BST → Fast building search system  

---

## 🏛️ Campus Node Groups (30 Nodes)

### 🔵 Academic Zone
A1–A2 → Administration & Rectorate  
B1–B4 → Engineering Faculty & Laboratories  
C1–C2 → Mathematics & Science Faculty  

### 🟢 Public Facilities
D1–D2 → Sports Complex (Stadium & Gym)  
E1–E8 → Social Sciences, Library, Academic Services  

### 🟡 Business & Management
F1–F6 → Faculty of Economics and Business  

### 🔴 Sports Area
G1–G6 → Sports Science & Outdoor Facilities  

---

## ⚙️ Algorithms

### Dijkstra
O(V² + E)

### BFS
O(V + E)

### DFS
O(V + E)

### BST
O(log V)

---

## 🚀 How to Run

```bash
pip install numpy matplotlib
python src/main.py
```

---

## 🎮 CLI Commands

BANTUAN → Show commands  
JALUR A1 G6 → Shortest path  
JELAJAH_BFS A1 → BFS  
JELAJAH_DFS A1 → DFS  
CARI_GEDUNG B2 → Search  
DIREKTORI → BST list  
TERISOLASI → Isolated nodes  
TAMBAH_GEDUNG → Add node  
TAMBAH_JALAN → Add edge  
LAPORAN_GRAPH → Graph stats  
KELUAR → Exit  

---

## 📊 Visualization

Add your image here:

![Runtime Plot](experiments/runtime_plot.png)

---

## 📊 Complexity

Dijkstra: O(V² + E)  
BFS: O(V + E)  
DFS: O(V + E)  
BST: O(log V)

---

## 🤖 AI Assistance

AI digunakan sebagai alat bantu pembelajaran, implementasi tetap dikerjakan oleh tim.
