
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
 # Menampilkan seluruh isi list paralel menu dan sisa stok saat ini
        fadel_i = 0
        while fadel_i < len(fadel_kode_menu):
            print(
                fadel_kode_menu[fadel_i].ljust(4), "|",
                fadel_nama_menu[fadel_i].ljust(28), "|",
                fadel_kategori_menu[fadel_i].ljust(15), "|",
                ("Rp " + str(fadel_harga_menu[fadel_i])).ljust(8), "|",
                str(fadel_stok_menu[fadel_i])
            )
            fadel_i = fadel_i + 1
        print("-" * 72)

        # Meminta input kode menu dari kasir
        fadel_kode_input = input("Masukkan kode menu (0 untuk selesai): ").strip()


# Jika kasir mengetik '0', cek apakah sudah ada pesanan atau belum
        if fadel_kode_input == "0":
            if len(fadel_nama_pesan) == 0:
                print("Belum ada pesanan.")
                fadel_lanjut_tanya = input("Ingin memesan? (y/n): ").strip().lower()
                if fadel_lanjut_tanya == "y":
                    fadel_lanjut = "y"
                    continue
                fadel_lanjut = "n"
                break
            fadel_lanjut = "n"
            break

        # Mencari posisi indeks menu di dalam list kode_menu secara manual (tanpa .index())
        fadel_index = -1
        fadel_i = 0
        while fadel_i < len(fadel_kode_menu):
            if fadel_kode_menu[fadel_i] == fadel_kode_input:
                fadel_index = fadel_i
            fadel_i = fadel_i + 1

 # Jika kode tidak ditemukan (-1), ulangi input dari awal
        if fadel_index == -1:
            print("Kode menu tidak valid. Silakan coba lagi.")
            continue

        # Cek apakah stok menu yang dipilih masih tersedia
        if fadel_stok_menu[fadel_index] <= 0:
            print("Stok menu habis. Silakan pilih menu lain.")
            continue

        # Meminta input jumlah porsi dan memvalidasinya tanpa penanganan error khusus
        fadel_jumlah_input = input("Masukkan jumlah porsi: ").strip()
        if fadel_jumlah_input == "":
            print("Input jumlah tidak boleh kosong.")
            continue
        # .isdecimal() memastikan semua karakter adalah angka desimal (mencegah crash saat int())
        if not fadel_jumlah_input.isdecimal():
            print("Input jumlah harus berupa angka.")
            continue

# Konversi string angka ke integer dan cek batas minimum serta ketersediaan stok
        fadel_jumlah = int(fadel_jumlah_input)
        if fadel_jumlah <= 0:
            print("Jumlah porsi harus lebih dari 0.")
            continue
        if fadel_jumlah > fadel_stok_menu[fadel_index]:
            print("Stok tidak mencukupi. Sisa stok:", fadel_stok_menu[fadel_index])
            continue

        # Hitung subtotal item dan tampilkan ringkasan sebelum konfirmasi
        fadel_subtotal_item = fadel_harga_menu[fadel_index] * fadel_jumlah
        print("Pesanan:", fadel_nama_menu[fadel_index], "x",
              fadel_jumlah, "= Rp", fadel_subtotal_item)
        fadel_konfirmasi = input("Konfirmasi tambah pesanan ini? (y/n): ").strip().lower()

 if fadel_konfirmasi == "y":
            # Kurangi stok pada list paralel secara real-time saat dikonfirmasi
            fadel_stok_menu[fadel_index] = fadel_stok_menu[fadel_index] - fadel_jumlah
            # Masukkan detail pesanan ke list keranjang belanja
            fadel_nama_pesan.append(fadel_nama_menu[fadel_index])
            fadel_harga_pesan.append(fadel_harga_menu[fadel_index])
            fadel_jumlah_pesan.append(fadel_jumlah)
            fadel_subtotal_pesan.append(fadel_subtotal_item)
            print("Pesanan berhasil ditambahkan.")
        else:
            print("Pesanan dibatalkan.")

 # Tanya apakah pelanggan masih ingin menambah menu lain
        fadel_tanya_lagi = input("Tambah pesanan lain? (y/n): ").strip().lower()
        if fadel_tanya_lagi == "y":
            fadel_lanjut = "y"
        else:
            fadel_lanjut = "n"

    # Kembalikan seluruh data keranjang pesanan ke program utama
    return fadel_nama_pesan, fadel_harga_pesan, fadel_jumlah_pesan, fadel_subtotal_pesan


