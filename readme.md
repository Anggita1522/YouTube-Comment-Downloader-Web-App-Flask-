# YouTube Comment Downloader Web App (Flask)

Aplikasi web sederhana berbasis Python Flask untuk mengunduh komentar dari video YouTube. Sangat cocok digunakan untuk keperluan analisis data, riset pasar, maupun sentiment analysis berbasis komentar YouTube.

## 🔧 Fitur Utama

- Masukkan URL video YouTube dan jumlah komentar yang ingin diambil
- Scraping komentar menggunakan `youtube-comment-downloader`
- Komentar disimpan dalam dua format: `.csv` dan `.xlsx`
- Data komentar mencakup:
  - Username
  - Isi komentar
  - Waktu komentar
  - Jumlah likes
- Tombol download langsung dari browser

## 🖼️ Tampilan Antarmuka

Form input sederhana untuk memasukkan URL dan jumlah komentar, serta daftar komentar yang berhasil diambil.

## 🚀 Cara Menjalankan

1. Download repository ini
2. Extrak dan setelah berhasil di exktrak buka folder di visual studio code
3. Bukan terminal pip install -r requirements.txt
4. Jalankan aplikasi dengan cara ketik python .\app.py
5. kunjungi http://127.0.0.1:5000