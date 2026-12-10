# Praktikum Modul 10 — Data Terdistribusi

Repository induk: https://github.com/RafaelSoumokil/prak-dis-dec  
Lokasi pada repository: folder `10/`

Mata kuliah: Sistem Terdistribusi dan Terdesentralisasi  
Modul sumber: `modul-10.pdf` (Universitas Teknologi Digital Indonesia, Prodi Informatika, penulis Dr. Bambang Purnomosidi D. P.)

## Ringkasan

Praktikum ini mempelajari strategi data terdistribusi memakai **YugabyteDB LTS 2025.2.3.0** di WSL Ubuntu 24.04. yang dikerjakan:

1. Instalasi YugabyteDB LTS: unduh, ekstraksi, symlink, `post_install.sh`, pengaturan `ulimit`, dan file environment `PATH`.
2. Pembentukan klaster 3 node (`127.0.0.1`, `127.0.0.2`, `127.0.0.3`) dengan `cloud_location` tiga availability zone, replication factor 3, dan `fault_tolerance=zone`.
3. Sharding:
   - **Range sharding** pada `user_range` (1 tablet) dan `users` (`SPLIT AT VALUES ((3),(6),(9))` → 4 tablet).
   - **Hash sharding** pada `user_hash` (`PRIMARY KEY(id HASH)`).
4. Pengujian enam query `EXPLAIN (ANALYZE, DIST, COSTS OFF)` untuk membuktikan perbedaan pembacaan data.
5. Shutdown ketiga node dengan `yugabyted stop --base_dir=...`.

## Struktur folder

```
10/
├── README.md
├── laporan/
│   ├── Laporan_Praktikum_Modul_10.docx
│   └── Laporan_Praktikum_Modul_10.pdf   (jika dihasilkan)
├── src/
│   ├── 01_instalasi.sh
│   ├── 02_klaster.sh
│   ├── 03_range_sharding.sql
│   ├── 04_hash_sharding.sql
│   └── 05_shutdown.sh
├── screenshots/
│   ├── 01_persiapan_lingkungan.png
│   ├── ...
│   └── 26_shutdown.png
├── dokumentasi/
│   ├── hasil_eksekusi.md
│   └── kendala.md
└── sertifikasi/
    └── PETUNJUK.md
```

## Cara menjalankan ulang

```bash
# 1. Instalasi (butuh akses root untuk /etc/security/limits.conf)
bash src/01_instalasi.sh
source ~/env/bash/dbms/yugabyte

# 2. Klaster 3 node
bash src/02_klaster.sh

# 3. Sharding (lewat ysqlsh)
ysqlsh -h 127.0.0.1 -U yugabyte -d yugabyte -f src/03_range_sharding.sql
ysqlsh -h 127.0.0.1 -U yugabyte -d yugabyte -f src/04_hash_sharding.sql

# 4. Matikan klaster
bash src/05_shutdown.sh
```

Catatan: file `.sql` di atas berisi kumpulan perintah; pada praktikum sebenarnya perintah dijalankan satu per satu agar output `EXPLAIN` dapat diamati. Detail hasil ada di `dokumentasi/hasil_eksekusi.md`.

## Kesimpulan singkat hasil pengujian

| Skenario | Range (`user_range`) | Hash (`user_hash`) |
|---|---:|---:|
| `SELECT *` | 6 baris dibaca | 6 baris dibaca |
| `WHERE id=1` | 1 baris dibaca | 1 baris dibaca |
| `WHERE id>2 AND id<6` | **3 baris dibaca** | **6 baris dibaca** |

Range sharding cocok untuk query rentang pada primary key; hash sharding tidak, karena filter rentang tetap memindai seluruh baris. Tabel `users` dengan 4 tablet membuktikan `SPLIT AT` menaikkan `num_tablets` dari 1 menjadi 4.

## Status pekerjaan

- [x] Seluruh langkah modul 0–4 dijalankan dan didokumentasikan dengan screenshot asli.
- [x] Laporan Word disusun.
- [x] Sumber, screenshot, dan dokumentasi diunggah ke GitHub.
- [ ] Sertifikasi Yugabyte University — **belum selesai**, memerlukan sign-in dan pengerjaan oleh pemilik akun. Lihat `sertifikasi/PETUNJUK.md`.

Data cover laporan: Nama **Rafael Natalino Soumokil**, NIM **255410022**. Dosen pengampu dan tahun akademik masih ditandai `[DOSEN]` / `[TA]` karena belum diberikan; silakan lengkapi sebelum mengumpulkan.
