"""Input, penambahan, dan tampilan transaksi."""
from datetime import datetime
import re
from data import muat_transaksi, simpan_transaksi

def format_rupiah(nilai):
    """Format angka ke Rupiah dengan titik pemisah ribuan: Rp 1.500.000."""
    return "Rp " + f"{int(round(nilai)):,}".replace(",", ".")

def input_tanggal():
    while True:
        tanggal = input("Tanggal (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(tanggal, "%Y-%m-%d")
            return tanggal
        except ValueError:
            print("Tanggal tidak valid. Contoh: 2026-11-28.")

def input_jenis():
    while True:
        jenis = input("Jenis (pemasukan/pengeluaran): ").strip().lower()
        if jenis == "pemasukan" or jenis == "pengeluaran":
            return jenis
        print("Jenis harus pemasukan atau pengeluaran.")

def input_nominal():
    while True:
        teks = input("Nominal (Rp): ").strip().lower()
        if teks.startswith("rp"):
            teks = teks[2:].strip()
        # Terima 25000, 25.000, atau 25,000 (pemisah ribuan).
        if re.fullmatch(r"\d+", teks) or re.fullmatch(r"\d{1,3}([.,]\d{3})+", teks):
            nominal = int(teks.replace(".", "").replace(",", ""))
            if nominal > 0:
                return nominal
            print("Nominal harus lebih besar dari 0.")
        else:
            print("Masukkan angka bulat, contoh: 25000 atau 25.000.")

def input_bulan():
    while True:
        bulan = input("Masukkan bulan (YYYY-MM): ").strip()
        try:
            datetime.strptime(bulan, "%Y-%m")
            return bulan
        except ValueError:
            print("Format bulan tidak valid. Contoh: 2026-11.")

def tambah_transaksi():
    print("\n=== TAMBAH TRANSAKSI ===")
    tanggal = input_tanggal()
    jenis = input_jenis()
    kategori = input("Kategori: ").strip()
    if kategori == "":
        kategori = "Lainnya"
    keterangan = input("Keterangan: ").strip()
    if keterangan == "":
        keterangan = "-"
    nominal = input_nominal()

    transaksi = muat_transaksi()
    transaksi_baru = {
        "tanggal": tanggal,
        "jenis": jenis,
        "kategori": kategori,
        "keterangan": keterangan,
        "nominal": nominal
    }

    print("\n=== KONFIRMASI TRANSAKSI ===")
    print(f"Tanggal     : {tanggal}")
    print(f"Jenis       : {jenis}")
    print(f"Kategori    : {kategori}")
    print(f"Keterangan  : {keterangan}")
    print(f"Nominal     : Rp {nominal:,}")

    konfirmasi = input("\nSimpan transaksi? (y/n): ").strip().lower()

    if konfirmasi == "y":
        transaksi.append(transaksi_baru)
        simpan_transaksi(transaksi)
        print("Transaksi berhasil disimpan.")
    else:
        print("Transaksi dibatalkan.")

def tampilkan_transaksi(filter_jenis=None):
    transaksi = muat_transaksi()
    print("\n=== DAFTAR TRANSAKSI ===")
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
        return

    print(f"{'Tanggal':<12}{'Jenis':<14}{'Kategori':<15}{'Keterangan':<20}{'Nominal':>12}")
    print("-" * 73)
    jumlah_tampil = 0
    for item in transaksi:
        if filter_jenis is None or item["jenis"] == filter_jenis:
            nominal = int(float(item["nominal"]))
            print(f"{item['tanggal']:<12}{item['jenis']:<14}{item['kategori']:<15}{item['keterangan']:<20}{nominal:>12,}")
            jumlah_tampil += 1
    if jumlah_tampil == 0:
        print("Tidak ada transaksi yang sesuai dengan filter.")
