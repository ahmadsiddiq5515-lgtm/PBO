class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    # Getter protected (_semester)
    def get_semester(self):
        return self._semester

    # Setter protected (_semester)
    def set_semester(self, semester_baru):
        if semester_baru < 1:
            raise ValueError("Semester harus minimal 1.")
        self._semester = semester_baru

    # Getter private (__ipk)
    def get_ipk(self):
        return self.__ipk

    # Setter private (__ipk)
    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada di antara 0.0 dan 4.0.")
        self.__ipk = round(ipk_baru, 2)


if __name__ == "__main__":
    # Jawaban Poin b: Buat objek 2 Mahasiswa dan tampilkan nim, nama, semester, dan IPK
    mhs1 = Mahasiswa("202512045", "Ahmad Siddiq", 3, 3.65)
    mhs2 = Mahasiswa("202512024", "Archy Virgi", 3, 3.50)

    print("=== DATA AWAL MAHASISWA ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")

    # Jawaban Poin c: Ganti semester dan IPK menggunakan setter
    mhs1.set_semester(4)
    mhs1.set_ipk(3.85)

    mhs2.set_semester(4)
    mhs2.set_ipk(3.72)

    print("\n=== DATA SETELAH DIUBAH ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")