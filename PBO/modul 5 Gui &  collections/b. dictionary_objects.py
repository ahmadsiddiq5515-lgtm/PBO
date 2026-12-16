# a. Buat class Pelanggan dengan atribut: id_pelanggan, nama, email
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"[{self.id_pelanggan}] {self.nama} ({self.email})"

# b. Buat dictionary yang menyimpan objek pelanggan dengan id sebagai key
data_pelanggan = {
    "PLG01": Pelanggan("PLG01", "Ahmad Siddiq", "ahmad@email.com"),
    "PLG02": Pelanggan("PLG02", "Budi Santoso", "budi@email.com"),
    "PLG03": Pelanggan("PLG03", "Citra Lestari", "citra@email.com")
}

# c. Implementasikan fungsi untuk menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(db, pelanggan):
    db[pelanggan.id_pelanggan] = pelanggan
    print(f"Berhasil menambah: {pelanggan.nama}")

def hapus_pelanggan(db, id_pelanggan):
    if id_pelanggan in db:
        terhapus = db.pop(id_pelanggan)
        print(f"Berhasil menghapus: {terhapus.nama}")
    else:
        print(f"ID {id_pelanggan} tidak ditemukan.")

def cari_pelanggan(db, id_pelanggan):
    if id_pelanggan in db:
        print(f"Ditemukan -> {db[id_pelanggan].info()}")
    else:
        print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")

# d. Tampilkan seluruh daftar pelanggan
def tampilkan_semua(db):
    print("\n=== Daftar Pelanggan ===")
    for key, plg in db.items():
        print(plg.info())
    print("-" * 35)

# Demonstrasi seluruh fungsi
tampilkan_semua(data_pelanggan)
tambah_pelanggan(data_pelanggan, Pelanggan("PLG04", "Dina Amelia", "dina@email.com"))
cari_pelanggan(data_pelanggan, "PLG02")
hapus_pelanggan(data_pelanggan, "PLG01")
tampilkan_semua(data_pelanggan)
