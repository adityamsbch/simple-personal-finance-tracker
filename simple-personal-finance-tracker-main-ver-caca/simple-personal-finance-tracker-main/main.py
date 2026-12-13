"""File utama untuk menjalankan seluruh program."""
from data import FILE_CSV
from transaksi import tambah_transaksi, tampilkan_transaksi
from laporan import (
    dashboard,
    laporan_bulanan,
    ekspor_transaksi,
    ekspor_ringkasan,
    ekspor_terfilter
)

def menu():
    while True:
        dashboard()
        print("\n===== MENU UTAMA =====")
        print("1. Tambah Transaksi")
        print("2. Tampilkan Semua Transaksi")
        print("3. Tampilkan Pemasukan Saja")
        print("4. Tampilkan Pengeluaran Saja")
        print("5. Laporan Bulanan")
        print("6. Ekspor Semua Transaksi ke CSV")
        print("7. Ekspor Ringkasan Bulanan ke CSV")
        print("8. Ekspor Pemasukan Saja ke CSV")
        print("9. Ekspor Pengeluaran Saja ke CSV")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            tambah_transaksi()
        elif pilihan == "2":
            tampilkan_transaksi()
        elif pilihan == "3":
            tampilkan_transaksi("pemasukan")
        elif pilihan == "4":
            tampilkan_transaksi("pengeluaran")
        elif pilihan == "5":
            laporan_bulanan()
        elif pilihan == "6":
            ekspor_transaksi()
        elif pilihan == "7":
            ekspor_ringkasan()
        elif pilihan == "8":
            ekspor_terfilter("pemasukan")
        elif pilihan == "9":
            ekspor_terfilter("pengeluaran")
        elif pilihan == "0":
            print("Terima kasih. Data tersimpan di", FILE_CSV)
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    try:
        menu()
    except RuntimeError as error:
        print("\nProgram dihentikan untuk melindungi data.")
        print(error)