# ============================================================
# Pembuat: riziq - Anggota 2
# Tugas: Menghitung diskon khusus & biaya tambahan sesuai aturan Kelompok 1
# ============================================================

def riziq_hitung_diskon_biaya(riziq_subtotal, riziq_jumlah_kopi_susu):
    # Aturan Kelompok 1: Diskon 10% jika subtotal belanja > Rp 50.000
    riziq_diskon = 0
    if riziq_subtotal > 50000:
        # Pembagian bulat // agar hasil tetap int
        riziq_diskon = riziq_subtotal * 10 // 100


    # Aturan Kelompok 1: Biaya layanan Rp 2.000, gratis (Rp 0) jika Kopi Susu > 2 gelas
    riziq_biaya_layanan = 2000
    if riziq_jumlah_kopi_susu > 2:
        riziq_biaya_layanan = 0

    return riziq_diskon, riziq_biaya_layanan



# ============================================================
# Pembuat: cha - Anggota 3
# Tugas: Validasi kode voucher berdasarkan aturan string Kelompok 1
# ============================================================

def cha_cek_voucher(cha_kode_voucher, cha_nama_pelanggan):
    # Ubah voucher dan nama pelanggan ke huruf KAPITAL dan hapus spasi berlebih
    cha_kode_bersih = cha_kode_voucher.strip().upper()
    cha_nama_bersih = cha_nama_pelanggan.strip().upper()

     # Syarat b: Nama pelanggan minimal 3 huruf & 3 karakter pertama voucher wajib sama
    # dengan 3 huruf depan nama pelanggan (KAPITAL) sesuai aturan Kelompok 1
    if len(cha_nama_bersih) < 3:
        return False
        
    # Syarat a: Panjang string kode voucher wajib tepat 8 karakter
    if len(cha_kode_bersih) != 8:
        return False
        
 cha_awalan_nama = cha_nama_bersih[0:3]
    cha_awalan_kode = cha_kode_bersih[0:3]
    if cha_awalan_kode != cha_awalan_nama:
        return False

 # Syarat c: 2 karakter terakhir (indeks 6 dan 7) wajib angka,
    # dan jumlahnya = 5 (digit akhir NIM ketua)
    cha_digit1 = cha_kode_bersih[6]
    cha_digit2 = cha_kode_bersih[7]
    if not cha_digit1.isdigit():
        return False
    if not cha_digit2.isdigit():
        return False

    # Jumlahkan kedua digit terakhir dan pastikan hasilnya sama dengan 5
    cha_jumlah_digit = int(cha_digit1) + int(cha_digit2)
    if cha_jumlah_digit != 5:
        return False

    # Jika lolos semua syarat di atas, kembalikan True
    return True


