# Sorot S1

Landing page 3D untuk Sorot, merek kamera analog fiktif. Semua adegan dirender di Blender, lalu diputar mengikuti guliran halaman.

**[Buka demo langsung](https://zyhni.github.io/sorot-s1/)**

[![Film pembuka Sorot S1](pratinjau/film.gif)](https://zyhni.github.io/sorot-s1/)

| | |
|---|---|
| ![Halaman pembuka](pratinjau/hero.jpg) | ![Lensa terurai](pratinjau/lensa.jpg) |
| ![Model 3D interaktif](pratinjau/putar.jpg) | ![Demo fokus rangefinder](pratinjau/fokus.jpg) |

## Isi halaman

- **Film yang mengikuti guliran.** Kain tersingkap dengan simulasi fisika, kamera berputar, lalu lensanya terurai. Ada 263 gambar.
- **Model 3D interaktif.** Bisa diputar, dan lensanya bisa diurai dengan penggeser (three.js).
- **Demo fokus rangefinder.** Geser cincin fokus sampai dua gambar menyatu.
- **Logo yang bergerak.** Cincin lensa terbelah membentuk huruf S, lalu menyatu menjadi O saat film selesai dimuat.
- **Tampilan HP dan mode tanpa gerak** untuk pengunjung yang mengaktifkan `prefers-reduced-motion`.

## Menjalankan

Tidak ada proses build. Jalankan server statis dari folder ini, lalu buka `http://localhost:8000`.

```sh
python3 -m http.server 8000
```

Membuka `index.html` langsung dari folder tidak akan berfungsi, karena browser memblokir pemuatan film dan modelnya.

## Cara film diputar

Gambar WebP dikemas dalam 11 berkas JSON di `film/`. Berkas pertama berisi tiap gambar ke-6, supaya film bisa digulir sebelum semuanya selesai diunduh. Pemutar hanya membongkar gambar di sekitar posisi guliran, di luar thread utama, dan mengunci ke gambar tajam saat guliran berhenti.

## Struktur

| Folder | Isi |
|---|---|
| `index.html` | Halaman, gaya, dan pemutar film |
| `film/`, `tajam/` | Gambar film dan gambar beresolusi lebih tinggi untuk titik berhenti |
| `foto/` | Foto produk dan foto suasana |
| `model/` | Model 3D untuk three.js |
| `vendor/` | three.js dan huruf Archivo |
| `blender/` | Skrip Python untuk Blender 5.3 (`bpy`). Disimpan sebagai catatan proses: jalur foldernya mengikuti folder kerja asli, dan aset mentahnya tidak disertakan |

## Kredit

- Model kamera, tekstur, dan foto suasana: [Poly Haven](https://polyhaven.com), CC0. Merek pada model diganti dengan merek fiktif.
- [three.js](https://threejs.org), lisensi MIT.
- Huruf [Archivo](https://fonts.google.com/specimen/Archivo), SIL Open Font License.

Sorot adalah merek konsep. Harga, spesifikasi, dan formulir daftar tunggunya hanya contoh.
