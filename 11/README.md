# Praktikum Modul 11 — Sistem Terdesentralisasi, Blockchain dan Web 3.0

**Nama:** Rafael Natalino Soumokil
**NIM:** 255410022
**Universitas:** [lengkapi]
**Program Studi:** [lengkapi]
**Mata Kuliah:** [lengkapi]
**Dosen:** [lengkapi]
**Tahun Akademik:** [lengkapi]

---

## Tentang

Repository ini berisi hasil praktikum Modul 11:

1. **Tugas 1** — demonstrasi hash SHA-256 dan simpulan sifat-sifatnya.
2. **Tugas 2** — implementasi blockchain sederhana `UtdiBlockchain` beserta penjelasan kode.
3. **Praktik Ethereum** — pemasangan MetaMask, pembuatan wallet, penggunaan testnet Sepolia, dan pengambilan ETH testnet melalui faucet.
4. **Tugas 3** — esai tentang DApps, NFT, DEX, tokenization, stablecoin, dan tooling pengembangan Ethereum.
5. **Laporan** — laporan praktikum dalam format Microsoft Word.

## Struktur

```text
11/
├── README.md
├── src/
│   ├── hash_demo_tugas1.py          # Tugas 1 (persis contoh modul)
│   ├── hash_demo.py                 # Tugas 1 + uji sifat hash
│   ├── CoreBlockchain.py            # class blok
│   ├── UtdiBlockchain.py            # class rantai blok
│   ├── blockchain_demo_01.py        # demo sesuai modul
│   └── blockchain_demo_02_integrity.py  # uji deteksi manipulasi
├── screenshots/
│   ├── 01_persiapan_lingkungan.png
│   ├── 03_kode_hash.png
│   ├── 04_hasil_hash.png
│   ├── 05_kode_coreblockchain.png
│   ├── 05b_kode_count_hash.png
│   ├── 05d_kode_add_block.png
│   ├── 06_hasil_blockchain.png
│   ├── 07_uji_integritas.png
│   ├── 08_metamask_webstore.png
│   └── ...
├── dokumentasi/
│   ├── Jawaban_Tugas.md
│   ├── Daftar_Pekerjaan.md
│   └── output/
├── laporan/
│   └── Laporan_Praktikum_Modul_11.docx
└── tools/
```

## Cara menjalankan

Prasyarat: Python 3.10 atau lebih baru.

```bash
cd src
python hash_demo_tugas1.py
python hash_demo.py
python blockchain_demo_01.py
python blockchain_demo_02_integrity.py
```

Untuk melihat pemeriksaan setiap blok secara rinci:

```bash
python blockchain_demo_02_integrity.py --detail
```

## Ringkasan hasil

| Bagian | Hasil |
|---|---|
| Hash `"UTDI"` | `e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64` |
| Hash `"Fakultas Teknologi Informasi"` | `55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa` |
| Blockchain | 3 blok (genesis + 2 transaksi), hash saling terhubung |
| Uji manipulasi | Data Blok #1 diubah → rantai terdeteksi **TIDAK VALID** |
| Testnet | Ethereum Sepolia (MetaMask) |

## Catatan keamanan

Recovery phrase (seed phrase) MetaMask **tidak disimpan** di repository ini dan tidak boleh dibagikan kepada siapa pun. Screenshot hanya menampilkan alamat publik, jaringan, dan saldo testnet.

## Referensi

Lihat `dokumentasi/Jawaban_Tugas.md` bagian Referensi.
