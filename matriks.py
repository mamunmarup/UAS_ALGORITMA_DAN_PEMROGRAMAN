"""Soal 1 - Aplikasi Analisis Nilai Matriks (CLI)."""

MIN_UKURAN, MAKS_UKURAN = 1, 5
BATAS_NILAI = 1_000_000


def input_bulat(pesan, minimum, maksimum):
    """Minta bilangan bulat sampai nilainya valid."""
    while True:
        teks = input(pesan).strip()
        try:
            nilai = int(teks)
        except ValueError:
            print("  Input salah: masukkan bilangan bulat.")
            continue
        if minimum <= nilai <= maksimum:
            return nilai
        print(f"  Input salah: rentang yang boleh {minimum} sampai {maksimum}.")


def isi_matriks():
    baris = input_bulat("Masukkan jumlah baris (1-5): ", MIN_UKURAN, MAKS_UKURAN)
    kolom = input_bulat("Masukkan jumlah kolom (1-5): ", MIN_UKURAN, MAKS_UKURAN)
    matriks = []                      # array dua dimensi
    for i in range(baris):
        data_baris = []
        for j in range(kolom):
            data_baris.append(input_bulat(
                f"Input elemen [{i}][{j}]: ", -BATAS_NILAI, BATAS_NILAI))
        matriks.append(data_baris)
    return matriks


def analisis(matriks):
    """Telusuri semua elemen satu kali: O(baris x kolom)."""
    total = 0
    jumlah = 0
    maksimum = minimum = matriks[0][0]
    for baris in matriks:
        for nilai in baris:
            total += nilai
            jumlah += 1
            if nilai > maksimum:
                maksimum = nilai
            if nilai < minimum:
                minimum = nilai
    return total, total / jumlah, maksimum, minimum


def tampilkan(matriks):
    print("\nIsi matriks:")
    for baris in matriks:
        print("  " + " ".join(f"{nilai:>8}" for nilai in baris))


def main():
    matriks = []
    while True:
        print("\n=== APLIKASI ANALISIS NILAI MATRIKS / ARRAY (CLI) ===")
        print("1. Input Matriks")
        print("2. Tampilkan Matriks")
        print("3. Analisis Nilai")
        print("4. Keluar")
        pilihan = input("Pilih menu [1-4]: ").strip()
        if pilihan == "1":
            matriks = isi_matriks()
        elif pilihan in ("2", "3") and not matriks:
            print("Matriks masih kosong. Pilih menu 1 dulu.")
        elif pilihan == "2":
            tampilkan(matriks)
        elif pilihan == "3":
            total, rata, maksimum, minimum = analisis(matriks)
            print(f"Total = {total} | Rata-rata = {rata:.2f} | "
                  f"Nilai Maksimum = {maksimum} | Nilai Minimum = {minimum}")
        elif pilihan == "4":
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak ada. Masukkan angka 1-4.")


if __name__ == "__main__":
    main()
