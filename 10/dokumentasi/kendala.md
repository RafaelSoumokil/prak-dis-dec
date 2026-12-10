# Kendala dan Solusi

## 1. Unduhan terputus (`curl: (35) Recv failure: Connection reset by peer`)

Unduhan pertama dengan `curl -L` berhenti setelah beberapa detik. Solusinya memakai permintaan HTTP **Range** per 4 MB dengan retry (`chunk_download.py`, tidak disimpan di repository karena hanya alat bantu), lalu semua potongan digabung menjadi satu file. Hasil akhir: 479.131.040 byte, sama dengan `Content-Length` server.

## 2. Ekstraksi berhenti lebih awal

Perintah `tar -xvf ... | head -20` menghentikan `tar` lewat SIGPIPE setelah 20 baris, sehingga hanya sebagian isi arsip yang ter-extract dan `post_install.sh` tidak ditemukan (`No such file or directory`). Solusinya: ekstrak ulang tanpa `head`, pindahkan direktori, lalu jalankan `./post_install.sh` hingga muncul `INSTALL PASSED`.

## 3. Node1 gagal start: locale `en_US.UTF-8` tidak ada

Log `yb-tserver` menunjukkan:

```
[initdb] initdb: error: invalid locale name "en_US.UTF-8"
Subprocess '.../postgres/bin/initdb' terminated with non-zero exit status 256
```

YugabyteDB mengatur `LC_COLLATE=C` dan locale lain ke `en_US.UTF-8` secara default, tetapi locale tersebut belum dihasilkan di WSL Ubuntu. Solusinya (sebagai root):

```bash
sed -i 's/^# *en_US.UTF-8 UTF-8/en_US.UTF-8 UTF-8/' /etc/locale.gen
locale-gen en_US.UTF-8
```

Setelah itu direktori `~/var/node1` dibuat ulang dan `yugabyted start` berhasil (`Status: Running`). Bukti kondisi gagal ada di `screenshots/09a_kendala_node1_stopped.png`.

## 4. `limits.conf` tidak diterapkan otomatis di WSL

Setelah mengisi `/etc/security/limits.conf` sesuai modul dan menjalankan `wsl --shutdown`, `ulimit -n` masih `10240` dan `ulimit -u` masih `14269`. WSL tidak memakai PAM seperti Linux fisik. Agar shell baru memakai nilai modul, ditambahkan baris berikut di `~/.bashrc` dan diaktifkan dengan `source ~/.bashrc`:

```bash
ulimit -c unlimited
ulimit -n 1048576
ulimit -u 12000
```

Verifikasi: `nofile=1048576`, `nproc=12000`, `core=unlimited` (screenshot 06).

## 5. Proses node ikut mati saat jendela terminal ditutup

`yugabyted` menjalankan `yb-master`/`yb-tserver` dengan opsi `--stop_on_parent_termination`. Menutup jendela terminal yang menjadi induk membuat ketiga node berhenti. Untuk pengambilan bukti, perintah dijalankan dari satu sesi shell yang tetap terbuka (worker). Pada Linux fisik/Server dengan systemd, kondisi ini tidak terjadi.

## 6. Sertifikasi Yugabyte University belum selesai

Tugas kedua modul meminta minimal satu sertifikasi dari `https://university.yugabyte.com/`. Situs ini memerlukan sign-in akun, menyelesaikan learning path (mis. "Basics of Distributed SQL": 3 kursus + ujian), lalu menerima digital badge/certificate. Karena ini menyangkut akun dan hasil belajar pribadi, sertifikat **tidak dibuat/direkayasa** oleh agent. Folder `sertifikasi/` berisi petunjuknya, dan statusnya dicantumkan sebagai pekerjaan yang masih perlu diselesaikan pemilik akun.
