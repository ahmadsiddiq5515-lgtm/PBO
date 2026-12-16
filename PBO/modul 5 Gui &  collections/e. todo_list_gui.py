import tkinter as tk
from tkinter import messagebox, ttk

# b. Class model untuk list of objects
class Tugas:
    def __init__(self, nama_tugas, status="Belum Selesai"):
        self.nama_tugas = nama_tugas
        self.status = status

# a. Aplikasi GUI Manajemen Tugas (To-Do List)
class AplikasiToDoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("550x400")

        # b. List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # Frame Input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill=tk.X)

        tk.Label(frame_input, text="Nama Tugas:").pack(side=tk.LEFT, padx=5)
        self.entry_tugas = tk.Entry(frame_input, width=40)
        self.entry_tugas.pack(side=tk.LEFT, padx=5)

        # c. Tombol fitur: tambah, edit, tandai selesai, hapus
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah", width=12, command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Edit", width=12, command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Tandai Selesai", width=14, command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus", width=12, command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)

        # d. Tampilkan tugas dalam Treeview
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("No", "Tugas", "Status"), show="headings")
        self.tree.heading("No", text="No")
        self.tree.heading("Tugas", text="Nama Tugas")
        self.tree.heading("Status", text="Status")
        self.tree.column("No", width=40, anchor=tk.CENTER)
        self.tree.column("Tugas", width=320)
        self.tree.column("Status", width=120, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.pilih_baris)

    def refresh_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, t in enumerate(self.daftar_tugas, start=1):
            self.tree.insert("", tk.END, values=(idx, t.nama_tugas, t.status))

    def pilih_baris(self, event):
        selected = self.tree.selection()
        if selected:
            idx = self.tree.index(selected[0])
            self.entry_tugas.delete(0, tk.END)
            self.entry_tugas.insert(0, self.daftar_tugas[idx].nama_tugas)

    def tambah_tugas(self):
        nama = self.entry_tugas.get().strip()
        if not nama:
            messagebox.showwarning("Peringatan", "Nama tugas tidak boleh kosong!")
            return
        self.daftar_tugas.append(Tugas(nama))
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tabel()

    def edit_tugas(self):
        selected = self.tree.selection()
        nama_baru = self.entry_tugas.get().strip()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas di tabel terlebih dahulu!")
            return
        if not nama_baru:
            messagebox.showwarning("Peringatan", "Nama tugas baru tidak boleh kosong!")
            return
        idx = self.tree.index(selected[0])
        self.daftar_tugas[idx].nama_tugas = nama_baru
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tabel()

    def tandai_selesai(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang sudah selesai!")
            return
        idx = self.tree.index(selected[0])
        self.daftar_tugas[idx].status = "Selesai"
        self.refresh_tabel()

    def hapus_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan dihapus!")
            return
        idx = self.tree.index(selected[0])
        del self.daftar_tugas[idx]
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tabel()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiToDoList(root)
    root.mainloop()
