import tkinter as tk
from tkinter import messagebox
import time

# Fungsi untuk menampilkan pesan cuaca
def check_weather():
    location = entry.get()
    
    # Loading beberapa detik
    loading_label.config(text="Mencari lokasi...")
    root.update()
    time.sleep(2)
    
    # Tampilkan pesan
    messagebox.showinfo("Cuaca", "Ga tau njir, tinggal liat keluar.")
    loading_label.config(text="")

root = tk.Tk()
root.title("Weather Checker")
root.geometry("400x300")  # Lebar 400 piksel dan tinggi 300 piksel

# Label dan entry
label = tk.Label(root, text="Masukkan lokasimu:")
label.pack(pady=30)
entry = tk.Entry(root)
entry.pack(pady=20)

# Tombol untuk cek cuaca
check_button = tk.Button(root, text="Cek cuaca", command=check_weather)
check_button.pack(pady=30)

# Label untuk loading
loading_label = tk.Label(root, text="")
loading_label.pack(pady=30)
root.mainloop()