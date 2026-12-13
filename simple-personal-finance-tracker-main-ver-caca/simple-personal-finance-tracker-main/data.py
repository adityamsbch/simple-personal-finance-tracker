"""Pengelolaan penyimpanan data CSV."""
import csv
import os

FILE_CSV = "data_transaksi.csv"
KOLOM = ["tanggal", "jenis", "kategori", "keterangan", "nominal"]

def muat_transaksi():
    """Membaca transaksi; membuat file baru jika belum tersedia."""
    if not os.path.exists(FILE_CSV):
        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            penulis = csv.DictWriter(file, fieldnames=KOLOM)
            penulis.writeheader()
        return []
    try:
        with open(FILE_CSV, "r", newline="", encoding="utf-8") as file:
            pembaca = csv.DictReader(file)
            transaksi = []
            for baris in pembaca:
                transaksi.append(baris)
            return transaksi
    except (OSError, csv.Error) as error:
        raise RuntimeError(
            f"File {FILE_CSV} tidak dapat dibaca. Periksa file sebelum melanjutkan."
        ) from error



def simpan_transaksi(transaksi):
    """Menyimpan seluruh transaksi ke CSV utama."""
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        penulis = csv.DictWriter(file, fieldnames=KOLOM)
        penulis.writeheader()
        for item in transaksi:
            penulis.writerow(item)

def ekspor_ke_csv(nama_file, data, kolom=None):
    """Mengekspor data ke file CSV."""
    if kolom is None:
        kolom = KOLOM
    with open(nama_file, "w", newline="", encoding="utf-8") as file:
        penulis = csv.DictWriter(file, fieldnames=kolom)
        penulis.writeheader()
        for item in data:
            penulis.writerow(item)
