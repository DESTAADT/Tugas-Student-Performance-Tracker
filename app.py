"""
app.py
Antarmuka CLI sederhana sesuai contoh interaksi minimal (versi final & auto-save lengkap).
"""

import csv
import os
from tracker import RekapKelas, build_markdown_report, save_text

DATA_DIR = "data"
OUT_DIR = "out"

ATT_FILE = os.path.join(DATA_DIR, "attendance.csv")
GRD_FILE = os.path.join(DATA_DIR, "grades.csv")
OUT_FILE = os.path.join(OUT_DIR, "report.md")


# ===================================
# 🔹 Fungsi Muat Data dari CSV
# ===================================
def load_from_csv(rekap: "RekapKelas"):
    os.makedirs(DATA_DIR, exist_ok=True)

    # === attendance.csv ===
    if os.path.exists(ATT_FILE):
        print("📄 Membaca attendance.csv ...")
        with open(ATT_FILE, newline='', encoding='utf-8') as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    nim = row.get('nim', '').strip()
                    nama = row.get('nama', '').strip()
                    hadir = float(row.get('hadir_persen', 0) or 0)
                    if nim:
                        rekap.tambah_mahasiswa(nim, nama, hadir)
                except Exception as e:
                    print("⚠️ Error memuat attendance:", e)
    else:
        print("❌ File attendance.csv tidak ditemukan di folder data/")

    # === grades.csv ===
    if os.path.exists(GRD_FILE):
        print("📄 Membaca grades.csv ...")
        with open(GRD_FILE, newline='', encoding='utf-8') as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    nim = row.get('nim', '').strip()
                    if not nim:
                        continue
                    if nim not in rekap._data:
                        rekap.tambah_mahasiswa(nim, row.get('nama', 'Unknown'), 0)
                    rekap.set_penilaian(
                        nim,
                        quiz=float(row.get('quiz', 0) or 0),
                        tugas=float(row.get('tugas', 0) or 0),
                        uts=float(row.get('uts', 0) or 0),
                        uas=float(row.get('uas', 0) or 0)
                    )
                except Exception as e:
                    print("⚠️ Error memuat grades:", e)
    else:
        print("❌ File grades.csv tidak ditemukan di folder data/")


# ===================================
# 🔹 Fungsi Simpan Data ke CSV
# ===================================
def save_to_csv(rekap: "RekapKelas"):
    """Simpan presensi ke attendance.csv."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(ATT_FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["nim", "nama", "hadir_persen"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for nim, item in rekap._data.items():
            m = item["mhs"]
            w.writerow({
                "nim": m.nim,
                "nama": m.nama,
                "hadir_persen": m.hadir_persen
            })


def save_grades_to_csv(rekap: "RekapKelas"):
    """Simpan nilai ke grades.csv."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(GRD_FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["nim", "quiz", "tugas", "uts", "uas"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for nim, item in rekap._data.items():
            n = item["nilai"]
            w.writerow({
                "nim": nim,
                "quiz": n.quiz,
                "tugas": n.tugas,
                "uts": n.uts,
                "uas": n.uas
            })


# ===================================
# 🔹 Tampilan Menu
# ===================================
def print_menu():
    print("=== Student Performance Tracker ===")
    print("1) Muat data dari CSV")
    print("2) Tambah mahasiswa (auto-simpan)")
    print("3) Ubah presensi (auto-simpan)")
    print("4) Ubah nilai (auto-simpan)")
    print("5) Lihat rekap")
    print("6) Simpan laporan Markdown")
    print("7) Keluar")


# ===================================
# 🔹 Main Program
# ===================================
def main():
    rk = RekapKelas()
    while True:
        print_menu()
        choice = input("Pilih (1-7): ").strip()

        # 1. Muat data
        if choice == "1":
            load_from_csv(rk)
            print("✅ Data dimuat dari CSV.")

        # 2. Tambah mahasiswa
        elif choice == "2":
            nim = input("NIM: ").strip()
            nama = input("Nama: ").strip()
            hadir = input("Hadir (%) [default 0]: ").strip() or "0"
            try:
                rk.tambah_mahasiswa(nim, nama, float(hadir))
                save_to_csv(rk)
                print("✅ Mahasiswa ditambahkan & disimpan ke attendance.csv.")
            except Exception as e:
                print("❌ Gagal:", e)

        # 3. Ubah presensi
        elif choice == "3":
            nim = input("NIM: ").strip()
            hadir = input("Hadir (%) baru: ").strip()
            try:
                rk.set_hadir(nim, float(hadir))
                save_to_csv(rk)
                print("✅ Presensi diperbarui & disimpan.")
            except Exception as e:
                print("❌ Gagal:", e)

        # 4. Ubah nilai
        elif choice == "4":
            nim = input("NIM: ").strip()
            print("Kosongkan bila tidak ingin mengubah nilai tertentu.")
            quiz = input("Quiz: ").strip()
            tugas = input("Tugas: ").strip()
            uts = input("UTS: ").strip()
            uas = input("UAS: ").strip()
            kwargs = {}
            if quiz != "": kwargs['quiz'] = float(quiz)
            if tugas != "": kwargs['tugas'] = float(tugas)
            if uts != "": kwargs['uts'] = float(uts)
            if uas != "": kwargs['uas'] = float(uas)
            try:
                rk.set_penilaian(nim, **kwargs)
                save_grades_to_csv(rk)
                print("✅ Nilai diperbarui & disimpan ke grades.csv.")
            except Exception as e:
                print("❌ Gagal:", e)

        # 5. Lihat rekap
        elif choice == "5":
            recs = rk.rekap()
            if not recs:
                print("⚠️ Belum ada data.")
            else:
                print("| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |")
                for r in recs:
                    print(f"| {r['nim']} | {r['nama']} | {r['hadir_persen']:.1f} | {r['nilai_akhir']:.2f} | {r['predikat']} |")

        # 6. Simpan laporan
        elif choice == "6":
            os.makedirs(OUT_DIR, exist_ok=True)
            recs = rk.rekap()
            md = build_markdown_report(recs)
            save_text(OUT_FILE, md)
            print("💾 Laporan disimpan ke", OUT_FILE)

        # 7. Keluar
        elif choice == "7":
            print("👋 Selesai. Sampai jumpa!")
            break

        else:
            print("❓ Pilihan tidak dikenali.")
        print("-" * 40)


if __name__ == "__main__":
    main()
