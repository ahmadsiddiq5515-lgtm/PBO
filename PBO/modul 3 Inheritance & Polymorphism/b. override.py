import math

# Contoh code dari modul
class Hewan:
    def bersuara(self):
        return "Hewan bersuara"

class Kucing(Hewan):
    def bersuara(self):
        return "Meow!"

class Anjing(Hewan):
    def bersuara(self):
        return "Woof!"

hewan_list = [Hewan(), Kucing(), Anjing()]
for h in hewan_list:
    print(h.bersuara())

print("-" * 40)

# a. Buat class Bentuk dengan method luas() yang mengembalikan 0
class Bentuk:
    def luas(self):
        return 0

# b. Buat class Persegi dan Lingkaran yang meng-override method luas()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

# c. Demonstrasikan pemanggilan method luas() dari objek masing-masing class
daftar_bentuk = [Bentuk(), Persegi(5), Lingkaran(7)]
for b in daftar_bentuk:
    print(f"Luas {b.__class__.__name__}: {b.luas():.2f}")