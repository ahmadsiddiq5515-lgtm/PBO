# relasi aggregation
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # Jawaban Poin f: Method rata_rata() pada class Mahasiswa
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        total = sum(n.skor for n in self.daftar_nilai)
        return round(total / len(self.daftar_nilai), 2)


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# relasi composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 40)


if __name__ == "__main__":
    # Objek Universitas dan Prodi bawaan contoh
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")

    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    # Jawaban Poin a: Tambahkan 2 Program Studi baru ke objek universitas
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_bd = uni.buat_program("Bisnis Digital")

    # Jawaban Poin b: Pada masing-masing Program Studi, tambahkan minimal 2 Mata Kuliah
    mk_si1 = MataKuliah("SI201", "Basis Data")
    mk_si2 = MataKuliah("SI202", "Analisis Sistem")
    prodi_si.tambah_matakuliah(mk_si1)
    prodi_si.tambah_matakuliah(mk_si2)

    mk_bd1 = MataKuliah("BD301", "E-Commerce")
    mk_bd2 = MataKuliah("BD302", "Digital Marketing")
    prodi_bd.tambah_matakuliah(mk_bd1)
    prodi_bd.tambah_matakuliah(mk_bd2)

    # Jawaban Poin c: Buat 3 Mahasiswa dan tambahkan beberapa objek Nilai
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Andi")

    # Relasi association
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))

    m2.tambah_nilai(Nilai("TI101", 90))
    m2.tambah_nilai(Nilai("SI201", 88))
    m2.tambah_nilai(Nilai("SI202", 84))

    m3.tambah_nilai(Nilai("BD301", 92))
    m3.tambah_nilai(Nilai("BD302", 89))

    semua_mhs = [m1, m2, m3]

    # Jawaban Poin d: Tampilkan daftar mata kuliah dari setiap Program Studi
    print("=== DAFTAR MATA KULIAH SETIAP PROGRAM STUDI ===")
    for prodi in uni.programs:
        daftar_mk = ", ".join([f"{mk.kode} ({mk.nama})" for mk in prodi.daftar_matakuliah])
        print(f"- {prodi.nama}: {daftar_mk}")

    # Jawaban Poin e & f: Tampilkan daftar nilai dan rata-rata nilai setiap mahasiswa
    print("\n=== DAFTAR NILAI & RATA-RATA SETIAP MAHASISWA ===")
    for m in semua_mhs:
        rincian_nilai = ", ".join([f"{n.kode_mk}: {n.skor}" for n in m.daftar_nilai])
        print(f"- {m.nim} ({m.nama}) -> Nilai: [{rincian_nilai}] | Rata-rata: {m.rata_rata()}")

    # Jawaban Poin g: Panggil fungsi report_program untuk setiap Program Studi
    print("\n=== REPORT PROGRAM STUDI ===")
    for prodi in uni.programs:
        report_program(prodi, semua_mhs)