# 03_perbandingan.py
# Membandingkan waktu sekuensial dan paralel, menghitung speedup, membuat grafik
# Jalankan setelah 01 dan 02: python 03_perbandingan.py

import json
import matplotlib.pyplot as plt

with open("hasil.json") as f:
    hasil = json.load(f)

waktu_sekuensial = hasil["sekuensial"]
print("=== PERBANDINGAN ===")
print("Jumlah data:", hasil["jumlah_data"], "| Jumlah CPU:", hasil["cpu"])
print("Sekuensial (1 proses):", round(waktu_sekuensial, 5), "detik")

metode = ["Sekuensial (1)"]
waktu = [waktu_sekuensial]

for proses in hasil["paralel"]:
    waktu_paralel = hasil["paralel"][proses]
    speedup = waktu_sekuensial / waktu_paralel
    efisiensi = speedup / int(proses)
    print("Paralel (" + proses + " proses):", round(waktu_paralel, 5), "detik",
          "| speedup:", round(speedup, 3), "| efisiensi:", round(efisiensi, 3))
    metode.append("Paralel (" + proses + ")")
    waktu.append(waktu_paralel)

if min(waktu) == waktu_sekuensial:
    print("Kesimpulan: sekuensial paling cepat (speedup < 1 berarti paralel lebih lambat).")
else:
    print("Kesimpulan: ada konfigurasi paralel yang lebih cepat dari sekuensial.")

plt.figure(figsize=(8, 5))
plt.bar(metode, waktu)
plt.title("Perbandingan Waktu Pengurutan 100.000 Data")
plt.xlabel("Metode")
plt.ylabel("Waktu (detik)")
plt.savefig("grafik_perbandingan.png", dpi=150)
print("Grafik disimpan ke grafik_perbandingan.png")
