# Contoh code dari modul
class Burung:
    def terbang(self):
        return "Burung terbang tinggi"

class Pesawat:
    def terbang(self):
        return "Pesawat lepas landas"

def uji_terbang(obj):
    print(obj.terbang())

b = Burung()
p = Pesawat()
uji_terbang(b)
uji_terbang(p)

print("-" * 40)

# a. Buat dua class berbeda (Laptop, Smartphone) dengan method nyalakan()
class Laptop:
    def nyalakan(self):
        return "Laptop menyala: Booting sistem operasi..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala: Layar kunci aktif..."

# b. Buat fungsi tes_nyala(obj) yang memanggil method nyalakan()
def tes_nyala(obj):
    print(obj.nyalakan())

# c. Demonstrasikan duck typing dengan memanggil fungsi tersebut untuk kedua objek
laptop_saya = Laptop()
hp_saya = Smartphone()

tes_nyala(laptop_saya)
tes_nyala(hp_saya)