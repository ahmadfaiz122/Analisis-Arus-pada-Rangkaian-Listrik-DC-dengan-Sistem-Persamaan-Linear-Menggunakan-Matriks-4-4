# ⚡ Analisis Arus pada Rangkaian Listrik DC dengan Sistem Persamaan Linear Menggunakan Matriks 4×4

Dashboard interaktif untuk menghitung arus pada rangkaian listrik DC dengan memodelkannya sebagai **Sistem Persamaan Linear (SPL)** berukuran **4×4**, lalu menyelesaikannya menggunakan operasi matriks.

🔗 **Demo online:** [dashboard-spl.streamlit.app](https://dashboard-spl.streamlit.app/)

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)

---

## 📖 Deskripsi

Pada rangkaian listrik DC dengan beberapa loop, arus pada tiap cabang dapat ditentukan dengan menerapkan **Hukum Kirchhoff** (KCL dan KVL) dan **Hukum Ohm**. Penerapan hukum-hukum tersebut menghasilkan sistem persamaan linear yang dapat ditulis dalam bentuk matriks:

```
A · x = b
```

| Simbol | Keterangan |
|--------|------------|
| `A` | Matriks koefisien 4×4 (berisi nilai hambatan) |
| `x` | Vektor arus yang dicari (`I₁, I₂, I₃, I₄`) |
| `b` | Vektor konstanta (berisi nilai sumber tegangan) |

Proyek ini menyediakan dashboard agar proses pembentukan matriks dan penyelesaiannya dapat dilihat serta dicoba langsung tanpa perhitungan manual.

## ✨ Fitur

<!-- Sesuaikan daftar fitur berikut dengan isi aplikasi Anda -->
- Input nilai hambatan (R) dan sumber tegangan (V) secara interaktif
- Pembentukan matriks koefisien `A` dan vektor konstanta `b` 4×4
- Penyelesaian SPL untuk mendapatkan arus `I₁` sampai `I₄`
- Tampilan hasil perhitungan dalam bentuk tabel/visualisasi

## 🧮 Dasar Teori

1. **Hukum Ohm:** `V = I · R`
2. **Hukum Kirchhoff I (KCL):** jumlah arus yang masuk ke suatu titik percabangan sama dengan jumlah arus yang keluar.
3. **Hukum Kirchhoff II (KVL):** jumlah aljabar tegangan dalam satu loop tertutup sama dengan nol.
4. **Sistem Persamaan Linear:** persamaan loop disusun menjadi sistem 4 persamaan dengan 4 variabel, lalu diselesaikan dalam bentuk matriks.

### Metode Penyelesaian

<!-- Hapus/sesuaikan metode yang tidak dipakai di kode Anda -->
- Eliminasi Gauss / Gauss-Jordan
- Aturan Cramer (determinan)
- Invers matriks (`x = A⁻¹ · b`)

## 🛠️ Teknologi

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [NumPy](https://numpy.org/) <!-- sesuaikan dengan library yang dipakai -->

## 🚀 Cara Menjalankan Secara Lokal

1. **Clone repository**

   ```bash
   git clone https://github.com/ahmadfaiz122/Analisis-Arus-pada-Rangkaian-Listrik-DC-dengan-Sistem-Persamaan-Linear-Menggunakan-Matriks-4-4.git
   cd Analisis-Arus-pada-Rangkaian-Listrik-DC-dengan-Sistem-Persamaan-Linear-Menggunakan-Matriks-4-4
   ```

2. **(Opsional) Buat virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate         # Windows
   ```

3. **Install dependensi**

   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi**

   ```bash
   streamlit run app.py
   ```

   <!-- Ganti app.py dengan nama file utama aplikasi Anda -->

   Aplikasi akan terbuka di `http://localhost:8501`.

## 📂 Struktur Repository

<!-- Sesuaikan dengan struktur folder sebenarnya -->
```
.
├── app.py              # File utama aplikasi Streamlit
├── requirements.txt    # Daftar dependensi
└── README.md           # Dokumentasi proyek
```

## 💡 Contoh Penggunaan

1. Buka [dashboard-spl.streamlit.app](https://dashboard-spl.streamlit.app/).
2. Masukkan nilai hambatan dan sumber tegangan pada rangkaian.
3. Lihat matriks `A` dan `b` yang terbentuk.
4. Baca hasil arus `I₁` sampai `I₄` pada bagian hasil.

## 👤 Identitas Penyusun

| Nama | NIM |
|--------|------------|
| **Ahmad Faiz Abdillah** | 26032014016 |
| **Mohammad Nauval Fardhani Bonenehu** | 26032014072 |
| **Abigail Theresia Hutabarat** | 26032014041 |

## 📄 Lisensi

<!-- Tambahkan lisensi jika ada, misalnya MIT -->
Proyek ini dibuat untuk keperluan pembelajaran.