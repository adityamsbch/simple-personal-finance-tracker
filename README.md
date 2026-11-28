# Simple Personal Finance Tracker

Aplikasi pencatatan keuangan pribadi berbasis Python dan CSV.

## Versi 4 file

- `main.py`: file utama untuk menjalankan program dan menampilkan menu.
- `data.py`: membaca dan menyimpan transaksi ke CSV.
- `transaksi.py`: validasi input, menambah, dan menampilkan transaksi.
- `laporan.py`: dashboard, laporan bulanan, perhitungan, dan ekspor.

Jalankan dari folder proyek:

```bash
python main.py
```

Pada Windows, dapat juga menggunakan `py main.py`.

Jalankan hanya `main.py`. Tiga file lainnya merupakan modul pendukung.

## Versi satu file

`personfinancetracker_satu_file.py` berisi fungsi yang sama dalam satu file.

```bash
python personfinancetracker_satu_file.py
```

## File data

`data_transaksi.csv` dibuat otomatis. Kolom: `tanggal`, `jenis`, `kategori`, `keterangan`, `nominal`.

File ekspor:
- `ekspor_transaksi.csv`
- `ekspor_pemasukan.csv`
- `ekspor_pengeluaran.csv`
- `ringkasan_YYYY-MM.csv`

## Menu

1. Tambah transaksi
2. Tampilkan semua transaksi
3. Tampilkan pemasukan
4. Tampilkan pengeluaran
5. Laporan bulanan
6. Ekspor semua transaksi
7. Ekspor ringkasan bulanan
8. Ekspor pemasukan
9. Ekspor pengeluaran
0. Keluar

## Validasi

Tanggal menggunakan `YYYY-MM-DD`, bulan laporan `YYYY-MM`, jenis harus `pemasukan` atau `pengeluaran`, dan nominal harus bilangan bulat lebih besar dari nol. Kategori kosong menjadi `Lainnya`; keterangan kosong menjadi `-`.

## Perlindungan data

Jika file CSV tidak dapat dibaca, program berhenti dan menampilkan kesalahan. Program tidak menganggap file rusak sebagai data kosong sehingga mengurangi risiko menimpa data lama. Buat cadangan `data_transaksi.csv` secara berkala.
