# a. Praktikkan contoh code operasi aritmatika aman
def operasi():
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()
    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # b. Pesan khusus jika user memasukkan string kosong / menekan Enter
        if x == "" or y == "":
            raise ValueError("Input tidak boleh kosong! Silakan isi kedua angka.")

        a = float(x)
        b = float(y)

        # c. Validasi agar user hanya boleh memasukkan angka positif
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan (tidak boleh negatif).")

        if pilihan == "1":
            hasil = a / b  # Berpotensi memicu ZeroDivisionError
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid. Gunakan 1 atau 2.")

    except ValueError as ve:
        print("Input salah:", ve)
    except ZeroDivisionError:
        print("Error: Penyebut tidak boleh nol pada operasi pembagian!")
    except Exception as e:
        print("Terjadi kesalahan:", e)
    else:
        # d. Blok else dijalankan hanya jika tidak ada exception
        print(f"Hasil operasi: {hasil}")
    finally:
        # e. Blok finally selalu dijalankan di akhir
        print("Selesai memproses input.\n")

if __name__ == "__main__":
    operasi()