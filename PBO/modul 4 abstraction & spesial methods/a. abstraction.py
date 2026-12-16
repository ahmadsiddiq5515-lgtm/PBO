from abc import ABC, abstractmethod
import math

# a. Praktikkan contoh code
class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari

# d. Tambahkan parameter lain pada PersegiPanjang yaitu warna kemudian tampilkan warnanya
class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna="Putih"):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return f"Persegi Panjang ({self.panjang}x{self.lebar}), Warna: {self.warna}"

# b. Tambahkan class Persegi dengan atribut sisi dan implementasi luas() serta keliling()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

    def keliling(self):
        return 4 * self.sisi

# Instansiasi & Output (Poin a, c, d)
l = Lingkaran(5)
p = PersegiPanjang(4, 3, "Biru")
persegi = Persegi(6)

print(f"Luas Lingkaran: {l.luas():.2f}")
print(f"Keliling Lingkaran: {l.keliling():.2f}")
print("-" * 40)
print(p.info())
print(f"Luas Persegi Panjang: {p.luas()}")
print(f"Keliling Persegi Panjang: {p.keliling()}")
print("-" * 40)
# c. Instansiasi objek Persegi dan tampilkan luas serta kelilingnya
print(f"Luas Persegi (sisi 6): {persegi.luas()}")
print(f"Keliling Persegi (sisi 6): {persegi.keliling()}")