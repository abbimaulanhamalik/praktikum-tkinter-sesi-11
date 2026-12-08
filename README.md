# Praktikum Sesi 11 — Advanced Widgets dan Event Handling (Python Tkinter)

Aplikasi GUI **Pendaftaran Kegiatan Mahasiswa** yang dibangun menggunakan pustaka standar Python (`tkinter` dan `tkinter.ttk`) untuk memenuhi tugas Praktikum Pemrograman Berorientasi Objek (PBO) Sesi 11.

> **Identitas Mahasiswa** *(lengkapi sesuai data Anda)*:
> - **Nama**: `[Nama Lengkap]`
> - **NIM**: `[NIM]`
> - **Kelas**: `[Kelas]`
> - **Tanggal**: `[Tanggal Pengerjaan]`

---

## 🎯 Tujuan Praktikum

Membangun aplikasi desktop GUI menggunakan Python Tkinter dengan memanfaatkan berbagai widget lanjutan, event handling, validasi input, menu bar, serta dialog dan jendela tambahan (`messagebox` dan `Toplevel`).

---

## ✨ Fitur Aplikasi

### Tugas Utama
- **Input Nama Lengkap** menggunakan `ttk.Entry`.
- **Pemilihan Program Studi** menggunakan `ttk.Combobox` (`state="readonly"`).
- **Pemilihan Jenis Kelamin** menggunakan `ttk.Radiobutton` (*Laki-laki* / *Perempuan*).
- **Pemilihan Kegiatan Mahasiswa** menggunakan `ttk.Checkbutton` (dapat memilih lebih dari satu kegiatan).
- **Input Alasan Mengikuti Kegiatan** menggunakan `tk.Text` yang dilengkapi `ttk.Scrollbar`.
- **Tombol Aksi** `Submit` dan `Reset`.
- **Area Informasi Ringkasan** untuk menampilkan data pendaftaran hasil submit secara rapi.
- **Notifikasi Dialog** menggunakan `tkinter.messagebox` (validasi error/peringatan, konfirmasi submit, reset, dan keluar).
- **Menu Bar `File`** dengan opsi `Reset Formulir` dan `Keluar / Exit`.
- **Jendela `About`** menggunakan `tk.Toplevel`.

### Tugas Pengembangan
- **`Listbox` Pilihan Kegiatan** yang tersinkronisasi dua arah secara real-time dengan `Checkbutton` serta menampilkan jumlah kegiatan yang dipilih.
- **Validasi Input**: nama lengkap tidak boleh kosong dan minimal satu kegiatan harus dipilih sebelum pendaftaran diproses.
- **Menu `Bantuan`** yang membuka jendela `About` (`Toplevel`).
- **Event Keyboard**:
  - `Enter`: menjalankan `Submit` (ketika fokus berada di luar kolom `Text` Alasan dan tombol `Reset`).
  - `Ctrl + Enter`: menjalankan `Submit` saat mengetik di dalam kolom `Text` Alasan.
  - `Ctrl + R`: mereset seluruh formulir.
  - `F1`: membuka jendela `About`.
  - `Ctrl + Q`: keluar dari aplikasi.
  - `Esc`: menutup jendela `About`.
- **Tata Letak Ergonomis** menggunakan `Frame`, `Labelframe`, `pack`, dan `grid` dengan palet warna modern yang bersih dan responsif.

---

## 📁 Struktur Berkas

```text
praktikum-tkinter-sesi-11/
├── main.py         # Kode utama aplikasi Tkinter
├── README.md       # Dokumentasi praktikum
└── screenshot.png  # (Tambahkan hasil tangkapan layar aplikasi di sini)
```

---

## 🚀 Cara Menjalankan Aplikasi

Pastikan Python 3 sudah terpasang (library `tkinter` sudah termasuk pada instalasi standar Python di Windows).

### Menggunakan Virtual Environment Workspace (`.venv`)
Dari root folder workspace `PBO-semester-3`:

```powershell
.\.venv\Scripts\python.exe .\praktikum-tkinter-sesi-11\main.py
```

### Atau langsung dari dalam folder `praktikum-tkinter-sesi-11`

```powershell
cd praktikum-tkinter-sesi-11
python main.py
```

---

## 📸 Screenshot Aplikasi

*(Setelah menjalankan aplikasi, ambil screenshot tampilan utama dan jendela About, simpan sebagai `screenshot.png` di dalam folder ini, lalu tampilkan di sini jika diperlukan.)*
