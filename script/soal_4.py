"""Bandingkan runut-balik dengan kode tim dari https://github.com/zenagf/projekDAA11."""

import argparse
import math
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "jawaban" / "data-4"
REV = "1ca4d25c9bd6bf5158636956db85e315a60ec04f"
OSM = {
    "S": 9526497304, "A": 9526497305, "B": 9526497309,
    "C": 9471329535, "D": 9471329536, "T": 5541859648,
}


def runut_balik(G, s, t):
    """Cari satu lintasan terpendek pada graf dengan bobot nonnegatif."""
    terbaik = math.inf
    solusi = []
    jalur = [s]
    aktif = [False] * G.n
    aktif[s] = True
    urutan = []
    pangkas = 0

    def telusuri(u, g):
        nonlocal terbaik, solusi, pangkas
        urutan.append(u)
        if u == t:
            terbaik = g
            solusi = jalur.copy()
            return

        for v, bobot in G.adj[u]:
            if aktif[v]:
                continue
            baru = g + bobot
            if baru >= terbaik:
                pangkas += 1
                continue
            aktif[v] = True
            jalur.append(v)
            telusuri(v, baru)
            jalur.pop()
            aktif[v] = False

    telusuri(s, 0.0)
    return terbaik, solusi, urutan, pangkas


def muat_tim(repo, folder):
    # Baca versi commit agar perubahan lokal di repo tim tidak ikut diuji.
    for nama in ("common.py", "search_core.py", "run_search.py"):
        isi = subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{REV}:scripts/{nama}"]
        )
        (folder / nama).write_bytes(isi)
    sys.path.insert(0, str(folder))
    try:
        import run_search
        return run_search
    finally:
        sys.path.remove(str(folder))


def bandingkan(tim):
    G = tim.RoadGraph(DATA / "nodes.csv", DATA / "edges.csv")
    if set(G.ids) != set(OSM.values()) or G.n_edges != 12:
        raise ValueError("Instansi harus berisi 6 simpul dan 12 ruas Soal 4.")
    s, t = G.index[OSM["S"]], G.index[OSM["T"]]
    label = {G.index[nid]: nama for nama, nid in OSM.items()}
    if G.h(t, t) != 0:
        raise ValueError("Heuristik di tujuan harus nol.")
    for u, ruas in enumerate(G.adj):
        for v, w in ruas:
            if w < 0 or G.h(u, t) > w + G.h(v, t) + 1e-6:
                raise ValueError("Bobot negatif atau heuristik tidak konsisten.")

    def tampil(nama, jarak, jalur, urutan):
        # Ketiga algoritma memindai semua ruas keluar kecuali saat mencapai T.
        cek = sum(len(G.adj[u]) for u in urutan if u != t)
        rute = " -> ".join(label[u] for u in jalur)
        jejak = " ".join(label[u] for u in urutan)
        print(f"{nama}: {rute} | {jarak:.9f} m")
        print(f"  Urutan: {jejak}")
        print(f"  Diperiksa: {len(urutan)} | Unik: {len(set(urutan))} | Cek ruas: {cek}")

    print(f"Repo tim: https://github.com/zenagf/projekDAA11 @ {REV}")
    print(f"Graf: {G.n} simpul, {G.n_edges} ruas berarah | S={G.ids[s]} | T={G.ids[t]}")
    print("Haversine konsisten untuk tujuan T. Semua bobot nonnegatif.")
    jarak, jalur, urutan, pangkas = runut_balik(G, s, t)
    tampil("Runut-balik", jarak, jalur, urutan)
    print(f"  Dipangkas sebelum rekursi karena ongkos: {pangkas}")

    for nama, fungsi in (("Dijkstra", tim.dijkstra), ("A*", tim.astar)):
        d, expanded, pushed, rute = fungsi(G, s, t)
        jejak = tim._collect_expanded(G, s, t, fungsi)
        if len(jejak) != expanded or not math.isclose(d, jarak, rel_tol=0, abs_tol=1e-9):
            raise AssertionError(f"Hasil {nama} tidak cocok dengan pembanding.")
        tampil(nama, d, rute, jejak)
        print(f"  Entri masuk heap: {pushed}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, help="Lokasi klon Git projekDAA11",
                        default=ROOT.parent / "projekDAA" / "projekDAA11")
    args = parser.parse_args()
    with TemporaryDirectory() as folder:
        bandingkan(muat_tim(args.repo, Path(folder)))
