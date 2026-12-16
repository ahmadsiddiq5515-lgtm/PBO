import tkinter as tk
from tkinter import messagebox

# b. Gunakan class untuk mengorganisir komponen GUI
class AplikasiKonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (C ke F)")
        self.root.geometry("350x230")

        tk.Label(root, text="Konversi Celsius ke Fahrenheit", font=("Arial", 12, "bold")).pack(pady=10)

        frame_input = tk.Frame(root)
        frame_input.pack(pady=5)

        tk.Label(frame_input, text="Suhu (°C): ", font=("Arial", 10)).pack(side=tk.LEFT)
        self.entry_celsius = tk.Entry(frame_input, width=15, font=("Arial", 10))
        self.entry_celsius.pack(side=tk.LEFT)

        self.btn_konversi = tk.Button(
            root, text="Konversi", width=15, bg="#2196F3", fg="white",
            command=self.konversi
        )
        self.btn_konversi.pack(pady=10)

        self.label_hasil = tk.Label(root, text="Hasil: - °F", font=("Arial", 12, "bold"), fg="#333")
        self.label_hasil.pack(pady=10)

    # a & c. Rumus konversi (C * 9/5) + 32 disertai validasi input
    def konversi(self):
        raw = self.entry_celsius.get().strip()
        try:
            if raw == "":
                raise ValueError("Input suhu tidak boleh kosong!")
            celsius = float(raw)
            fahrenheit = (celsius * 9 / 5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Error Validasi", "Masukkan angka suhu yang valid!")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKonversiSuhu(root)
    root.mainloop()