# ============================================================
# Pembuat: laily - Anggota 4
# Tugas: Mencetak struk, menyimpan laporan (mode 'a'),
#        dan merekap pendapatan (mode 'r')
# ============================================================
def laily_laporan_harian(
    laily_mode,
    laily_nama_pelanggan,
    laily_nama_pesan,
    laily_harga_pesan,
    laily_jumlah_pesan,
    laily_subtotal_pesan,
    laily_subtotal,
    laily_diskon,
    laily_biaya_layanan,
    laily_potongan_voucher,
    laily_total_bayar
):
    laily_nama_file = "laporan_warkop_walikota.txt"


    # MODE 1: Mencetak struk ke terminal & menyimpannya ke file .txt
    if laily_mode == "simpan":
        # Merangkai format teks struk baris demi baris
        laily_garis = "=" * 50
        laily_teks = ""
        laily_teks = laily_teks + laily_garis + "\n"
        laily_teks = laily_teks + "        STRUK WARKOP WALIKOTA\n"
        laily_teks = laily_teks + laily_garis + "\n"
        laily_teks = laily_teks + "Nama Pelanggan : " + laily_nama_pelanggan + "\n"
        laily_teks = laily_teks + "-" * 50 + "\n"
        laily_teks = laily_teks + "Pesanan:\n"

        # Loop untuk menuliskan setiap item yang dibeli pelanggan
        laily_i = 0
        while laily_i < len(laily_nama_pesan):
            laily_baris = str(laily_i + 1) + ". " + laily_nama_pesan[laily_i]
            laily_baris = laily_baris + " x" + str(laily_jumlah_pesan[laily_i])
            laily_baris = laily_baris + " @Rp " + str(laily_harga_pesan[laily_i])
            laily_baris = laily_baris + " = Rp " + str(laily_subtotal_pesan[laily_i]) + "\n"
            laily_teks = laily_teks + laily_baris
            laily_i = laily_i + 1

        # Menambahkan rincian subtotal, diskon, biaya layanan, voucher, dan total bayar
        laily_teks = laily_teks + "-" * 50 + "\n"
        laily_teks = laily_teks + "Subtotal          : Rp " + str(laily_subtotal) + "\n"
        laily_teks = laily_teks + "Diskon (10%)      : Rp " + str(laily_diskon) + "\n"
        laily_teks = laily_teks + "Biaya Layanan     : Rp " + str(laily_biaya_layanan) + "\n"
        laily_teks = laily_teks + "Potongan Voucher  : Rp " + str(laily_potongan_voucher) + "\n"
        laily_teks = laily_teks + "TOTAL BAYAR       : Rp " + str(laily_total_bayar) + "\n"
        laily_teks = laily_teks + laily_garis + "\n"
        laily_teks = laily_teks + "Terima kasih atas kunjungan Anda!\n"
        laily_teks = laily_teks + laily_garis + "\n\n"

        # Cetak struk ke layar terminal
        print()
        print(laily_teks)

        # Buka file dengan mode 'a' (append) agar data baru ditambahkan
        # di bawah tanpa menimpa data lama
        laily_file = open(laily_nama_file, "a")
        laily_file.write(laily_teks)
        laily_file.close()
        print("Struk berhasil disimpan ke", laily_nama_file)

    # MODE 2: Membaca ulang file .txt saat TUTUP KASIR
    # untuk menghitung total pendapatan harian
    elif laily_mode == "tutup":
        # Buka mode 'a' lalu tutup untuk memastikan file ada
        laily_file_buat = open(laily_nama_file, "a")
        laily_file_buat.close()

        # Baca seluruh isi file laporan menggunakan mode 'r' (read)
        laily_file_baca = open(laily_nama_file, "r")
        laily_isi = laily_file_baca.read()
        laily_file_baca.close()

        # Jika file masih kosong, tampilkan pendapatan Rp 0
        if laily_isi.strip() == "":
            print()
            print("=" * 50)
            print("LAPORAN HARIAN WARKOP WALIKOTA")
            print("=" * 50)
            print("Belum ada transaksi hari ini.")
            print("Total Pendapatan Harian: Rp 0")
            print("=" * 50)
            return

        # Pecah isi file per baris, lalu cari baris
        # "TOTAL BAYAR       : Rp " untuk dijumlahkan
        laily_total_pendapatan = 0
        laily_jumlah_transaksi = 0
        laily_baris_list = laily_isi.split("\n")
        laily_i = 0
        while laily_i < len(laily_baris_list):
            laily_baris = laily_baris_list[laily_i]
            laily_penanda = "TOTAL BAYAR       : Rp "
            if laily_baris.startswith(laily_penanda):
                # Ambil angka di belakang teks penanda menggunakan string slicing
                laily_nilai_str = laily_baris[len(laily_penanda):].strip()
                if laily_nilai_str.isdigit():
                    laily_total_pendapatan = laily_total_pendapatan + int(laily_nilai_str)
                    laily_jumlah_transaksi = laily_jumlah_transaksi + 1
            laily_i = laily_i + 1

        # Tampilkan hasil rekap pendapatan harian ke terminal
        print()
        print("=" * 50)
        print("LAPORAN HARIAN WARKOP WALIKOTA")
        print("=" * 50)
        print("Jumlah Transaksi        :", laily_jumlah_transaksi)
        print("Total Pendapatan Harian : Rp", laily_total_pendapatan)
        print("=" * 50)
        print("Detail laporan tersimpan di", laily_nama_file)


