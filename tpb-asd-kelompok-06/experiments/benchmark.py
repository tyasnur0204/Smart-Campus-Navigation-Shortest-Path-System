"""
experiments/benchmark.py
=========================
Eksperimen runtime: Dijkstra, BFS, DFS
Kelompok 6 — Smart Campus Navigation UNY

Import dari: src/modules/modul1_graph.py
            src/modules/modul2_dijkstra.py
            src/modules/modul3_bfs_dfs.py

Ukuran yang diuji : SMALL(10), MEDIUM(30), LARGE(60),
                    XLARGE(100), XXLARGE(200)
Ulangan per kasus : 5 (diambil rata-rata)
Output            : tabel terminal + runtime_results.csv + runtime_plot.png
"""

import sys, os, time, random, csv
import numpy as np

# ── Path supaya src/modules bisa di-import ───────────────────────────────────
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

# ── Import dari src/modules sesuai struktur repo ─────────────────────────────
from src.modules.modul1_graph    import Graph
from src.modules.modul2_dijkstra import dijkstra
from src.modules.modul3_bfs_dfs  import bfs, dfs

# ── Parameter ─────────────────────────────────────────────────────────────────
SIZES   = [10, 30, 60, 100, 200]
REPEATS = 5
SEED    = 7
random.seed(SEED)

RESULTS_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH    = os.path.join(RESULTS_DIR, "runtime_results.csv")
PNG_PATH    = os.path.join(RESULTS_DIR, "runtime_plot.png")


# ── Build graph random ────────────────────────────────────────────────────────
def build_graph(n: int):
    rng   = np.random.default_rng(SEED)
    g     = Graph()
    nodes = [f"V{i}" for i in range(n)]

    for nd in nodes:
        g.add_node(nd, f"Gedung-{nd}")

    # spanning path: pastikan terhubung
    for i in range(n - 1):
        w = int(rng.integers(50, 500))
        g.add_edge(nodes[i], nodes[i + 1], w)

    # edge acak tambahan
    for _ in range(int(n * 2)):
        i, j = rng.choice(n, 2, replace=False)
        w = int(rng.integers(50, 500))
        g.add_edge(nodes[i], nodes[j], w)

    total = sum(
        sum(1 for _ in _iter_adj(g, v)) for v in g.adj
    ) // 2

    return g, nodes[0], nodes[-1], total


def _iter_adj(g: Graph, u: str):
    cur = g.adj[u]
    while cur:
        yield cur
        cur = cur.next


def measure(fn, *args) -> float:
    t = time.perf_counter()
    fn(*args)
    return time.perf_counter() - t


# ── Eksperimen utama ──────────────────────────────────────────────────────────
def run():
    rows = []

    print(f"\n{'='*72}")
    print(f"  BENCHMARK RUNTIME — Smart Campus Navigation UNY (Kelompok 6)")
    print(f"  Import : src/modules/modul1_graph, modul2_dijkstra, modul3_bfs_dfs")
    print(f"  Ulangan: {REPEATS}x  |  Seed: {SEED}")
    print(f"{'='*72}")
    print(f"{'V':>6}  {'E':>7}  {'Dijkstra(ms)':>14}  {'BFS(ms)':>10}  {'DFS(ms)':>10}")
    print("-" * 72)

    for n in SIZES:
        dt, bt, st, e = [], [], [], 0

        for _ in range(REPEATS):
            g, src, tgt, e = build_graph(n)
            dt.append(measure(dijkstra, g, src))
            bt.append(measure(bfs,      g, src))
            st.append(measure(dfs,      g, src))

        ad  = (sum(dt) / REPEATS) * 1000
        ab  = (sum(bt) / REPEATS) * 1000
        as_ = (sum(st) / REPEATS) * 1000

        print(f"{n:>6}  {e:>7}  {ad:>14.4f}  {ab:>10.4f}  {as_:>10.4f}")
        rows.append({
            "vertices"    : n,
            "edges"       : e,
            "dijkstra_ms" : round(ad, 6),
            "bfs_ms"      : round(ab, 6),
            "dfs_ms"      : round(as_, 6),
        })

    print("=" * 72)

    # ── Analisis kompleksitas teoritis ────────────────────────────────────────
    print(f"\n--- Kompleksitas Teoritis ---")
    print(f"{'V':>6}  {'E':>7}  {'O(V²+E)':>10}  {'O(V+E)':>10}")
    print("-" * 40)
    for r in rows:
        v, e = r["vertices"], r["edges"]
        print(f"{v:>6}  {e:>7}  {v*v+e:>10}  {v+e:>10}")

    # ── Simpan CSV ────────────────────────────────────────────────────────────
    with open(CSV_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n[✓] CSV tersimpan  → {CSV_PATH}")

    # ── Plot ──────────────────────────────────────────────────────────────────
    try:
        import matplotlib.pyplot as plt
        import matplotlib.ticker as ticker

        sizes_v = [r["vertices"]    for r in rows]
        d_ms    = [r["dijkstra_ms"] for r in rows]
        b_ms    = [r["bfs_ms"]      for r in rows]
        s_ms    = [r["dfs_ms"]      for r in rows]

        fig, ax = plt.subplots(figsize=(9, 5.5))
        ax.plot(sizes_v, d_ms, marker="o", linewidth=2.2,
                label="Dijkstra  –  O(V² + E)")
        ax.plot(sizes_v, b_ms, marker="s", linewidth=2.2,
                label="BFS       –  O(V + E)")
        ax.plot(sizes_v, s_ms, marker="^", linewidth=2.2,
                label="DFS       –  O(V + E)")

        ax.set_title(
            "Perbandingan Runtime Algoritma Graph\nSmart Campus Navigation UNY — Kelompok 6",
            fontsize=13, fontweight="bold", pad=12
        )
        ax.set_xlabel("Jumlah Vertex (V)", fontsize=11)
        ax.set_ylabel("Waktu Rata-rata (ms) [5 ulangan]", fontsize=11)
        ax.legend(fontsize=10)
        ax.grid(True, linestyle="--", alpha=0.45)
        ax.xaxis.set_major_locator(ticker.FixedLocator(sizes_v))
        ax.set_xlim(0, max(sizes_v) * 1.05)

        plt.tight_layout()
        fig.savefig(PNG_PATH, dpi=150)
        plt.close()
        print(f"[✓] Plot tersimpan → {PNG_PATH}")

    except ImportError:
        print("[!] matplotlib tidak ada — jalankan: pip install matplotlib")

    return rows


if __name__ == "__main__":
    run()
