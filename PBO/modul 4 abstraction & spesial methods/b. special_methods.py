# a. Praktikkan contoh code & tambahkan method sesuai latihan
class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # b. Tambahkan method __len__ untuk mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # c. Implementasikan method __eq__ untuk menyatakan dua mahasiswa sama jika nilai sama
    def __eq__(self, other):
        return self.nilai == other.nilai

# d. Buat minimal 2 objek Mahasiswa dan tampilkan seluruh operasi
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)
m3 = Mahasiswa("Budi", 80)

# 1) Representasi string (print(obj))
print(m1)
print(m2)
print(f"Panjang nama {m2.nama}: {len(m2)} karakter")

# 2) Perbandingan kesetaraan nilai menggunakan == dan >
print("Apakah nilai m1 == m3?", m1 == m3)
print("Apakah nilai m1 == m2?", m1 == m2)
if m2 > m1:
    print(f"{m2.nama} memiliki nilai lebih tinggi")

# 3) Operasi matematika m1 + m2 dan m1 * 2
print("Total nilai (m1 + m2):", m1 + m2)
print("Nilai m1 x 2 =", m1 * 2)

# 4) Mengurutkan menggunakan sorted() dengan key lambda
list_mahasiswa = [m2, m1, m3]
terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)
print("\nDaftar Mahasiswa Terurut (Ascending):")
for m in terurut:
    print("-", m)