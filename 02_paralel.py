# 02_paralel.py
# Pengurutan 100.000 bilangan acak secara PARALEL (2 dan 4 proses)
# Jalankan setelah 01: python 02_paralel.py
#
# Catatan: fungsi urutkan() wajib ditulis dengan def karena multiprocessing
# harus bisa mengirim nama fungsi ke proses lain. Bagian lain ditulis datar.

import random
import time
import json
import heapq
from concurrent.futures import ProcessPoolExecutor


def urutkan(data_bagian):
    return sorted(data_bagian)


if __name__ == "__main__":
    print("=== PENGURUTAN PARALEL ===")

    # data yang sama dengan file 01 (seed 42)
    random.seed(42)
    jumlah_data = 100000
    data = [random.randint(1, 1000000) for _ in range(jumlah_data)]

    # pembanding untuk validasi (tidak diukur waktunya)
    pembanding = sorted(data)

    with open("hasil.json") as f:
        hasil = json.load(f)

    for jumlah_proses in [2, 4]:
        # 1) bagi data menjadi sejumlah proses
        ukuran = len(data) // jumlah_proses
        bagian_data = [data[i * ukuran:(i + 1) * ukuran] for i in range(jumlah_proses - 1)]
        bagian_data.append(data[(jumlah_proses - 1) * ukuran:])

        # 2) urutkan tiap bagian secara bersamaan, lalu 3) gabungkan
        mulai = time.perf_counter()
        with ProcessPoolExecutor(max_workers=jumlah_proses) as executor:
            hasil_bagian = list(executor.map(urutkan, bagian_data))
        hasil_paralel = list(heapq.merge(*hasil_bagian))
        waktu_paralel = time.perf_counter() - mulai

        sama = hasil_paralel == pembanding
        hasil["paralel"][str(jumlah_proses)] = waktu_paralel

        print("Proses:", jumlah_proses,
              "| waktu:", round(waktu_paralel, 5), "detik",
              "| hasil sama dengan sekuensial:", sama)

    with open("hasil.json", "w") as f:
        json.dump(hasil, f)

    print("Hasil disimpan ke hasil.json")
