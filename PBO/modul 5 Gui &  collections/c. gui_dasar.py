import tkinter as tk
from tkinter import messagebox

class AplikasiGUIDasar:
    def __init__(self, root):
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("350x220")

        # a. Komponen 1: Label
        self.label = tk.Label(root, text="Masukkan Teks / Nama Anda:", font=("Arial", 11))
        self.label.pack(pady=10)

        # a. Komponen 2: Entry
        self.entry = tk.Entry(root, width=32, font=("Arial", 10))
        self.entry.pack(pady=5)

        # a. Komponen 3: Button Tampilkan
        self.btn_tampil = tk.Button(
            root, text="Tampilkan Pesan", bg="#4CAF50", fg="white",
            command=self.tampilkan_pesan
        )
        self.btn_tampil.pack(pady=8)

        # c. Tambahkan button untuk menghapus isi Entry
        self.btn_hapus = tk.Button(
            root, text="Hapus Teks", bg="#f44336", fg="white",
            command=self.hapus_entry
        )
        self.btn_hapus.pack(pady=5)

    # b. Fungsi menampilkan isi Entry di messagebox ketika button diklik
    def tampilkan_pesan(self):
        teks = self.entry.get().strip()
        if teks:
            messagebox.showinfo("Isi Entry", f"Anda mengetik: {teks}")
        else:
            messagebox.showwarning("Peringatan", "Kolom input masih kosong!")

    # c. Fungsi mengosongkan Entry
    def hapus_entry(self):
        self.entry.delete(0, tk.END)
        self.entry.focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUIDasar(root)
    root.mainloop()
