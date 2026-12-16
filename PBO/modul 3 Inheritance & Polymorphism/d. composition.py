# Contoh code dari modul
class Mesin:
    def __init__(self, jenis):
        self.jenis = jenis

    def hidupkan(self):
        return f"Mesin {self.jenis} hidup"

class Mobil:
    def __init__(self, merk, mesin):
        self.merk = merk
        self.mesin = mesin

    def info(self):
        return f"Mobil {self.merk} dengan {self.mesin.hidupkan()}"

mesin = Mesin("Bensin")
mobil = Mobil("Honda", mesin)
print(mobil.info())

print("-" * 40)

# a. Buat class Penulis dengan atribut nama
class Penulis:
    def __init__(self, nama):
        self.nama = nama

# b. Buat class Buku yang memiliki Penulis (composition)
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition (has-a)

    def info_buku(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"

# c. Demonstrasikan cara mengakses data penulis dari objek buku
penulis1 = Penulis("Tere Liye")
buku1 = Buku("Bumi", penulis1)

print(buku1.info_buku())
print("Akses langsung atribut penulis:", buku1.penulis.nama)