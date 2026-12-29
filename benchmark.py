
import pandas as pd
import time
import statistics

from binary_search import (
    binary_search_iteratif,
    binary_search_rekursif
)

# Membaca dataset yang sudah diurutkan
df = pd.read_csv("diabetes_sorted.csv")
data = df.iloc[:, 0].tolist()

# Variasi ukuran input
ukuran_data = [
    100, 1000, 5000, 10000,
    25000, 50000, 75000, 100000
]

# Pengaturan benchmark
jumlah_pencarian = 10000
jumlah_pengulangan = 7

# Wrapper untuk algoritma rekursif
def rekursif(data, target):
    return binary_search_rekursif(
        data, target, 0, len(data) - 1
    )

# Fungsi pengukuran waktu
def ukur_waktu(fungsi, data_uji, target):
    daftar_waktu = []

    for _ in range(jumlah_pengulangan):
        mulai = time.perf_counter_ns()

        for _ in range(jumlah_pencarian):
            fungsi(data_uji, target)

        selesai = time.perf_counter_ns()

        waktu_per_pencarian = (
            (selesai - mulai) / jumlah_pencarian
        )

        daftar_waktu.append(waktu_per_pencarian)

    return statistics.median(daftar_waktu) / 1000

# Menyimpan hasil benchmark
hasil = []

print("===== HASIL BENCHMARK BINARY SEARCH =====")
print("Satuan waktu: mikrodetik per pencarian (us)")
print()

for n in ukuran_data:
    data_uji = data[:n]

    # Best case: target tepat di posisi tengah
    target_best = data_uji[n // 2]

    # Worst case: target tidak ditemukan
    target_worst = 1000.0

    skenario = [
        ("Best Case", target_best),
        ("Worst Case", target_worst)
    ]

    for nama_skenario, target in skenario:
        for nama_algoritma, fungsi in [
            ("Iteratif", binary_search_iteratif),
            ("Rekursif", rekursif)
        ]:

            waktu = ukur_waktu(
                fungsi, data_uji, target
            )

            hasil.append({
                "Ukuran Data": n,
                "Skenario": nama_skenario,
                "Algoritma": nama_algoritma,
                "Waktu (mikrodetik)": waktu
            })

            print(
                f"n={n:6} | "
                f"{nama_skenario:10} | "
                f"{nama_algoritma:9} | "
                f"{waktu:.6f} us"
            )

# Membuat tabel hasil
df_hasil = pd.DataFrame(hasil)

# Menyimpan ke CSV
df_hasil.to_csv(
    "hasil_benchmark.csv",
    index=False
)

print("\nBenchmark selesai!")
print("Hasil disimpan ke hasil_benchmark.csv")
