# Daspro-Kelompok1-WarkopWalikota


# Warkop Walikota — Sistem Kasir Terminal

Program kasir berbasis terminal untuk **Warkop Walikota** yang dibuat sebagai tugas akhir Mata Kuliah Dasar Pemrograman oleh **Kelompok 1**. Program membantu kasir mencatat pesanan pelanggan, memeriksa ketersediaan stok, menghitung diskon dan biaya layanan, memvalidasi voucher, mencetak struk, serta merekap transaksi dari file laporan.

## Anggota Kelompok dan Pembagian Tugas

| No. | Nama Anggota | NIM | Tugas |
|---|---|---|---|
| 1 | Fadel Mohamad N Hali (Ketua Kelompok) | 246250057 | Menampilkan daftar menu, menerima pesanan, memvalidasi input, dan memperbarui stok secara real-time. |
| 2 | Moh Alriziq | 266250081 | Menghitung diskon belanja dan biaya layanan berdasarkan aturan kelompok. |
| 3 | Zahra Amalia Rossah | 266250087 | Memvalidasi kode voucher berdasarkan ketentuan format string. |
| 4 | Nur Laily Ramadhani | 266250066 | Membuat dan mencetak struk, menyimpan laporan transaksi ke file, serta merekap pendapatan. |

## Deskripsi Program

**Warkop Walikota** adalah aplikasi kasir sederhana yang dijalankan melalui terminal atau command line. Kasir dapat melayani beberapa pelanggan secara berurutan dalam satu sesi program. Untuk setiap pelanggan, kasir memasukkan nama, memilih menu berdasarkan kode, menentukan jumlah porsi, lalu mengonfirmasi pesanan.

Setelah pesanan selesai, program menghitung subtotal, diskon, biaya layanan, dan potongan voucher (jika digunakan). Rincian pembayaran ditampilkan sebagai struk dan ditambahkan ke file `laporan_warkop_walikota.txt`. Saat kasir ditutup, program membaca file tersebut dan menampilkan jumlah transaksi serta total pendapatan yang tercatat.

### Menu yang Tersedia

| Kode | Nama Menu | Kategori | Harga | Stok Awal |
|---|---|---|---:|---:|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp10.000 | 12 |

### Aturan Diskon, Biaya Layanan, dan Voucher

- **Diskon belanja:** potongan 10% diberikan jika subtotal belanja **lebih dari Rp50.000**.
- **Biaya layanan:** sebesar Rp2.000. Biaya ini menjadi gratis apabila pelanggan memesan **lebih dari 2 gelas Kopi Susu Gula Aren**.
- **Voucher:** voucher yang valid memberikan potongan Rp5.000. Ketentuannya:
  1. Kode voucher harus terdiri dari tepat 8 karakter.
  2. Tiga karakter pertama kode harus sama dengan tiga huruf pertama nama pelanggan. Pemeriksaan tidak membedakan huruf besar dan kecil serta mengabaikan spasi di awal atau akhir.
  3. Dua karakter terakhir harus berupa angka dan jumlah kedua angka tersebut harus sama dengan 5.
  4. Tiga karakter di bagian tengah tidak memiliki pemeriksaan khusus dalam program.
- **Total pembayaran:** subtotal dikurangi diskon, ditambah biaya layanan, lalu dikurangi potongan voucher. Total pembayaran tidak akan ditampilkan sebagai angka negatif.

## Panduan Penggunaan

### 1. Persiapan

1. Pastikan Python 3 telah terpasang di komputer.
2. Simpan file program `TugasAkhir_Kelompok1_WarkopWalikota.py` pada sebuah folder.
3. Buka terminal atau command prompt, lalu pindah ke folder tempat file program disimpan.

### 2. Menjalankan Program

Jalankan perintah berikut:

```bash
python TugasAkhir_Kelompok1_WarkopWalikota.py
```

Pada beberapa komputer, perintah Python 3 menggunakan `python3`:

```bash
python3 TugasAkhir_Kelompok1_WarkopWalikota.py
```

### 3. Melayani Pelanggan

1. Pada **MENU UTAMA**, masukkan `1` untuk memilih **Layani Pelanggan Baru**.
2. Masukkan nama pelanggan. Jika nama dikosongkan, program menggunakan nama `Pelanggan`.
3. Perhatikan daftar menu yang ditampilkan, kemudian masukkan kode menu yang ingin dipesan (`1` sampai `4`).
4. Masukkan jumlah porsi dalam bentuk angka positif. Jumlah pesanan tidak boleh melebihi stok yang tersedia.
5. Periksa ringkasan pesanan, lalu masukkan `y` untuk mengonfirmasi atau jawaban lain untuk membatalkannya.
6. Ketika ditanya **Tambah pesanan lain?**, masukkan `y` untuk menambahkan menu lain atau `n` untuk menyelesaikan pesanan.
7. Setelah selesai memilih menu, masukkan kode voucher jika memilikinya. Tekan Enter tanpa mengisi kode jika tidak menggunakan voucher.
8. Program akan menghitung pembayaran, menampilkan struk, dan menyimpan struk ke file laporan.

**Catatan input:** masukkan `0` pada permintaan kode menu untuk mengakhiri pemilihan menu. Jika belum ada pesanan, program akan menanyakan apakah ingin mulai memesan atau tidak.

### 4. Menutup Kasir

1. Kembali ke **MENU UTAMA**.
2. Masukkan `2` untuk memilih **Tutup Kasir**.
3. Program menampilkan jumlah transaksi dan total pendapatan berdasarkan data transaksi yang terbaca dari file laporan, kemudian mengakhiri sesi kasir.

## File yang Digunakan

| Nama File | Keterangan |
|---|---|
| `TugasAkhir_Kelompok1_WarkopWalikota.py` | File utama program kasir. |
| `laporan_warkop_walikota.txt` | File penyimpanan struk transaksi dan sumber data rekap pendapatan. Dibuat otomatis jika belum tersedia. |

## Catatan Penting

- Stok menu diperbarui selama program berjalan, tetapi nilai stok awal dimuat kembali ketika program dijalankan ulang. Perubahan stok tidak disimpan ke file.
- Struk disimpan menggunakan mode tambah (*append*), sehingga transaksi baru ditambahkan di akhir file dan tidak menimpa isi sebelumnya.
- Rekap saat tutup kasir membaca seluruh isi `laporan_warkop_walikota.txt`. Karena file tidak dikosongkan otomatis, total yang ditampilkan mencakup semua transaksi yang masih tersimpan di file tersebut, bukan hanya transaksi pada sesi program yang sedang berjalan.
- Untuk memulai pencatatan dari file laporan kosong, buat salinan cadangan terlebih dahulu jika data lama masih diperlukan, lalu kosongkan isi `laporan_warkop_walikota.txt` sebelum menjalankan program.

---

**Mata Kuliah:** Dasar Pemrograman  
**Tugas:** Tugas Akhir  
**Kelompok:** 1  
**Nama Program:** Warkop Walikota — Sistem Kasir Terminal
