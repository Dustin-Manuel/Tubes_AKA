
import pandas as pd

df = pd.read_csv("diabetes_sorted.csv")

print("=" * 45)
print("       HASIL PENGURUTAN DATASET")
print("=" * 45)
print(f"Jumlah data : {len(df)}")
print(f"Kolom       : diabetes_risk_score")

print("\n10 DATA TERKECIL")
print(df.head(10).to_string(index=False))

print("\n10 DATA TERBESAR")
print(df.tail(10).to_string(index=False))

print("\nStatus: Data berhasil diurutkan.")
print("=" * 45)
