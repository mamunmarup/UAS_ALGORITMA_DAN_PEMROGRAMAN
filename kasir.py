"""Soal 2 - Sistem Kasir Sederhana (Terminal)."""

MAKS_ITEM = 50
MAKS_HARGA = 100_000_000
MAKS_QTY = 1000


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def input_bulat(pesan, minimum, maksimum):
    while True:
        teks = input(pesan).strip()
        try:
            nilai = int(teks)
        except ValueError:
            print("  Input salah: tulis angka saja, tanpa titik atau Rp.")
            continue
        if minimum <= nilai <= maksimum:
            return nilai
        print(f"  Input salah: rentang yang boleh {minimum} sampai {maksimum}.")


def tambah_item(keranjang):
    if len(keranjang) >= MAKS_ITEM:
        print("Keranjang penuh.")
        return
    nama = input("Nama item: ").strip()
    while not nama:
        print("  Nama tidak boleh kosong.")
        nama = input("Nama item: ").strip()
    nama = nama[:20]
    harga = input_bulat("Harga satuan: ", 1, MAKS_HARGA)
    qty = input_bulat("Qty: ", 1, MAKS_QTY)
    keranjang.append([nama, harga, qty])     # satu baris = satu item
    print(f"{nama} ditambahkan.")


def hitung_total(keranjang):
    total = 0
    for _, harga, qty in keranjang:
        total += harga * qty
    return total


def tampilkan_daftar(keranjang):
    if not keranjang:
        print("Keranjang masih kosong.")
        return
    print(f"{'No':<3}| {'Item':<20} | {'Qty':>4} | {'Harga':>14} | {'Subtotal':>16}")
    for no, (nama, harga, qty) in enumerate(keranjang, start=1):
        print(f"{no:<3}| {nama:<20} | {qty:>4} | {rupiah(harga):>14} | "
              f"{rupiah(harga * qty):>16}")
    print(f"Total Bayar: {rupiah(hitung_total(keranjang))}")


def bayar(keranjang):
    if not keranjang:
        print("Keranjang masih kosong, belum bisa bayar.")
        return
    tampilkan_daftar(keranjang)
    total = hitung_total(keranjang)
    while True:
        uang = input_bulat("Uang dibayar (0 = batal): ", 0, 10**15)
        if uang == 0:
            print("Pembayaran dibatalkan.")
            return
        if uang >= total:
            break
        print(f"  Uang kurang {rupiah(total - uang)}.")
    print("\n========== STRUK BELANJA ==========")
    tampilkan_daftar(keranjang)
    print(f"Tunai      : {rupiah(uang)}")
    print(f"Kembalian  : {rupiah(uang - total)}")
    print("=========== TERIMA KASIH ==========")
    keranjang.clear()                        # siap untuk pembeli berikutnya


def main():
    keranjang = []                           # array dua dimensi
    while True:
        print("\n=== SISTEM KASIR SEDERHANA (TERMINAL) ===")
        print("1. Tambah Item (Nama, Harga, Qty)")
        print("2. Tampilkan Daftar Belanja & Total")
        print("3. Proses Pembayaran & Cetak Struk")
        print("4. Keluar")
        pilihan = input("Pilih menu [1-4]: ").strip()
        if pilihan == "1":
            tambah_item(keranjang)
        elif pilihan == "2":
            tampilkan_daftar(keranjang)
        elif pilihan == "3":
            bayar(keranjang)
        elif pilihan == "4":
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak ada. Masukkan angka 1-4.")


if __name__ == "__main__":
    main()
