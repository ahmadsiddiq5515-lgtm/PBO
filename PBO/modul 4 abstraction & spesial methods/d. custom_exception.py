# a. Custom exception bawaan modul
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

# b. Buat custom exception baru bernama UmurTerlaluMudaError (umur < 5)
class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur kurang dari 5 tahun."""
    pass

# c. Buat custom exception UmurTerlaluTuaError (umur > 100)
class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur lebih dari 100 tahun."""
    pass

# e. Buat custom exception AkunTidakDiizinkanError untuk pendaftaran umur < 18
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika pendaftar berusia di bawah 18 tahun."""
    pass

def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda! Minimal 5 tahun.")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua! Maksimal 100 tahun.")
    return umur

# e. Fungsi baru daftar_akun(umur) yang hanya menerima umur 18 ke atas
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran ditolak: Umur minimal untuk daftar akun adalah 18 tahun.")
    return f"Akun berhasil didaftarkan untuk usia {umur} tahun!"

if __name__ == "__main__":
    # d. Ubah program agar user dapat memasukkan umur berkali-kali hingga valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur_valid = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!\n")
        except (UmurTidakValidError, UmurTerlaluMudaError, UmurTerlaluTuaError) as e:
            print("Validasi gagal:", e, "\n")
        else:
            print("Umur berhasil disimpan:", umur_valid)
            break

    # Uji fungsi daftar_akun() menggunakan umur yang sudah valid
    try:
        status = daftar_akun(umur_valid)
        print(status)
    except AkunTidakDiizinkanError as e:
        print("Status Akun:", e)