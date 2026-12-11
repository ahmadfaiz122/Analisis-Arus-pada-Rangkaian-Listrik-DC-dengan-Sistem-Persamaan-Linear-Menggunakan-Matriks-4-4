# Dashboard SPL Arus Mesh DC

Aplikasi ini menyelesaikan sistem persamaan linear (SPL) untuk menganalisis arus
pada rangkaian listrik DC dengan empat arus mesh. Aplikasi dibuat menggunakan
Streamlit, NumPy, dan Pandas.

## Fitur

- Menampilkan matriks koefisien, vektor tegangan, dan persamaan linear dalam
  bentuk yang mudah dibaca.
- Menyediakan nilai awal sesuai model pada dashboard.
- Memungkinkan pengguna mengubah koefisien matriks dan tegangan melalui sidebar.
- Menjalankan perhitungan setelah tombol **Hitung solusi SPL** ditekan.
- Menampilkan arus mesh dalam Ampere dan miliampere, grafik arus, serta
  pemeriksaan residual.
- Menjelaskan apakah sistem memiliki solusi tunggal, solusi tidak tunggal,
  atau tidak konsisten.

## Model awal

Dashboard menggunakan persamaan `A x = b` dengan:

```text
Matriks koefisien A (Ω):
 10  -2   0  -1
 -2  12  -3   0
  0  -3  11  -2
 -1   0  -2   9

Vektor tegangan b (V):
12, 0, 6, 3
```

Variabel `x₁`, `x₂`, `x₃`, dan `x₄` menyatakan arus pada empat mesh. Koefisien
matriks merupakan resistansi dalam Ohm (Ω), sedangkan nilai pada `b` merupakan
tegangan dalam Volt (V).

## Persiapan

Pastikan Python 3 sudah terpasang. Dari folder project, buat dan aktifkan
virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Di Windows, aktifkan virtual environment dengan:

```powershell
.venv\Scripts\Activate.ps1
```

Pasang dependensi aplikasi:

```bash
python -m pip install streamlit numpy pandas
```

## Menjalankan aplikasi

Jalankan perintah berikut dari folder yang berisi file dashboard:

```bash
streamlit run dashboard_spl_arus_mesh_dc.py
```

Streamlit akan membuka aplikasi di browser. Jika browser tidak terbuka otomatis,
buka alamat lokal yang ditampilkan di terminal.

## Cara menggunakan

1. Tinjau matriks koefisien dan vektor tegangan yang ditampilkan.
2. Untuk mengganti nilai, aktifkan **Edit nilai matriks dan tegangan** di sidebar,
   lalu masukkan koefisien matriks dan nilai tegangan yang diinginkan.
3. Tekan **Hitung solusi SPL** untuk memulai perhitungan.
4. Baca hasil arus tiap mesh dan tabel verifikasi. Residual yang mendekati nol
   menunjukkan bahwa hasil memenuhi sistem persamaan yang dimasukkan.

Perhitungan solusi numerik menggunakan `numpy.linalg`. Aplikasi ini merupakan
alat bantu komputasi; langkah penyelesaian manual seperti OBE/RREF tetap dapat
dijelaskan secara terpisah dalam laporan.
