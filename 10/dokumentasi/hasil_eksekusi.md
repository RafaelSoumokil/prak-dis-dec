# Hasil Eksekusi — Modul 10 Data Terdistribusi

Semua angka di bawah dibaca langsung dari keluaran `ysqlsh` pada screenshot asli di folder `screenshots/`.
Nilai waktu dapat berbeda setiap kali dijalankan; yang menjadi pembanding adalah jumlah baris yang dipindai (`Storage Table Rows Scanned`) dan operasi baca tablet (`Storage Table Read Ops`).

## 1. Klaster

| Node | Alamat | cloud_location | Status akhir sebelum shutdown |
|---|---|---|---|
| node1 | 127.0.0.1 | aws.us-east-2.us-east-2a | Running, YSQL Ready |
| node2 | 127.0.0.2 | aws.us-east-2.us-east-2b | Running, YSQL Ready |
| node3 | 127.0.0.3 | aws.us-east-2.us-east-2c | Running, YSQL Ready |

Replication factor: **3**. Fault tolerance: **zone** (cluster mampu bertahan dari 1 kegagalan availability zone). UI: `http://127.0.0.1:15433`.

## 2. Jumlah tablet

| Tabel | Skema primary key | `num_tablets` |
|---|---|---|
| `user_range` | `(id ASC)` tanpa `SPLIT` | 1 |
| `users` | `(user_id ASC) SPLIT AT VALUES ((3),(6),(9))` | 4 |
| `user_hash` | `(id HASH)` | 1 |

## 3. Range sharding — `user_range` (1 tablet)

| Query | Jenis scan | Rows Scanned | Execution Time |
|---|---|---:|---:|
| `SELECT * FROM user_range` | Seq Scan | 6 | 4,176 ms |
| `... WHERE id=1` | Index Scan (pkey) | 1 | 2,357 ms |
| `... WHERE id > 2 AND id < 6` | Index Scan (pkey) | 3 | 6,585 ms |

**Simpulan:** filter pada kolom primary key membatasi jumlah baris yang dibaca tepat sesuai kebutuhan (1 baris untuk kunci tunggal, 3 baris untuk rentang). Query tanpa filter membaca seluruh baris.

## 4. Range sharding — `users` (4 tablet)

| Query | Rows Scanned | Storage Table Read Ops | Execution Time |
|---|---:|---:|---:|
| `SELECT * FROM users` | 6 | 4 | 8,991 ms |
| `... WHERE user_id=1` | 1 | 1 | lihat screenshot 25 |

**Simpulan:** untuk query seluruh baris, pembacaan menyentuh keempat tablet (`Read Ops: 4`), tetapi untuk satu kunci hanya satu tablet yang dibaca.

## 5. Hash sharding — `user_hash`

| Query | Jenis scan | Rows Scanned | Storage Filter | Execution Time |
|---|---|---:|---|---:|
| `SELECT * FROM user_hash` | Seq Scan | 6 | - | 1,977 ms |
| `... WHERE id=1` | Index Scan (pkey) | 1 | - | 2,536 ms |
| `... WHERE id>2 AND id<6` | Seq Scan | **6** | `((id > 2) AND (id < 6))` | 5,222 ms |

**Simpulan:** query berdasarkan satu kunci tetap efisien (1 baris), tetapi query rentang tetap membaca **enam** baris meskipun hanya tiga yang dibutuhkan. Hash sharding tidak cocok untuk query rentang. Urutan hasil `SELECT *` juga tidak terurut karena distribusi hash.

## 6. Perbandingan akhir

| Kebutuhan query | Pilihan sharding | Alasan |
|---|---|---|
| Filter rentang pada kunci | Range sharding | Hanya tablet/baris dalam rentang yang dibaca |
| Lookup berdasarkan kunci tunggal | Keduanya | Index primary key mengarah ke satu baris |
| Distribusi merata tanpa pola rentang | Hash sharding | Baris tersebar, menghindari hotspot pada kunci berurutan |

## 7. Shutdown

Perintah `yugabyted stop --base_dir=...` dijalankan berurutan untuk node3, node2, node1. Ketiganya mengembalikan pesan `Stopped yugabyted using config .../conf/yugabyted.conf.` (screenshot 26).
