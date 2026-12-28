# anova-python-loop-vs-numpy
# UAS Statistik - Kelompok 7 (Topik 03)

Perbandingan waktu komputasi For-Loop, List Comprehension, dan NumPy
menggunakan One-Way ANOVA (α = 0,05).
Data mentah berasal dari dosen dan tidak diukur ulang.

## Anggota
| Nama | NIM | Tugas |
|---|---|---|
| Muhammad Rajiv | 12550112078 | Menyiapkan skrip uji |
| Alinda Zahra | 12550121875 | Statistik deskriptif dan grafik |
| Adelia Ningsih | 12550122171 | Menjalankan uji dan interpretasi |

## Isi folder
- `anggota-1`: skrip pengujian
- `anggota-2`: grafik dan data bersih
- `anggota-3`: skrip, hasil uji, dan kurva

## Cara menjalankan
```
pip install pandas scipy openpyxl matplotlib
cd anggota-3
python uji_anova.py
python kurva.py
cd ../anggota-2
python grafik_anggota2.py
```

## Hasil utama
F(2, 87) = 7711,163; F kritis = 3,101; p < 0,001, sehingga H0 ditolak.
