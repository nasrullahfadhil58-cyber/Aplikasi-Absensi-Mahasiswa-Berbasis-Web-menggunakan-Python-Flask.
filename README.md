# SiHadir Web — Aplikasi Absensi Mahasiswa

Versi web dari aplikasi SiHadir. Aplikasi dibuka melalui browser dan dibuat menggunakan Python Flask, SQLite, HTML, dan CSS.

## Fitur
- Dashboard ringkasan mahasiswa dan kehadiran hari ini.
- Tambah dan hapus data mahasiswa.
- Catat kehadiran dengan status Hadir, Izin, Sakit, atau Alpa.
- Mencegah catatan absensi ganda untuk mahasiswa dan tanggal yang sama.
- Rekap absensi dengan filter tanggal.
- GitHub Actions untuk menjalankan pengujian otomatis.

## Cara menjalankan di Windows
1. Pastikan Python sudah terpasang.
2. Ekstrak folder proyek.
3. Buka folder `SiHadir-Web` di VS Code.
4. Buka Terminal, lalu jalankan:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

5. Buka browser dan kunjungi `http://127.0.0.1:5000`.

Database SQLite `sihadir_web.db` dibuat otomatis saat aplikasi pertama dijalankan.

## Catatan
Ini adalah aplikasi web lokal untuk demonstrasi dan tugas kuliah. Agar dapat diakses orang lain melalui internet, aplikasi perlu di-deploy ke layanan hosting dan dikonfigurasi lebih lanjut.
