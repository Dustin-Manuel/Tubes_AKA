
import pandas as pd
from binary_search import binary_search_iteratif, binary_search_rekursif

# Membaca data yang sudah diurutkan
df = pd.read_csv("diabetes_sorted.csv")
data = df.iloc[:, 0].tolist()

# Menentukan nilai yang dicari
target = 29.6

# Pengujian Binary Search Iteratif
hasil_iteratif = binary_search_iteratif(data, target)

# Pengujian Binary Search Rekursif
hasil_rekursif = binary_search_rekursif(
    data, target, 0, len(data) - 1
)

# Menampilkan hasil
print("===== HASIL PENCARIAN =====")
print("Target:", target)

print("\nBinary Search Iteratif:")
print("Indeks:", hasil_iteratif)

print("\nBinary Search Rekursif:")
print("Indeks:", hasil_rekursif)

if hasil_iteratif != -1:
    print("\nNilai ditemukan!")
else:
    print("\nNilai tidak ditemukan!")
