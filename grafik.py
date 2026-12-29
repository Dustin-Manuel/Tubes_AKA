
import pandas as pd
import matplotlib.pyplot as plt

# Membaca hasil benchmark
df = pd.read_csv("hasil_benchmark.csv")

# Membuat grafik Best Case dan Worst Case
for skenario in ["Best Case", "Worst Case"]:

    data = df[df["Skenario"] == skenario]

    plt.figure(figsize=(10, 6))

    for algoritma in ["Iteratif", "Rekursif"]:

        data_algoritma = data[
            data["Algoritma"] == algoritma
        ]

        plt.plot(
            data_algoritma["Ukuran Data"],
            data_algoritma["Waktu (mikrodetik)"],
            marker="o",
            label=algoritma
        )

    plt.title(
        f"Perbandingan Running Time Binary Search - {skenario}"
    )

    plt.xlabel("Ukuran Input (n)")
    plt.ylabel("Running Time (mikrodetik)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    nama_file = skenario.lower().replace(" ", "_")
    plt.savefig(f"grafik_{nama_file}.png", dpi=300)

    plt.show()

print("Semua grafik berhasil dibuat!")
