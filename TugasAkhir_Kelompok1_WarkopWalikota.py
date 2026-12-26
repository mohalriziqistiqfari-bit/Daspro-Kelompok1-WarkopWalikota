
# ============================================================
# TUGAS AKHIR MATA KULIAH DASAR PEMROGRAMAN
# Program Kasir Terminal "Warkop Walikota" - Kelompok 1
# Nama File: TugasAkhir_Kelompok1_WarkopWalikota.py
#
# Daftar Anggota Kelompok 1:
# 1. Fadel Mohamad N Hali (NIM: 246250057) - Fungsi Menu & Validasi Stok
# 2. Moh Alriziq(NIM: [266250081]) - Fungsi Diskon & Biaya Varian
# 3. Zahra Amalia Rossah(NIM: [266250087]) - Fungsi Validasi String Voucher
# 4. Nur Laily Ramadhani(NIM: [266250066]) - Fungsi Struk & File I/O Laporan
# Digit Terakhir NIM Ketua Kelompok: 5
# ============================================================


# ============================================================
# DATA MENU
# 5 list paralel: indeks yang sama menunjukkan menu yang sama
# ============================================================

# ============================================================
# DATA MENU
# 5 list paralel: indeks yang sama menunjukkan menu yang sama
# ============================================================
kode_menu = ["1", "2", "3", "4"]
nama_menu = [
    "Kopi Susu Gula Aren",
    "Es Teh Tarik",
    "Pisang Epe Cokelat Keju",
    "Jalangkote (isi 3)",
]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]

# ============================================================
# Pembuat: Fadel Mohamad N Hali (NIM: 246250057) - Anggota 1
# Tugas: Menampilkan menu, menerima pesanan, validasi input,
#        dan memperbarui stok secara real-time
# ============================================================
def fadel_proses_pesanan(
    fadel_kode_menu,
    fadel_nama_menu,
    fadel_kategori_menu,
    fadel_harga_menu,
    fadel_stok_menu
): 
    # List paralel sementara untuk menampung keranjang belanja 1 pelanggan
    fadel_nama_pesan = []
    fadel_harga_pesan = []
    fadel_jumlah_pesan = []
    fadel_subtotal_pesan = []

    # Perulangan utama agar pelanggan bisa memesan lebih dari 1 jenis menu
    fadel_lanjut = "y"
    while fadel_lanjut == "y":
        # Menampilkan header tabel menu
        print()
        print("=" * 72)
        print("DAFTAR MENU WARKOP WALIKOTA")
        print("=" * 72)
        print("Kode | Nama Menu                    | Kategori        | Harga    | Stok")
        print("-" * 72)
