# a. Buat class Buku dengan atribut: judul, penulis, tahun
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"'{self.judul}' oleh {self.penulis} ({self.tahun})"

# b. Buat list yang berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Filosofi Teras", "Henry Manampiring",  2018),
    Buku("Pulang", "Tere Liye", 2015)
]

print("=== Seluruh Daftar Buku ===")
for b in daftar_buku:
    print("-", b.info())

# c. Implementasikan fungsi untuk mencari buku berdasarkan penulis
def cari_buku_penulis(list_buku, nama_penulis):
    hasil = []
    for buku in list_buku:
        if nama_penulis.lower() in buku.penulis.lower():
            hasil.append(buku)
    return hasil

# d. Tampilkan hasil pencarian
kata_kunci = "Tere Liye"
print(f"\n=== Hasil Pencarian Penulis: '{kata_kunci}' ===")
hasil_pencarian = cari_buku_penulis(daftar_buku, kata_kunci)

if hasil_pencarian:
    for buku in hasil_pencarian:
        print("-", buku.info())
else:
    print("Buku tidak ditemukan.")
