from abc import ABC, abstractmethod

# 4. Custom Exception
class PoinTidakValidError(Exception):
    """Exception jika poin bernilai negatif."""
    pass

# 1. Abstraction: Abstract class Pengguna
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass

# 1 & 2. Class turunan Member dengan Special Methods
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        self.poin = poin

    # Implementasi abstract method akses()
    def akses(self):
        return f"Hak Akses Member ({self.nama}): Akses penuh katalog & penukaran poin."

    # Special Method __str__
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    # Special Method __add__
    def __add__(self, other):
        return self.poin + other.poin

    # Special Method __len__
    def __len__(self):
        return len(self.nama)

# 3 & 4. Fungsi helper untuk input poin dengan Exception Handling
def input_poin_member(nama_member):
    while True:
        raw = input(f"Masukkan poin untuk {nama_member}: ").strip()
        try:
            if raw == "":
                raise ValueError("Input tidak boleh kosong!")
            nilai_poin = int(raw)
            if nilai_poin < 0:
                raise PoinTidakValidError("Poin tidak boleh bernilai negatif!")
            return nilai_poin
        except PoinTidakValidError as pe:
            print("Custom Exception:", pe)
        except ValueError as ve:
            print("ValueError:", ve)

# 5. Program Utama & Pengujian
if __name__ == "__main__":
    print("=== Input Data Member ===")
    poin_m1 = input_poin_member("Ahmad Siddiq")
    poin_m2 = input_poin_member("Budi Santoso")

    m1 = Member("Ahmad Siddiq", poin_m1)
    m2 = Member("Budi Santoso", poin_m2)

    print("\n=== Hasil Informasi Member ===")
    # Info Member (print()) & Hak Akses
    print(m1)
    print(m1.akses())
    print(m2)
    print(m2.akses())

    # Jumlah poin (m1 + m2)
    print(f"\nTotal Poin Gabungan (m1 + m2): {m1 + m2}")

    # Panjang nama (len(m1))
    print(f"Panjang Nama m1 ({m1.nama}): {len(m1)} karakter")