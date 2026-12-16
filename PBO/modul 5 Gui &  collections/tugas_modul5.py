import tkinter as tk
from tkinter import messagebox, ttk

# 1. Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = float(ipk)

    def info(self):
        return f"{self.nim} - {self.nama} ({self.jurusan}) | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        self.ipk = float(ipk_baru)

# 5. Aplikasi GUI dengan pendekatan OOP
class SistemManajemenMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa - Modul 5")
        self.root.geometry("760x520")

        # 2a. Dictionary untuk menyimpan objek mahasiswa dengan NIM sebagai key
        self.data_mahasiswa = {
            "202512045": Mahasiswa("202512045", "Ahmad Siddiq Al-Basri", "Teknik Informatika", 3.85),
            "202512024": Mahasiswa("202512024", "Archy Virgi Praditya", "Teknik Informatika", 3.72),
            "202511010": Mahasiswa("202511010", "Siti Rahmawati", "Teknik Elektro", 3.60)
        }

        # 3a. Frame input data mahasiswa (NIM, Nama, Jurusan, IPK)
        frame_input = tk.LabelFrame(root, text="Form Data Mahasiswa", padx=10, pady=10)
        frame_input.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.entry_nim = tk.Entry(frame_input, width=25)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=3)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky=tk.W, padx=10, pady=3)
        self.entry_nama = tk.Entry(frame_input, width=30)
        self.entry_nama.grid(row=0, column=3, padx=5, pady=3)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.combo_jurusan = ttk.Combobox(
            frame_input, width=22, state="readonly",
            values=["Teknik Informatika", "Teknik Elektro", "Teknik Mesin", "Sistem Informasi"]
        )
        self.combo_jurusan.grid(row=1, column=1, padx=5, pady=3)
        self.combo_jurusan.current(0)

        tk.Label(frame_input, text="IPK (0.00 - 4.00):").grid(row=1, column=2, sticky=tk.W, padx=10, pady=3)
        self.entry_ipk = tk.Entry(frame_input, width=30)
        self.entry_ipk.grid(row=1, column=3, padx=5, pady=3)

        # 3b. Tombol operasi CRUD
        frame_crud = tk.Frame(root, pady=5)
        frame_crud.pack()

        tk.Button(frame_crud, text="Tambah", width=12, bg="#4CAF50", fg="white", command=self.tambah_mhs).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_crud, text="Update Data", width=12, bg="#2196F3", fg="white", command=self.update_mhs).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_crud, text="Hapus", width=12, bg="#f44336", fg="white", command=self.hapus_mhs).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_crud, text="Reset Form", width=12, command=self.reset_form).pack(side=tk.LEFT, padx=4)

        # 3d & 3e. Frame Pencarian & Filter Jurusan
        frame_filter = tk.LabelFrame(root, text="Pencarian & Filter", padx=10, pady=8)
        frame_filter.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(frame_filter, text="Cari NIM/Nama:").pack(side=tk.LEFT)
        self.entry_cari = tk.Entry(frame_filter, width=22)
        self.entry_cari.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_filter, text="Cari", command=self.cari_mhs).pack(side=tk.LEFT, padx=3)

        tk.Label(frame_filter, text="  Filter Jurusan:").pack(side=tk.LEFT, padx=5)
        self.filter_jurusan = ttk.Combobox(
            frame_filter, width=20, state="readonly",
            values=["Semua", "Teknik Informatika", "Teknik Elektro", "Teknik Mesin", "Sistem Informasi"]
        )
        self.filter_jurusan.current(0)
        self.filter_jurusan.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_filter, text="Terapkan", command=self.filter_data).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_filter, text="Tampilkan Semua", command=self.tampilkan_semua).pack(side=tk.LEFT, padx=3)

        # 3c. Treeview untuk menampilkan daftar mahasiswa
        frame_tabel = tk.Frame(root, padx=10, pady=5)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("NIM", "Nama", "Jurusan", "IPK"), show="headings")
        for col, w in [("NIM", 110), ("Nama", 240), ("Jurusan", 180), ("IPK", 80)]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor=tk.CENTER if col in ("NIM", "IPK") else tk.W)
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_tabel)

        # 4a, 4b, 4c. Frame Fitur Tambahan (Statistik IPK & Export TXT)
        frame_ekstra = tk.Frame(root, padx=10, pady=8)
        frame_ekstra.pack(fill=tk.X)

        tk.Button(frame_ekstra, text="Statistik IPK (Rata-rata & Tertinggi)", command=self.statistik_ipk).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_ekstra, text="Export ke File (.txt)", command=self.export_txt).pack(side=tk.LEFT, padx=5)

        self.label_stats = tk.Label(frame_ekstra, text="Rata-rata IPK: - | Tertinggi: -", font=("Arial", 9, "bold"))
        self.label_stats.pack(side=tk.RIGHT, padx=5)

        self.tampilkan_semua()

    # 5d. Validasi input
    def validasi_input(self):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get().strip()
        ipk_str = self.entry_ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk_str:
            messagebox.showwarning("Validasi", "Semua field wajib diisi!")
            return None
        try:
            ipk = float(ipk_str)
            if ipk < 0.0 or ipk > 4.0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Validasi", "IPK harus berupa angka antara 0.00 sampai 4.00!")
            return None
        return nim, nama, jurusan, ipk

    # 2b & 3b. Tambah Mahasiswa
    def tambah_mhs(self):
        data = self.validasi_input()
        if not data:
            return
        nim, nama, jurusan, ipk = data
        if nim in self.data_mahasiswa:
            messagebox.showerror("Duplikat", f"NIM {nim} sudah terdaftar!")
            return
        self.data_mahasiswa[nim] = Mahasiswa(nim, nama, jurusan, ipk)
        self.tampilkan_semua()
        self.reset_form()
        messagebox.showinfo("Sukses", "Data mahasiswa berhasil ditambahkan!")

    # 1b & 3b. Update Data & IPK Mahasiswa
    def update_mhs(self):
        data = self.validasi_input()
        if not data:
            return
        nim, nama, jurusan, ipk = data
        if nim not in self.data_mahasiswa:
            messagebox.showerror("Error", f"NIM {nim} tidak ditemukan untuk diupdate!")
            return
        mhs = self.data_mahasiswa[nim]
        mhs.nama = nama
        mhs.jurusan = jurusan
        mhs.update_ipk(ipk)
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Data NIM {nim} berhasil diperbarui!")

    # 2b & 3b. Hapus Mahasiswa
    def hapus_mhs(self):
        nim = self.entry_nim.get().strip()
        if nim in self.data_mahasiswa:
            del self.data_mahasiswa[nim]
            self.tampilkan_semua()
            self.reset_form()
            messagebox.showinfo("Sukses", f"Mahasiswa NIM {nim} berhasil dihapus!")
        else:
            messagebox.showwarning("Peringatan", "Pilih mahasiswa dari tabel atau isi NIM yang valid!")

    # 2b. Tampilkan Semua Mahasiswa
    def tampilkan_semua(self):
        self.render_tabel(list(self.data_mahasiswa.values()))

    def render_tabel(self, list_mhs):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for m in list_mhs:
            self.tree.insert("", tk.END, values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))

    def isi_form_dari_tabel(self, event):
        selected = self.tree.selection()
        if selected:
            vals = self.tree.item(selected[0])["values"]
            self.entry_nim.delete(0, tk.END)
            self.entry_nim.insert(0, str(vals[0]))
            self.entry_nama.delete(0, tk.END)
            self.entry_nama.insert(0, vals[1])
            self.combo_jurusan.set(vals[2])
            self.entry_ipk.delete(0, tk.END)
            self.entry_ipk.insert(0, str(vals[3]))

    def reset_form(self):
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_ipk.delete(0, tk.END)
        self.combo_jurusan.current(0)

    # 2b & 3d. Cari berdasarkan NIM atau Nama
    def cari_mhs(self):
        keyword = self.entry_cari.get().strip().lower()
        if not keyword:
            self.tampilkan_semua()
            return
        hasil = [
            m for m in self.data_mahasiswa.values()
            if keyword in m.nim.lower() or keyword in m.nama.lower()
        ]
        self.render_tabel(hasil)

    # 3e. Filter berdasarkan jurusan
    def filter_data(self):
        jur = self.filter_jurusan.get()
        if jur == "Semua":
            self.tampilkan_semua()
        else:
            hasil = [m for m in self.data_mahasiswa.values() if m.jurusan == jur]
            self.render_tabel(hasil)

    # 4a & 4b. Rata-rata IPK & IPK Tertinggi
    def statistik_ipk(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("Info", "Data mahasiswa kosong.")
            return
        semua = list(self.data_mahasiswa.values())
        rata_rata = sum(m.ipk for m in semua) / len(semua)
        tertinggi = max(semua, key=lambda x: x.ipk)
        self.label_stats.config(
            text=f"Rata-rata IPK: {rata_rata:.2f} | Tertinggi: {tertinggi.nama} ({tertinggi.ipk:.2f})"
        )

    # 4c. Export data ke file teks
    def export_txt(self):
        if not self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diexport!")
            return
        nama_file = "data_mahasiswa.txt"
        with open(nama_file, "w", encoding="utf-8") as f:
            f.write("=== LAPORAN DATA MAHASISWA ===\n")
            for m in self.data_mahasiswa.values():
                f.write(m.info() + "\n")
        messagebox.showinfo("Export Berhasil", f"Data berhasil disimpan ke '{nama_file}'!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemManajemenMahasiswa(root)
    root.mainloop()
