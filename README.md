
# SmartChef AI
### Sistem Rekomendasi Resep Masakan Berdasarkan Deteksi Objek Bahan Makanan

## Tentang Proyek

SmartChef AI merupakan aplikasi berbasis web yang dikembangkan untuk memberikan rekomendasi resep masakan berdasarkan bahan makanan yang tersedia.

Sistem ini memanfaatkan teknologi Deep Learning untuk mendeteksi bahan makanan melalui gambar yang diunggah pengguna. Hasil deteksi kemudian diproses menggunakan sistem rekomendasi berbasis pengetahuan untuk menemukan resep yang sesuai.

Proyek ini dikembangkan sebagai bagian dari penelitian tugas akhir Program Studi Ilmu Komputer.

## Fitur Utama

- Deteksi objek bahan makanan melalui gambar.
- Identifikasi bahan makanan menggunakan YOLOv11m.
- Rekomendasi resep berdasarkan bahan makanan yang terdeteksi.
- Pencocokan bahan menggunakan Flexible String Matching.
- Penalaran berbasis aturan menggunakan metode Forward Chaining.
- Penyajian informasi resep masakan.

## Metode yang Digunakan

**1. YOLOv11m**

Digunakan untuk mendeteksi dan mengidentifikasi objek bahan makanan pada gambar.

**2. Forward Chaining**

Digunakan sebagai metode penalaran sistem pakar untuk menghasilkan rekomendasi berdasarkan fakta bahan makanan dan aturan yang tersedia.

**3. Flexible String Matching**

Digunakan untuk membantu proses pencocokan nama bahan makanan hasil deteksi dengan data bahan pada resep.

**4. Knowledge-Based Filtering**

Digunakan dalam proses rekomendasi berdasarkan pengetahuan dan aturan yang telah ditentukan.

## Dataset dan Hasil Penelitian

- Jumlah kategori bahan makanan: 45 kategori.
- Jumlah gambar dataset awal: 9.653 gambar.
- Jumlah gambar setelah augmentasi: 23.469 gambar.
- Model terbaik: YOLOv11m.
- Nilai mAP: 80,06%.
- Jumlah data resep: sekitar 1.050 resep.
- Basis data: SQLite.

## Hasil Pengujian

Berdasarkan hasil pengujian penelitian:

- Pengujian logika rekomendasi menghasilkan tingkat keberhasilan 100%.
- Rata-rata match rate pencocokan bahan mencapai 99,87%.

## Teknologi yang Digunakan

- Python
- YOLOv11m
- PyTorch
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Alur Kerja Sistem

1. Pengguna mengunggah gambar bahan makanan.
2. Sistem mendeteksi objek menggunakan YOLOv11m.
3. Sistem memperoleh daftar bahan makanan yang terdeteksi.
4. Nama bahan diproses menggunakan Flexible String Matching.
5. Sistem melakukan penalaran menggunakan Forward Chaining.
6. Sistem menampilkan rekomendasi resep berdasarkan kecocokan bahan.


## Dokumentasi Aplikasi

### 1. Halaman Utama
![Halaman Utama](screenshots/homepage.png)

### 2. Hasil Deteksi Bahan Makanan
![Hasil Deteksi Bahan Makanan](screenshots/deteksi-bahan.png)

### 3. Hasil Rekomendasi Resep
![Hasil Rekomendasi Resep](screenshots/rekomendasi-resep.png)

### 4. Detail Resep
![Detail Resep](screenshots/detail-resep.png)


## Informasi Pengembang

**Nama:** Jeslina Kondo  
**Program Studi:** Ilmu Komputer  
**Proyek:** Tugas Akhir

