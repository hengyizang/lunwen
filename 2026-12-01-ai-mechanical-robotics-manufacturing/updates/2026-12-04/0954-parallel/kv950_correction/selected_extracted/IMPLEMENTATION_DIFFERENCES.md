# Implementasi R dan hasil Python pada draf JEST

**Jangan mengutip grafik ilustrasi yang dibuat secara generatif sebagai hasil eksperimen.** Paket ini menghasilkan grafik langsung dari sembilan CSV RAW yang tercantum dalam manifest SHA-256.

## Angka patokan dari draf JEST terdahulu (diperoleh dengan Python)

| Protocol | Model | MAE thrust (gf) | MAE power (W) |
|---|---|---:|---:|
| 27 held-out interior PWM points | GPR | 20.06 | 5.04 |
| 27 held-out interior PWM points | PCHIP | 25.43 | 6.33 |
| 27 held-out interior PWM points | Ridge | 50.27 | 10.03 |
| 27 held-out interior PWM points | ExtraTrees | 55.47 | 12.27 |
| 27 held-out interior PWM points | Sugeno | 149.93 | 21.67 |
| 45 held-out propeller points | GPR | 62.36 | 17.78 |
| 45 held-out propeller points | ExtraTrees | 65.06 | 13.49 |
| 45 held-out propeller points | Ridge | 77.87 | 19.36 |
| 45 held-out propeller points | Sugeno | 162.67 | 27.92 |

Sumber: draf artikel yang telah disusun sebelumnya, **bukan output validasi R di dalam paket ini**. Nilai disediakan sebagai pembanding metodologis, dan tidak pernah dipakai untuk menggambar grafik.

## Mengapa angka R dapat berbeda

1. **Ringkasan RAW**: Skrip mengikuti definisi pada naskah terakhir: median dari bagian akhir setiap tahap sebesar `min(5 detik, 30% durasi tahap teramati)`. Jika model Python sebelumnya memakai definisi jendela yang berbeda, 45 titik masukannya dapat berubah.
2. **ExtraTrees**: Implementasi `ranger(splitrule="extratrees")` tidak identik dengan `sklearn.ensemble.ExtraTreesRegressor`, walaupun parameter jumlah pohon dan ukuran daun minimum serupa.
3. **GPR**: Implementasi R memakai kernel Matérn-3/2 dengan panjang skala tetap 2, varians sinyal 1 dan derau varians 0.04 pada target yang distandardisasi. Hasil berbeda apabila implementasi Python sebelumnya mengoptimasi hiperparameter atau menggunakan penetapan bobot skala berbeda.
4. **PCHIP**: Implementasi R menggunakan kemiringan kubik Hermite yang mempertahankan bentuk, berdasarkan turunan interior berbobot harmonik. Tidak ada ekstrapolasi di luar rentang PWM pelatihan.
5. **Ridge/Sugeno**: Konsekuen fuzzy dan penalti ridge dinyatakan eksplisit. Pilihan penskalaan, lebar Gaussian, fitur interaksi, dan penalti tidak boleh diubah setelah mengevaluasi test fold tanpa validasi bersarang.
6. **Validasi**: Pemisahan berdasarkan kondisi steady-state, bukan baris sensor individu. Nilai pengujian *out-of-fold* dipakai hanya untuk metrik pengujian.

## Untuk naskah final

- Laporkan angka yang benar-benar dihasilkan oleh kode dan data yang diunggah sebagai suplemen.
- Bila ingin **reproduksi identik** dengan angka Python yang sudah berada dalam naskah, lampirkan pula kode Python asal dan lingkungan paket yang dipakai, atau jalankan kedua pipeline dan jelaskan perbedaannya.
- Jangan menyatakan bahwa `LOPO` membuktikan generalisasi ke motor lain: semua sembilan propeler diuji pada motor KV950 yang sama.
- Jangan menyatakan keberhasilan optimasi thrust atau penghematan energi yang belum diverifikasi dalam run eksperimen baru.
- Label perintah kontrol selalu `PWM (µs)` (bukan persentase).
- Rasio `gf/W` adalah indikator gaya dorong statis per daya masukan, **bukan** efisiensi propulsif in-flight.
