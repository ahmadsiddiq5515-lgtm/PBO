from datetime import date, timedelta


class Buku:
    def __init__(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    # Getter & Setter lokasi rak (private)
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, rak_baru: str):
        if not rak_baru:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = rak_baru

    # Method manajemen stok
    def tambah_stok(self, jumlah: int = 1):
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus lebih dari 0.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int = 1):
        if jumlah <= 0:
            raise ValueError("Jumlah pengurangan stok harus lebih dari 0.")
        if self._stok < jumlah:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah

    def get_stok(self):
        return self._stok


class Peminjaman:
    def __init__(self, buku: Buku, tanggal_pinjam: str, tanggal_kembali: str, status: str = "Dipinjam"):
        self.buku = buku                            # Association ke objek Buku
        self.kode_buku = buku.kode_buku             # Atribut kode_buku sesuai ketentuan
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def info_peminjaman(self):
        return (
            f"Kode Buku: {self.kode_buku} ({self.buku.judul}) | "
            f"Tgl Pinjam: {self.tanggal_pinjam} | "
            f"Batas/Tgl Kembali: {self.tanggal_kembali} | "
            f"Status: {self.status}"
        )


class Anggota:
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        self.id_anggota = id_anggota            # public
        self.nama = nama                        # public
        self._maks_pinjam = maks_pinjam         # protected
        self.__status_aktif = status_aktif      # private
        self.daftar_peminjaman = []             # Aggregation: menampung objek Peminjaman

    # Getter & Setter status aktif (private)
    def get_status(self):
        return "Aktif" if self.__status_aktif else "Non-Aktif"

    def set_status(self, status_baru: bool):
        if not isinstance(status_baru, bool):
            raise ValueError("Status aktif harus berupa boolean (True/False).")
        self.__status_aktif = status_baru

    def pinjam_buku(self, buku: Buku, tgl_pinjam: str, lama_hari: int = 7):
        if not self.__status_aktif:
            print(f"[Gagal] Anggota {self.nama} berstatus Non-Aktif.")
            return

        pinjaman_aktif = [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]
        if len(pinjaman_aktif) >= self._maks_pinjam:
            print(f"[Gagal] {self.nama} telah mencapai batas maksimal peminjaman ({self._maks_pinjam} buku).")
            return

        if buku.get_stok() <= 0:
            print(f"[Gagal] Stok buku '{buku.judul}' sedang kosong.")
            return

        # Kurangi stok buku dan buat objek Peminjaman
        buku.kurangi_stok(1)
        tgl_obj = date.fromisoformat(tgl_pinjam)
        batas_kembali = (tgl_obj + timedelta(days=lama_hari)).isoformat()

        transaksi = Peminjaman(buku, tgl_pinjam, batas_kembali, status="Dipinjam")
        self.daftar_peminjaman.append(transaksi)
        print(f"[Berhasil] {self.nama} meminjam '{buku.judul}' (Kode: {buku.kode_buku}).")

    def kembalikan_buku(self, kode_buku: str, tgl_dikembalikan: str):
        for transaksi in self.daftar_peminjaman:
            if transaksi.kode_buku == kode_buku and transaksi.status == "Dipinjam":
                transaksi.status = "Dikembalikan"
                transaksi.tanggal_kembali = tgl_dikembalikan
                transaksi.buku.tambah_stok(1)
                print(f"[Berhasil] {self.nama} mengembalikan buku '{transaksi.buku.judul}' pada {tgl_dikembalikan}.")
                return
        print(f"[Info] Tidak ditemukan pinjaman aktif dengan kode '{kode_buku}' atas nama {self.nama}.")


class Perpustakaan:
    def __init__(self, nama_perpus: str):
        self.nama_perpus = nama_perpus
        self.koleksi_buku = []                  # Composition: Perpustakaan memiliki & mengelola Buku

    def tambah_buku_baru(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        buku_baru = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.koleksi_buku.append(buku_baru)
        return buku_baru


if __name__ == "__main__":
    # Inisialisasi Perpustakaan (Composition)
    perpus = Perpustakaan("Perpustakaan STITEK Bontang")

    # d.1. Buat 3 buku melalui objek Perpustakaan
    b1 = perpus.tambah_buku_baru("Pemrograman Python", "Guido van Rossum", "BK01", 5, "Rak A-01")
    b2 = perpus.tambah_buku_baru("Sistem Basis Data", "Ramez Elmasri", "BK02", 3, "Rak B-02")
    b3 = perpus.tambah_buku_baru("Kecerdasan Buatan", "Stuart Russell", "BK03", 4, "Rak C-01")

    # d.2. Buat 2 anggota
    a1 = Anggota("A001", "Ahmad Siddiq", maks_pinjam=3, status_aktif=True)
    a2 = Anggota("A002", "Archy Virgi", maks_pinjam=2, status_aktif=True)

    print("=== PROSES PEMINJAMAN & PENGEMBALIAN ===")
    # d.3. Anggota 1 pinjam 2 buku
    a1.pinjam_buku(b1, "2026-11-20")
    a1.pinjam_buku(b2, "2026-11-20")

    # d.4. Anggota 2 pinjam 1 buku
    a2.pinjam_buku(b3, "2026-11-21")

    # d.5. Pengembalian buku (Anggota 1 mengembalikan buku BK01)
    a1.kembalikan_buku("BK01", "2026-11-25")

    # e.1. Demonstrasi: Informasi buku dan stoknya
    print("\n=== 1. INFORMASI BUKU DAN STOKNYA ===")
    for buku in perpus.koleksi_buku:
        print(
            f"[{buku.kode_buku}] {buku.judul} - Penulis: {buku.penulis} | "
            f"Stok: {buku.get_stok()} | Lokasi: {buku.get_lokasi_rak()}"
        )

    # e.2. Demonstrasi: Informasi anggota
    print("\n=== 2. INFORMASI ANGGOTA ===")
    for anggota in [a1, a2]:
        print(
            f"ID: {anggota.id_anggota} | Nama: {anggota.nama} | "
            f"Maks Pinjam: {anggota._maks_pinjam} | Status: {anggota.get_status()}"
        )

    # e.3. Demonstrasi: Daftar peminjaman masing-masing anggota
    print("\n=== 3. DAFTAR PEMINJAMAN MASING-MASING ANGGOTA ===")
    for anggota in [a1, a2]:
        print(f"Anggota: {anggota.nama} ({anggota.id_anggota})")
        if not anggota.daftar_peminjaman:
            print("  - Belum ada riwayat peminjaman.")
        else:
            for p in anggota.daftar_peminjaman:
                print(f"  - {p.info_peminjaman()}")