# ============================================================
# PROGRAM UTAMA (MAIN LOOP SHIFT HARIAN KASIR)
# ============================================================
# Buat file laporan kosong di awal jika belum ada agar tidak error saat dibaca nanti
file_awal = open("laporan_warkop_walikota.txt", "a")
file_awal.close()

print("=" * 50)
print("   SELAMAT DATANG DI WARKOP WALIKOTA")
print("          Sistem Kasir - Kelompok 1")
print("=" * 50)

# Loop shift harian kasir (berjalan terus sampai memilih menu 2: Tutup Kasir)
jalan = True
while jalan:
    print()
    print("MENU UTAMA:")
    print("1. Layani Pelanggan Baru")
    print("2. Tutup Kasir")
    pilihan_utama = input("Pilih menu (1/2): ").strip()

    if pilihan_utama == "1":
        print()
        print("-" * 50)
        print("LAYANI PELANGGAN BARU")
        print("-" * 50)

        nama_pelanggan = input("Masukkan nama pelanggan: ").strip()
        # Nama default jika kasir langsung menekan Enter
        if nama_pelanggan == "":
            nama_pelanggan = "Pelanggan"

        # Panggil Fungsi 1 (fadel) untuk mencatat pesanan & update stok
        nama_pesan, harga_pesan, jumlah_pesan, subtotal_pesan = fadel_proses_pesanan(
            kode_menu,
            nama_menu,
            kategori_menu,
            harga_menu,
            stok_menu
        )

        # Jika pelanggan batal memesan (keranjang kosong), kembali ke menu utama
        if len(nama_pesan) == 0:
            print("Tidak ada pesanan. Kembali ke menu utama.")
            continue

        # Hitung total belanja awal (subtotal) dan total gelas Kopi Susu Gula Aren
        subtotal = 0
        jumlah_kopi_susu = 0
        i = 0
        while i < len(nama_pesan):
            subtotal = subtotal + subtotal_pesan[i]
            if nama_pesan[i] == "Kopi Susu Gula Aren":
                jumlah_kopi_susu = jumlah_kopi_susu + jumlah_pesan[i]
            i = i + 1

        # Panggil Fungsi 2 (riziq) untuk menghitung diskon khusus & biaya layanan
        diskon, biaya_layanan = riziq_hitung_diskon_biaya(subtotal, jumlah_kopi_susu)

        # Input dan pengecekan voucher promo
        print()
        print("Subtotal sementara: Rp", subtotal)
        kode_voucher = input("Masukkan kode voucher (kosongkan jika tidak ada): ").strip()
        potongan_voucher = 0
        if kode_voucher != "":
            # Panggil Fungsi 3 (cha) untuk validasi string voucher
            voucher_valid = cha_cek_voucher(kode_voucher, nama_pelanggan)
            if voucher_valid:
                potongan_voucher = 5000
                print("Voucher VALID! Potongan Rp 5.000.")
            else:
                potongan_voucher = 0
                print("Voucher TIDAK valid. Potongan Rp 0.")
        else:
            print("Tidak menggunakan voucher.")

        # Hitung total akhir yang harus dibayar pelanggan (pastikan tidak minus)
        total_bayar = subtotal - diskon + biaya_layanan - potongan_voucher
        if total_bayar < 0:
            total_bayar = 0

        # Panggil Fungsi 4 (laily) mode "simpan" untuk cetak struk & simpan ke file
        laily_laporan_harian(
            "simpan",
            nama_pelanggan,
            nama_pesan,
            harga_pesan,
            jumlah_pesan,
            subtotal_pesan,
            subtotal,
            diskon,
            biaya_layanan,
            potongan_voucher,
            total_bayar
        )

    elif pilihan_utama == "2":
        # Panggil Fungsi 4 (laily) mode "tutup" untuk rekap total pendapatan harian
        laily_laporan_harian("tutup", "", [], [], [], [], 0, 0, 0, 0, 0)
        print("Kasir ditutup. Terima kasih!")
        jalan = False  # Hentikan perulangan while utama

    else:
        print("Pilihan tidak valid. Silakan pilih 1 atau 2.")
