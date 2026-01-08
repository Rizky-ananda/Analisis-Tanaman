"""
============================================================
  Project   : Analisis Statistik & Visualisasi Data Tanaman
  File      : analisis_tanaman.py
  Deskripsi : 
    Program ini berfungsi untuk menganalisis dataset pertanian
    dari file CSV. Program melakukan pembersihan data, 
    perhitungan statistik deskriptif (Mean, Median, Modus),
    dan visualisasi data.

  Fitur Utama :
    1. Load Data & Validasi Missing Values.
    2. Statistik Nutrisi (N, P, K) per jenis tanaman.
    3. Komparasi Visual (Scatter Plot) Suhu vs Kelembaban.
    4. Analisis Korelasi (Heatmap) antar variabel tanah.

  Library   :
    - pandas (Pengolahan Data)
    - seaborn (Visualisasi Statistik)
    - matplotlib.pyplot (Visualisasi Dasar)

  Input     : dataset_tanaman.csv
  Author    : Rizky Ananda S
  Date      : 8 Januari 2026
  Version   : 1.0 
============================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def load_data(filepath):
    """
    1. Nama Fungsi: load_data
    2. Untuk apa  : Membaca file CSV ke dalam DataFrame dan mengecek apakah ada data kosong.
    3. Input      : filepath (String) -> Lokasi atau nama file CSV (cth: 'dataset.csv').
    4. Output     : df (Pandas DataFrame) jika berhasil, atau None jika gagal.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"[OK] File '{filepath}' berhasil dimuat.")
        print(f"Dataset Info: {df.shape[0]} baris, {df.shape[1]} kolom")
        
        # Cek null values
        null_counts = df.isnull().sum().sum()
        if null_counts > 0:
            print(f"[!] Peringatan: Terdapat {null_counts} data kosong (missing values).")
        else:
            print("[Info] Tidak ada data kosong.")
            
        return df
    except FileNotFoundError:
        print("[Error] Gagal, file tidak ditemukan. Cek kembali nama file.")
        return None

def print_crop_statistics(df, label, columns=['N', 'P', 'K']):
    """
    1. Nama Fungsi: print_crop_statistics
    2. Untuk apa  : Menghitung dan mencetak Mean, Median, dan Modus nutrisi tanaman.
    3. Input      : 
       - df (DataFrame): Data utama.
       - label (String): Nama tanaman (cth: 'coffee').
       - columns (List): Kolom yang ingin dihitung (default: ['N', 'P', 'K']).
    4. Output     : Tidak ada return value (hanya mencetak text ke layar/terminal).
    """
    print(f"\n--- Statistik Nutrisi untuk: {label.upper()} ---")
    
    # Filter data sesuai label tanaman
    subset = df[df['label'] == label]
    
    if subset.empty:
        print(f"[Warning] Data untuk tanaman '{label}' tidak ditemukan.")
        return

    for col in columns:
        mean_val = subset[col].mean()
        median_val = subset[col].median()
        mode_val = subset[col].mode()[0] 
        
        print(f"Unsur {col} -> Rata-rata: {mean_val:.2f}, Median: {median_val}, Modus: {mode_val}")

def plot_scatter_comparison(df, crops_colors):
    """
    1. Nama Fungsi: plot_scatter_comparison
    2. Untuk apa  : Membuat Scatter Plot perbandingan suhu vs kelembaban beberapa tanaman sekaligus.
    3. Input      : 
       - df (DataFrame): Data utama.
       - crops_colors (Dictionary): Pasangan nama tanaman dan warnanya (cth: {'coffee': 'brown'}).
    4. Output     : Menampilkan jendela grafik (Matplotlib Figure).
    """
    plt.figure(figsize=(10, 6))
    plt.title('Hubungan Suhu dan Kelembaban')
    plt.xlabel("Suhu (Temperature)")
    plt.ylabel("Kelembaban (Humidity)")

    # Loop dictionary untuk plot satu per satu
    for crop, color in crops_colors.items():
        subset = df[df['label'] == crop]
        plt.scatter(subset['temperature'], subset['humidity'], 
                    color=color, alpha=0.7, label=crop)

    plt.legend() 
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()

def plot_correlation_heatmap(df, label):
    """
    1. Nama Fungsi: plot_correlation_heatmap
    2. Untuk apa  : Membuat Heatmap korelasi antara N, P, K, dan pH untuk satu jenis tanaman.
    3. Input      : 
       - df (DataFrame): Data utama.
       - label (String): Nama tanaman yang ingin dianalisis (cth: 'rice').
    4. Output     : Menampilkan jendela grafik (Seaborn Heatmap).
    """
    subset = df[df['label'] == label][['N', 'P', 'K', 'ph']]
    
    if subset.empty:
        print(f"[Warning] Tidak bisa membuat heatmap, data '{label}' kosong.")
        return

    korelasi = subset.corr()

    plt.figure(figsize=(8, 5))
    sns.heatmap(korelasi, annot=True, cmap='coolwarm', fmt='.2f', linewidth=0.5)
    plt.title(f'Matriks Korelasi Pupuk NPK dan pH ({label.upper()})')
    plt.tight_layout()
    plt.show()

# ==========================================
# MAIN PROGRAM (Eksekusi Utama)
# ==========================================
if __name__ == "__main__":
    # 1. Load Data
    nama_file = 'dataset_tanaman.csv'
    df = load_data(nama_file)

    # Program hanya lanjut jika df berhasil dimuat (tidak None)
    if df is not None:
        
        # 2. Tampilkan Statistik
        # Kita panggil fungsi untuk menampilkan statistik Kopi
        print_crop_statistics(df, 'coffee')
        
        # Opsional: Jika ingin melihat statistik tanaman lain, tinggal copy baris bawah ini
        # print_crop_statistics(df, 'rice')

        # 3. Visualisasi Scatter Plot
        # Inputnya berupa dictionary agar warna bisa diatur
        crops_to_plot = {
            'coffee': 'brown',
            'rice': 'red',
            'maize': 'gold'
        }
        print("\n[Info] Menampilkan Scatter Plot Suhu vs Kelembaban...")
        plot_scatter_comparison(df, crops_to_plot)

        # 4. Visualisasi Heatmap Korelasi
        # Inputnya list nama tanaman yang ingin dicek
        target_crops = ['coffee', 'rice', 'maize']
        print("\n[Info] Menampilkan Matriks Korelasi...")
        
        for crop in target_crops:
            # Fungsi ini akan memunculkan popup gambar satu per satu
            plot_correlation_heatmap(df, crop)
            
        print("\n[Selesai] Program berakhir.")