# 🧑‍💻 Student Performance Tracker (CLI)

Aplikasi berbasis **Python (OOP + Modularisasi)** untuk mengelola **data mahasiswa, kehadiran, dan nilai**, serta menghasilkan laporan otomatis dalam format **Markdown**.

Proyek ini merupakan implementasi konsep **Object-Oriented Programming (OOP)** dan **Modularisasi Paket Python** untuk tugas **Pemrograman Python (minggu ke-9 dan 10)**.

---

## 📘 Deskripsi

`Student Performance Tracker` adalah aplikasi **Command-Line Interface (CLI)** yang memudahkan dosen atau asisten dalam:
- Mengelola data mahasiswa (NIM, nama, kehadiran, nilai)
- Menghitung nilai akhir dengan bobot otomatis
- Memberikan predikat (A–E)
- Menyimpan data ke file CSV
- Menghasilkan laporan Markdown (`out/report.md`)

Sistem dibangun dengan pendekatan **berorientasi objek (OOP)** dan dipecah menjadi modul-modul terpisah.

---

## 🎯 Tujuan Pembelajaran

1. Menerapkan konsep **OOP**: kelas, objek, dan enkapsulasi.  
2. Menggunakan **property decorator** untuk validasi nilai.  
3. Mengorganisasi kode dengan **struktur modular (paket)**.  
4. Menerapkan **pengelolaan file CSV** untuk penyimpanan data.  
5. Menghasilkan laporan teks otomatis dengan format Markdown.  
6. Menulis dokumentasi dasar proyek Python.

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|-------|------------|
| 🧑‍🎓 **Data Mahasiswa** | Menambah mahasiswa baru lengkap dengan kehadiran. |
| 📈 **Ubah Presensi** | Mengubah persentase kehadiran (auto-save ke `attendance.csv`). |
| 🧮 **Ubah Nilai** | Memasukkan atau memperbarui nilai Quiz, Tugas, UTS, dan UAS (auto-save ke `grades.csv`). |
| 📊 **Rekap Nilai** | Menampilkan hasil rekap di terminal dengan nilai akhir dan predikat. |
| 📝 **Laporan Markdown** | Menghasilkan laporan otomatis ke `out/report.md`. |
| 💾 **Auto Save CSV** | Semua perubahan langsung disimpan ke file CSV. |

---

## 📁 Struktur Folder

```
student_performance_tracker/
├─ app.py
├─ tracker/
│ ├─ init.py
│ ├─ rekap_kelas.py
│ ├─ mahasiswa.py
│ ├─ penilaian.py
│ └─ report.py
│
├─ data/
│ ├─ attendance.csv
│ └─ grades.csv
│
├─ out/
│ └─ report.md
│
└─ README.md

```

---

## 🧩 Konsep Pemrograman

### 🔹 1. Kelas `Mahasiswa`
- Atribut: `nim`, `nama`, `_hadir_persen`
- Properti: `hadir_persen` (validasi 0–100)
- Method: `info()` untuk menampilkan profil singkat mahasiswa

### 🔹 2. Kelas `Penilaian`
- Atribut: `quiz`, `tugas`, `uts`, `uas`
- Method: `nilai_akhir()` menghitung nilai berbobot  
  > Bobot umum: Quiz 10%, Tugas 20%, UTS 30%, UAS 40%

### 🔹 3. Kelas `RekapKelas`
- Menyimpan semua data mahasiswa (dictionary)
- Method:
  - `tambah_mahasiswa(nim, nama, hadir)`
  - `set_hadir(nim, persen)`
  - `set_penilaian(nim, quiz, tugas, uts, uas)`
  - `rekap()` → hasil list untuk laporan
  - `predikat(nilai)` → konversi nilai ke huruf A–E

### 🔹 4. Modul `report.py`
- Fungsi:
  - `build_markdown_report(records)` → membangun tabel Markdown  
  - `save_text(path, content)` → menyimpan laporan ke file `report.md`

---

## 📂 Format File CSV


### 🗂️ `data/attendance.csv`
| Kolom | Deskripsi |
|--------|------------|
| nim | Nomor Induk Mahasiswa |
| nama | Nama mahasiswa |
| hadir_persen | Persentase kehadiran (0–100) |

**Contoh:**
```csv
nim,nama,hadir_persen
230101001,Ana,85
230101002,Bimo,75
230101003,Cici,
```
### 🗂️ `data/grades.csv`

| Kolom | Deskripsi                   |
| ----- | --------------------------- |
| nim   | Nomor Induk Mahasiswa       |
| quiz  | Nilai kuis                  |
| tugas | Nilai tugas                 |
| uts   | Nilai ujian tengah semester |
| uas   | Nilai ujian akhir semester  |

