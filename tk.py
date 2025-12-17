import tkinter as tk
def tampilkan():
    nama = entry_nama.get()
    label_hasil.config(text=f"Halo, {nama}!")
root = tk.Tk()
root.title("Contoh Sederhana")
root.geometry("300x180")
root.configure(bg="#1E1E1E")   # Warna background window

# Label judul
label_judul = tk.Label(root, text="Masukkan Nama",
                        bg="#1E1E1E", fg="white")
label_judul.grid(row=0, column=0, columnspan=2, pady=10)

# Label "Nama"
label_nama = tk.Label(root, text="Nama:", 
                      bg="#1E1E1E", fg="white")
label_nama.grid(row=1, column=0, padx=10, pady=5, sticky="w")

# Entry untuk input nama
entry_nama = tk.Entry(root, width=20)
entry_nama.grid(row=1, column=1, pady=5)

# Tombol
btn_ok = tk.Button(root, text="Tampilkan", command=tampilkan, 
                   bg="#007BFF", fg="white")
btn_ok.grid(row=2, column=0, columnspan=2, pady=10)

# Label hasil
label_hasil = tk.Label(root, text="", 
                       bg="#1E1E1E", fg="#90EE90")
label_hasil.grid(row=3, column=0, columnspan=2)
root.mainloop()
