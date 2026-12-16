# 1. Class Parent: Karyawan
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Karyawan: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,.0f}"


# 2. Child Class: Manager (inherits Karyawan)
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    # Override method info_gaji()
    def info_gaji(self):
        total = self.gaji_pokok + self.tunjangan
        return f"[Manager] {self.nama} | Total Gaji: Rp{total:,.0f} (Pokok: Rp{self.gaji_pokok:,.0f} + Tunjangan: Rp{self.tunjangan:,.0f})"


# 3. Child Class: Programmer (inherits Karyawan)
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    # Override method info_gaji()
    def info_gaji(self):
        total = self.gaji_pokok + self.bonus
        return f"[Programmer] {self.nama} | Total Gaji: Rp{total:,.0f} (Pokok: Rp{self.gaji_pokok:,.0f} + Bonus: Rp{self.bonus:,.0f})"


# 4. Composition: Class Departemen
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # List of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_departemen} ===")
        for karyawan in self.daftar_karyawan:
            # Polymorphism: memanggil info_gaji() sesuai tipe objek
            print(karyawan.info_gaji())


# 5. Instansiasi
# 5a. Buat 2 Manager dan 2 Programmer
mgr1 = Manager("Budi Santoso", 8000000, 3000000)
mgr2 = Manager("Siti Aminah", 8500000, 3500000)
prg1 = Programmer("Andi Pratama", 6000000, 1500000)
prg2 = Programmer("Rina Melati", 6500000, 2000000)

# 5b. Tambahkan ke dalam departemen
dept = Departemen("Teknologi Informasi")
dept.tambah_karyawan(mgr1)
dept.tambah_karyawan(mgr2)
dept.tambah_karyawan(prg1)
dept.tambah_karyawan(prg2)

# 5c. Tampilkan info gaji semua karyawan
dept.tampilkan_karyawan()