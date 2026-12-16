# Desain dan Analisis Algoritma

Gamma Assyafi Fadhillah Ar Rasyad, L0125013, Kelas A Informatika (25)

## Soal 1b, interpolation search

Jalankan [soal_1b.py](script/soal_1b.py) dari direktori utama repositori dengan Python 3. Skrip ini hanya memakai pustaka standar.

```sh
python script/soal_1b.py
```

Indeks Python dimulai dari 0. Hasil untuk 56 di P, 15 di Q, dan 55 di P berturut-turut adalah 6, 9, dan −1.

## Soal 4, runut-balik, Dijkstra, dan A*

[soal_4.py](script/soal_4.py) memakai [enam simpul](jawaban/data-4/nodes.csv) dan [dua belas ruas berarah](jawaban/data-4/edges.csv) dari proyek Kelompok 11. Gunakan Python 3, NumPy, dan Git. Jalankan perintah berikut dari direktori utama repositori tugas.

```sh
python -m pip install numpy
git clone https://github.com/zenagf/projekDAA11.git ../projekDAA11
python script/soal_4.py --repo ../projekDAA11
```

Jika repositori tim sudah ada, lewati perintah klon dan sesuaikan lokasi setelah `--repo`. Skrip mengambil [kode asli tim](https://github.com/zenagf/projekDAA11/tree/1ca4d25c9bd6bf5158636956db85e315a60ec04f/scripts) dari riwayat Git dengan `git show`. Ketiga metode menghasilkan S → B → T sejauh 101,947 m. Jumlah kunjungan masing-masing 11, 5, dan 3, termasuk asal dan tujuan.

Data jalan © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Lihat [sumber dan lisensi data](https://github.com/zenagf/projekDAA11/blob/1ca4d25c9bd6bf5158636956db85e315a60ec04f/DATA_LICENSE.md).
