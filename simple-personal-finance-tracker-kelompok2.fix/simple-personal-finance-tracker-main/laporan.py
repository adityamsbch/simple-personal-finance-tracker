"""Perhitungan laporan, dashboard, dan ekspor data."""
from data import muat_transaksi, ekspor_ke_csv
from transaksi import input_bulan

def hitung_laporan(bulan, transaksi):
    data_bulanan = []
    for item in transaksi:
        if item["tanggal"][:7] == bulan:
            data_bulanan.append(item)

    total_masuk = 0
    total_keluar = 0
    per_kategori = {}
    for item in data_bulanan:
        nominal = float(item["nominal"])
        if item["jenis"] == "pemasukan":
            total_masuk += nominal
        elif item["jenis"] == "pengeluaran":
            total_keluar += nominal
            kategori = item["kategori"]
            if kategori in per_kategori:
                per_kategori[kategori] += nominal
            else:
                per_kategori[kategori] = nominal

    saldo = total_masuk - total_keluar
    if total_masuk == 0:
        saving_rate = "Tidak dapat dihitung (pemasukan = 0)"
    else:
        persentase = saldo / total_masuk * 100
        saving_rate = f"{persentase:.2f}%"

    kategori_terbesar = "-"
    nilai_terbesar = 0
    for kategori in per_kategori:
        if per_kategori[kategori] > nilai_terbesar:
            nilai_terbesar = per_kategori[kategori]
            kategori_terbesar = kategori

    return {
        "bulan": bulan,
        "jumlah": len(data_bulanan),
        "total_masuk": total_masuk,
        "total_keluar": total_keluar,
        "saldo": saldo,
        "saving_rate": saving_rate,
        "per_kategori": per_kategori,
        "kategori_terbesar": kategori_terbesar
    }

def laporan_bulanan():
    bulan = input_bulan()
    transaksi = muat_transaksi()
    hasil = hitung_laporan(bulan, transaksi)
    if hasil["jumlah"] == 0:
        print(f"Tidak ada transaksi pada {bulan}.")
        return

    print(f"\n=== LAPORAN KEUANGAN {bulan} ===")
    print(f"Total pemasukan   : Rp {hasil['total_masuk']:,.0f}")
    print(f"Total pengeluaran : Rp {hasil['total_keluar']:,.0f}")
    print(f"Saldo             : Rp {hasil['saldo']:,.0f}")
    print(f"Saving rate       : {hasil['saving_rate']}")

    if len(hasil["per_kategori"]) > 0:
        print("\nPengeluaran per kategori:")
        daftar_kategori = []
        for kategori in hasil["per_kategori"]:
            daftar_kategori.append(kategori)

        # Pengurutan sederhana tanpa lambda atau sorted().
        for i in range(len(daftar_kategori)):
            for j in range(i + 1, len(daftar_kategori)):
                a = daftar_kategori[i]
                b = daftar_kategori[j]
                if hasil["per_kategori"][b] > hasil["per_kategori"][a]:
                    daftar_kategori[i] = b
                    daftar_kategori[j] = a

        for kategori in daftar_kategori:
            nilai = hasil["per_kategori"][kategori]
            print(f"- {kategori:<18}: Rp {nilai:,.0f}")
        print(f"Kategori terbesar: {hasil['kategori_terbesar']}")

def dashboard():
    transaksi = muat_transaksi()
    total_masuk = 0
    total_keluar = 0
    for item in transaksi:
        nominal = float(item["nominal"])
        if item["jenis"] == "pemasukan":
            total_masuk += nominal
        elif item["jenis"] == "pengeluaran":
            total_keluar += nominal

    saldo = total_masuk - total_keluar
    print("\n" + "=" * 55)
    print("          DASHBOARD KEUANGAN PRIBADI")
    print("=" * 55)
    print(f"Saldo saat ini    : Rp {saldo:,.0f}")
    print(f"Total pemasukan   : Rp {total_masuk:,.0f}")
    print(f"Total pengeluaran : Rp {total_keluar:,.0f}")
    print(f"Total transaksi   : {len(transaksi)}")

    if len(transaksi) > 0:
        print("\nLima transaksi terakhir:")
        awal = len(transaksi) - 5
        if awal < 0:
            awal = 0
        for i in range(awal, len(transaksi)):
            item = transaksi[i]
            nominal = float(item["nominal"])
            print(f"{item['tanggal']} | {item['jenis']:<12} | {item['kategori']:<12} | Rp {nominal:,.0f}")
    print("=" * 55)

def ekspor_transaksi():
    transaksi = muat_transaksi()
    if len(transaksi) == 0:
        print("Tidak ada transaksi untuk diekspor.")
        return
    ekspor_ke_csv("ekspor_transaksi.csv", transaksi)
    print("Seluruh transaksi diekspor ke ekspor_transaksi.csv.")

def ekspor_ringkasan():
    bulan = input_bulan()
    transaksi = muat_transaksi()
    hasil = hitung_laporan(bulan, transaksi)
    if hasil["jumlah"] == 0:
        print(f"Tidak ada transaksi pada {bulan}.")
        return

    nama_file = f"ringkasan_{bulan}.csv"
    kolom = ["bulan", "total_pemasukan", "total_pengeluaran", "saldo", "saving_rate", "kategori_pengeluaran_terbesar"]
    data_ringkasan = [{
        "bulan": bulan,
        "total_pemasukan": hasil["total_masuk"],
        "total_pengeluaran": hasil["total_keluar"],
        "saldo": hasil["saldo"],
        "saving_rate": hasil["saving_rate"],
        "kategori_pengeluaran_terbesar": hasil["kategori_terbesar"]
    }]
    ekspor_ke_csv(nama_file, data_ringkasan, kolom)
    print(f"Ringkasan berhasil diekspor ke {nama_file}.")

def ekspor_terfilter(jenis):
    transaksi = muat_transaksi()
    data_terpilih = []
    for item in transaksi:
        if item["jenis"] == jenis:
            data_terpilih.append(item)

    if len(data_terpilih) == 0:
        print(f"Tidak ada transaksi {jenis} untuk diekspor.")
        return

    nama_file = f"ekspor_{jenis}.csv"
    ekspor_ke_csv(nama_file, data_terpilih)
    total = 0
    for item in data_terpilih:
        total += float(item["nominal"])
    print(f"{len(data_terpilih)} transaksi {jenis} diekspor ke {nama_file}.")
    print(f"Total nominal: Rp {total:,.0f}")
