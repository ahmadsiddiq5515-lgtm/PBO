# a. Praktikkan contoh code
class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        return f"Kendaraan: {self.merk} ({self.tahun})"

class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        return f"Mobil: {self.merk}, {self.jumlah_pintu} pintu ({self.tahun})"

k = Kendaraan("Yamaha", 2020)
m = Mobil("Toyota", 2022, 4)
print(k.info())
print(m.info())

print("-" * 40)

# b. Buat class Person dengan atribut nama dan umur
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Person: {self.nama} ({self.umur} tahun)"

# c. Buat class Mahasiswa yang mewarisi Person, tambahkan atribut nim
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        # d. Gunakan super() untuk inisialisasi atribut dari parent class
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama}, NIM: {self.nim} ({self.umur} tahun)"

# e. Instansiasi objek dan panggil method info()
mhs = Mahasiswa("Ahmad Siddiq Al-Basri", 20, "202512045")
print(mhs.info())