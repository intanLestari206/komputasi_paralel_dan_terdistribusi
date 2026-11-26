# 01_sekuensial.py
# Pengurutan 100.000 bilangan acak secara SEKUENSIAL (1 proses)
# Jalankan lebih dulu: python 01_sekuensial.py

import random
import time
import json
import os

print("=== PENGURUTAN SEKUENSIAL ===")
print("Jumlah CPU:", os.cpu_count())

# seed dibuat tetap supaya data sama di semua file praktikum
random.seed(42)
jumlah_data = 100000
data = [random.randint(1, 1000000) for _ in range(jumlah_data)]

print("Jumlah data:", len(data))
print("10 data pertama (belum urut):", data[:10])

# mengukur waktu pengurutan
mulai = time.perf_counter()
hasil_sekuensial = sorted(data)
waktu_sekuensial = time.perf_counter() - mulai

print("10 data pertama (sudah urut):", hasil_sekuensial[:10])
print("Waktu sekuensial:", round(waktu_sekuensial, 5), "detik")

# simpan hasil untuk dipakai file 02 dan 03
hasil = {"jumlah_data": jumlah_data, "cpu": os.cpu_count(), "sekuensial": waktu_sekuensial, "paralel": {}}
with open("hasil.json", "w") as f:
    json.dump(hasil, f)

print("Hasil disimpan ke hasil.json")
