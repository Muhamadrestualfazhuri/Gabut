import tkinter as tk
from tkinter import messagebox

class TicTacToeGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe - Versi Desain Modern (Diperbaiki)")
        self.root.geometry("400x450")  # Ukuran lebih besar
        self.root.configure(bg="#E0F7FA")  # Background biru muda (cyan light)
        
        # Inisialisasi papan (3x3) dengan spasi kosong
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = "X"  # X mulai duluan
        self.game_over = False
        
        # Judul game
        title_label = tk.Label(self.root, text="🎮 TIC TAC TOE 🎮", font=("Arial", 18, "bold"),
                               bg="#E0F7FA", fg="#01579B")  # Warna biru tua
        title_label.pack(pady=10)
        
        # Label untuk menampilkan pemain saat ini
        self.player_label = tk.Label(self.root, text=f"Giliran Pemain {self.current_player}", 
                                     font=("Arial", 14, "bold"), bg="#E0F7FA", fg="#00695C")
        self.player_label.pack(pady=5)
        
        # Frame untuk papan 3x3 dengan border
        self.board_frame = tk.Frame(self.root, bg="#E0F7FA", relief="solid", bd=2)  # Border luar
        self.board_frame.pack(pady=20)
        
        # Buat tombol-tombol untuk papan dengan desain custom (menggunakan tk.Button)
        self.buttons = []
        for row in range(3):
            button_row = []
            for col in range(3):
                # Frame per sel untuk simulasi grid (border internal)
                cell_frame = tk.Frame(self.board_frame, relief="solid", bd=1, bg="white")
                cell_frame.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
                
                # Tombol di dalam frame (tk.Button untuk kontrol penuh)
                btn = tk.Button(cell_frame, text=" ", font=("Arial", 16, "bold"), width=6, height=3,
                                bg="white", fg="black", relief="flat", bd=0,
                                command=lambda r=row, c=col: self.make_move(r, c))
                btn.pack(fill="both", expand=True)  # Pack di dalam cell_frame (tidak ada in_=)
                
                button_row.append(btn)
            self.buttons.append(button_row)
        
        # Atur grid weights agar papan merata
        for i in range(3):
            self.board_frame.grid_rowconfigure(i, weight=1)
            self.board_frame.grid_columnconfigure(i, weight=1)
        
        # Bind event klik manapun di window untuk reset saat game over
        self.root.bind("<Button-1>", self.handle_any_click)
        
        # Bind event untuk tutup window
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def make_move(self, row, col):
        """Handle klik tombol: isi sel dan cek kondisi game"""
        if self.game_over or self.board[row][col] != " ":
            return  # Skip jika game selesai atau sel sudah terisi
        
        # Isi sel dengan simbol pemain saat ini dan ubah warna
        self.board[row][col] = self.current_player
        color = "#4CAF50" if self.current_player == "X" else "#F44336"  # Hijau untuk X, Merah untuk O
        try:
            self.buttons[row][col].configure(text=self.current_player, fg=color, 
                                             font=("Arial", 24, "bold"))  # Font lebih besar
            self.buttons[row][col].configure(state="disabled")  # Nonaktifkan tombol
        except tk.TclError:
            # Fallback jika ada issue konfigurasi (jarang terjadi)
            pass
        
        # Cek kemenangan
        if self.check_winner(self.current_player):
            self.game_over = True
            messagebox.showinfo("🎉 Selamat!", f"Pemain {self.current_player} MENANG!\nKlik manapun untuk main lagi.")
            self.player_label.config(text="Klik manapun untuk main lagi!", fg="#FF9800")  # Warna oranye untuk instruksi
            return
        
        # Cek seri
        if self.is_board_full():
            self.game_over = True
            messagebox.showinfo("🤝 Hasil", "Seri! Tidak ada pemenang.\nKlik manapun untuk main lagi.")
            self.player_label.config(text="Klik manapun untuk main lagi!", fg="#FF9800")
            return
        
        # Ganti pemain
        self.current_player = "O" if self.current_player == "X" else "X"
        self.player_label.config(text=f"Giliran Pemain {self.current_player}", fg="#00695C")
    
    def handle_any_click(self, event):
        """Handle klik manapun di window: reset game jika sedang over"""
        if self.game_over:
            self.reset_game()
    
    def check_winner(self, player):
        """Cek apakah player menang (baris, kolom, diagonal)"""
        # Cek baris
        for row in self.board:
            if all(cell == player for cell in row):
                return True
        # Cek kolom
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True
        # Cek diagonal utama
        if self.board[0][0] == player and self.board[1][1] == player and self.board[2][2] == player:
            return True
        # Cek diagonal sekunder
        if self.board[0][2] == player and self.board[1][1] == player and self.board[2][0] == player:
            return True
        return False
    
    def is_board_full(self):
        """Cek apakah papan penuh (seri)"""
        return all(cell != " " for row in self.board for cell in row)
    
    def reset_game(self):
        """Reset papan dan mulai game baru"""
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.game_over = False
        self.player_label.config(text=f"Giliran Pemain {self.current_player}", fg="#00695C")
        
        # Reset tombol: kembali ke teks kosong, warna default, dan aktif
        for row in self.buttons:
            for btn in row:
                try:
                    btn.configure(text=" ", fg="black", font=("Arial", 16, "bold"),
                                  state="normal", bg="white")
                except tk.TclError:
                    # Fallback jika ada issue
                    pass
    
    def on_closing(self):
        """Handle saat window ditutup"""
        if messagebox.askokcancel("Keluar", "Apakah Anda yakin ingin keluar dari game?"):
            self.root.destroy()
    
    def run(self):
        """Jalankan aplikasi"""
        self.root.mainloop()

# Jalankan game
if __name__ == "__main__":
    game = TicTacToeGUI()
    game.run()
