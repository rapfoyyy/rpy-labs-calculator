# rpy-labs-Calculator

rpy-labs-Calculator adalah aplikasi kalkulator desktop berbasis Python dengan antarmuka futuristik. Proyek ini dibuat sebagai sarana belajar dan eksplorasi pengembangan aplikasi desktop menggunakan Python dan Tkinter.

Aplikasi menyediakan kalkulasi aritmatika, beberapa fungsi matematika ilmiah, mode desimal dan pecahan, riwayat perhitungan, dukungan keyboard, serta animasi partikel pada latar belakang.

## Tujuan Proyek

- Membangun aplikasi kalkulator desktop menggunakan Python.
- Mempelajari pembuatan antarmuka grafis dengan Tkinter.
- Mempraktikkan pemrosesan ekspresi matematika menggunakan modul `ast`.
- Menggabungkan fungsi matematika, interaksi pengguna, dan animasi sederhana dalam satu aplikasi.
- Menjadi proyek latihan yang dapat dikembangkan lebih lanjut.

## Fitur

- Operasi dasar: penjumlahan, pengurangan, perkalian, dan pembagian.
- Persentase.
- Fungsi akar kuadrat dan pangkat dua.
- Fungsi trigonometri: sin, cos, dan tan (input sudut dalam derajat).
- Fungsi logaritma basis 10.
- Konstanta matematika pi dan e.
- Mode tampilan desimal dan pecahan.
- Riwayat kalkulasi selama aplikasi berjalan.
- Input melalui tombol aplikasi maupun keyboard.
- Jam digital dan animasi partikel.

## Persyaratan

- Python 3.10 atau lebih baru (disarankan Python 3.12).
- Tkinter.
- Windows, macOS, atau Linux dengan dukungan Tkinter.

Tkinter biasanya sudah disertakan dalam instalasi Python. Tidak ada paket pihak ketiga yang wajib dipasang.

## Instalasi dan Menjalankan

### 1. Pastikan Python terpasang

Periksa versi Python melalui terminal:

```bash
python --version
```

Pada beberapa sistem, gunakan:

```bash
py --version
```

### 2. Unduh proyek

Clone repository:

```bash
git clone https://github.com/USERNAME/NEXUS-Calculator.git
```

Ganti `USERNAME` dengan username GitHub kamu.

Atau unduh repository sebagai ZIP melalui tombol **Code → Download ZIP** di GitHub, lalu ekstrak.

### 3. Masuk ke folder proyek

```bash
cd rpy-labs-Calculator
```

### 4. Jalankan aplikasi

Windows:

```powershell
python kalkulator.py
```

Jika perintah `python` tidak dikenali, coba:

```powershell
py kalkulator.py
```

macOS / Linux:

```bash
python3 kalkulator.py
```

Jendela NEXUS Calculator akan terbuka.

## Cara Menggunakan

- Klik tombol angka dan operator untuk menyusun perhitungan.
- Tekan `=` untuk menghitung.
- `AC` menghapus seluruh ekspresi.
- `DEL` menghapus karakter terakhir.
- `CHANGE MODE` mengganti tampilan antara desimal dan pecahan.
- Pilih item pada riwayat untuk memuat kembali ekspresinya.
- `CLEAR HISTORY` menghapus riwayat.

### Keyboard

- Angka dan operator: ketik langsung dari keyboard.
- `Enter`: menghitung.
- `Backspace`: menghapus karakter terakhir.
- `Esc`: menghapus ekspresi.

### Contoh Ekspresi

| Ekspresi | Hasil |
| --- | ---: |
| `25+50*2` | `125` |
| `200*10/100` | `20` |
| `sqrt(144)` | `12` |
| `sin(30)` | `0.5` |
| `1/3+1/3` | `0.666666666667` atau `2/3` pada mode pecahan |

Catatan: tombol persen mengubah angka terakhir menjadi pembagian 100. Contohnya, `200 × 10%` dihitung sebagai `200 × 10 / 100`.

## Struktur Folder

```text
rpy-labs-Calculator/
├── kalkulator.py
├── README.md
├── LICENSE
└── .gitignore
```

## Teknologi

- **Python** — bahasa pemrograman utama.
- **Tkinter** — antarmuka grafis desktop.
- **AST** — parsing dan evaluasi ekspresi matematika dengan daftar operasi yang diizinkan.
- **Fractions** — konversi hasil ke bentuk pecahan.
- **Math** — fungsi matematika.
- **Random** — variasi posisi partikel animasi.

## Batasan Saat Ini

- Riwayat perhitungan hanya tersimpan selama aplikasi terbuka.
- Mode pecahan mengubah hasil numerik menjadi pecahan pendekatan.
- Fungsi trigonometri menggunakan derajat.
- Grafik fungsi, matriks, dan kalkulasi statistik belum tersedia.

## Pengembangan Selanjutnya

Beberapa ide pengembangan:
- Penyimpanan riwayat secara permanen.
- Tema warna yang dapat dipilih.
- Kalkulator statistik dan matriks.
- Grafik fungsi matematika.
- Konversi satuan.
- Animasi dan transisi antarmuka yang lebih kaya.

## Lisensi

Proyek ini menggunakan lisensi MIT. Lihat file [LICENSE](LICENSE).

---

Dibuat sebagai proyek pembelajaran dan pengembangan aplikasi desktop Python.
