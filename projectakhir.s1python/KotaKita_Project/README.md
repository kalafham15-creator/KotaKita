# KotaKita – Sistem Pelaporan Masalah Lingkungan Kota

## Identitas

- Nama: [Isi nama]
- Kelas: [Isi kelas]

KotaKita membantu warga mencatat masalah fasilitas umum seperti jalan rusak,
lampu jalan mati, saluran air tersumbat, dan sampah menumpuk. Masalah tersebut
berkaitan dengan SDG 11: Kota dan Permukiman yang Berkelanjutan.

## Fitur

- Menambah laporan dengan ID otomatis dan tanggal pencatatan.
- Melihat, mengubah, dan menghapus laporan.
- Mengubah status laporan: Menunggu, Diproses, atau Selesai.
- Melihat statistik laporan berdasarkan kategori dan status.
- Menyimpan data secara lokal dalam `data.json`, tanpa database eksternal.

## Alur data

```text
Pengguna
   |
   v
main.py (menu dan pilihan tindakan)
   |
   v
logika.py (validasi, CRUD, dan rekap)
   |
   v
db_manager.py (membaca dan menyimpan JSON)
   |
   v
data.json (penyimpanan laporan)
```

## Keputusan desain

1. Memakai list of dictionary agar kumpulan laporan dan field setiap laporan
   mudah dipahami serta diolah dengan materi dasar Python.
2. Memisahkan menu, proses aplikasi, dan penyimpanan ke tiga berkas supaya
   setiap berkas memiliki tanggung jawab yang jelas.
3. Memakai JSON agar data tetap tersimpan setelah aplikasi ditutup tanpa
   memasang database atau library eksternal.

## Struktur file

- `main.py`: menu utama dan penghubung input pengguna ke fungsi aplikasi.
- `logika.py`: proses tambah, lihat, ubah, hapus, ubah status, dan statistik.
- `db_manager.py`: membaca dan menyimpan data JSON serta memvalidasi formatnya.
- `data.json`: file penyimpanan laporan. Awalnya berisi daftar kosong (`[]`).

## Persyaratan

- Python 3
- Visual Studio Code (opsional, untuk mengedit dan menjalankan project)

## Cara menjalankan

1. Buka folder `KotaKita_Project` di Visual Studio Code.
2. Buka terminal di folder tersebut.
3. Jalankan perintah:

   ```bash
   python main.py
   ```

4. Pilih menu dengan memasukkan nomor yang tersedia.

## Tabel uji

| Skenario | Input/kondisi | Hasil uji |
|---|---|---|
| CRUD dan penyimpanan | Tambah, lihat, ubah, lalu hapus laporan | Lulus: perubahan tersimpan; fungsi mengembalikan data yang sesuai. |
| ID bukan angka | Masukkan huruf saat diminta ID | Lulus: pesan validasi tampil dan aplikasi tidak berhenti. |
| ID nol atau negatif | Masukkan `0` atau angka negatif | Lulus: ID ditolak dan data tidak berubah. |
| File JSON belum ada | Jalankan aplikasi tanpa `data.json` | Lulus: file dibuat dan dibaca sebagai daftar kosong. |
| JSON rusak | Isi `data.json` dengan JSON tidak valid | Lulus: kesalahan dilaporkan dan file tidak ditimpa. |
| Rekap status | Gunakan laporan dengan beberapa status | Lulus: jumlah tiap status ditampilkan dan dikembalikan sebagai dictionary. |
| Jalankan aplikasi | Jalankan `python main.py` dari folder proyek | Lulus: menu tampil dan aplikasi dapat keluar normal. |

## Video presentasi

- Tautan: [Isi tautan video presentasi]
- Durasi: 3–5 menit; jelaskan tujuan, alur tiga berkas, demo CRUD, uji
  ketahanan, dan keputusan desain. Rekam layar kode serta wajah sesuai
  instruksi tugas.

Data otomatis disimpan setelah perubahan. Saat `data.json` belum tersedia,
aplikasi akan membuat file baru dengan daftar kosong. Jika isi JSON rusak atau
formatnya tidak sesuai, aplikasi akan menampilkan pesan agar file diperiksa;
data yang tidak valid tidak akan ditimpa secara diam-diam.