**Contoh:**
```csv
nim,quiz,tugas,uts,uas
230101001,85,90,88,92
230101002,70,65,60,58
230101003,95,96,93,94
```
## Cara Menjalankan Program

1. Pastikan Python 3 sudah terinstall.
2. Masuk ke folder proyek:
   ```bash
   cd student_performance_tracker
   ```
3. Jalankan program:
   ```bash
   python app.py
   ```
4. Pilih menu di terminal:
   ```
   1) Muat data dari CSV
   2) Tambah mahasiswa
   3) Ubah presensi
   4) Ubah nilai
   5) Lihat rekap
   6) Simpan laporan Markdown
   7) Keluar
   ```

---
### `🖥️ 3. Contoh Output di Terminal`
```
=== Student Performance Tracker ===
1) Muat data dari CSV
2) Tambah mahasiswa (auto-simpan)
3) Ubah presensi (auto-simpan)
4) Ubah nilai (auto-simpan)
5) Lihat rekap
6) Simpan laporan Markdown
7) Keluar
----------------------------------------
Pilih (1-7): 1
📄 Membaca attendance.csv ...
📄 Membaca grades.csv ...
✅ Data dimuat dari CSV.
----------------------------------------
Pilih (1-7): 5
| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |
|------|------|------------|--------------|-----------|
| 230101001 | Ana  | 85.0 | 89.05 | A |
| 230101002 | Bimo | 75.0 | 62.05 | C |
| 230101003 | Cici | 100.0 | 94.40 | A |
| 230101004 | Dio  | 60.0 | 79.55 | B |
----------------------------------------
Pilih (1-7): 6
💾 Laporan disimpan ke out/report.md
----------------------------------------
Pilih (1-7): 7
👋 Selesai. Sampai jumpa!
```
### `📝 4. Contoh Laporan Markdown (out/report.md)`
# 📊 Rekap Nilai Mahasiswa
```

| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |
|------|------|------------|--------------|-----------|
| 230101001 | Ana  | 85.0 | 89.05 | A |
| 230101002 | Bimo | 75.0 | 62.05 | C |
| 230101003 | Cici | 100.0 | 94.40 | A |
| 230101004 | Dio  | 60.0 | 79.55 | B |

---

🕓 *Generated automatically by* `Student Performance Tracker`
```
### `💾 5. Lokasi File Penting`
```
| Folder / File         | Keterangan                                        |
| --------------------- | ------------------------------------------------- |
| `data/attendance.csv` | Data presensi mahasiswa                           |
| `data/grades.csv`     | Data nilai mahasiswa                              |
| `out/report.md`       | Laporan rekap nilai dalam format Markdown         |
| `app.py`              | File utama program (CLI)                          |
| `tracker/`            | Paket modul OOP (Mahasiswa, Nilai, Rekap, Report) |

```
### `🧩 6. Catatan Tambahan`
---
- Program ini menyimpan perubahan secara otomatis (auto-save) ke file CSV.
- Pastikan folder data/ dan out/ sudah ada sebelum menjalankan program.
- Jika file belum ada, program akan membuatnya otomatis.
- Dapat dijalankan di Windows, macOS, atau Linux menggunakan Python 3.
---
### `🧩🧠 7. Tips Penggunaan`
```
| Kebutuhan                  | Aksi yang dilakukan |
| -------------------------- | ------------------- |
| Menambah mahasiswa baru    | Pilih menu `2`      |
| Mengubah presensi          | Pilih menu `3`      |
| Mengubah nilai             | Pilih menu `4`      |
| Melihat rekap kelas        | Pilih menu `5`      |
| Menyimpan laporan Markdown | Pilih menu `6`      |

```
## 👨‍💻 Pengembang

**DESTA ADITYA**  
Program Studi Teknik Informatika  
Universitas Duta Bangsa  

📚 *Minggu 9–10 — Pemrograman Python*  
📦 Proyek: *Student Performance Tracker*  

> “Mulailah dengan kelas dan objek, akhiri dengan paket yang hidup.”  
> — *Motto Proyek 2: From Objects to Packages*

---

## 🏁 Penutup

Proyek **Student Performance Tracker** ini dirancang sebagai implementasi nyata konsep **OOP (Object-Oriented Programming)** dan **modularisasi Python**.  
Aplikasi ini membantu mahasiswa memahami bagaimana struktur kelas, properti, dan modularisasi dapat diterapkan dalam program yang lebih kompleks.

💡 *Setiap mahasiswa dapat memodifikasi proyek ini untuk menambahkan fitur lain seperti ekspor PDF, integrasi GUI, atau dashboard web.*

---

### ❤️ Terima Kasih

Terima kasih telah membaca dokumentasi ini.  
Semoga proyek ini dapat menjadi inspirasi untuk pengembangan sistem berbasis Python yang lebih baik.

> Made with ☕ & 🐍 Python  
> by **DESTA ADITYA**









