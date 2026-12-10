# Jawaban Tugas Modul 11

**Mata kuliah:** Sistem Terdistribusi dan Terdesentralisasi
**Modul:** 11 — Sistem Terdesentralisasi, Blockchain dan Web 3.0
**Sumber utama:** `modul-11.pdf` (Universitas Teknologi Digital Indonesia)

---

## Tugas 1 — Simpulan Proses Hash

### Kode yang dijalankan

```python
import hashlib

text = "UTDI"
hash_object = hashlib.sha256(text.encode("utf-8"))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")

text = "Fakultas Teknologi Informasi"
hash_object = hashlib.sha256(text.encode("utf-8"))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")
```

### Hasil

```text
SHA-256 Hash: e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64
SHA-256 Hash: 55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa
```

### Simpulan

1. **Hash bersifat deterministik.** Teks yang sama selalu menghasilkan hash yang sama. Pada pengujian, `"UTDI"` yang di-hash dua kali menghasilkan `e26d7d...27e64` yang identik.
2. **Panjang hash selalu tetap.** SHA-256 selalu menghasilkan 256 bit atau 64 karakter hexadecimal, berapa pun panjang teks masukannya. Kata `"A"` dan teks 1.000 karakter sama-sama menghasilkan 64 karakter hex.
3. **Perubahan kecil menghasilkan hash yang sangat berbeda (efek avalanche).** Mengubah `"UTDI"` menjadi `"utdi"` (hanya beda kapitalisasi) menghasilkan hash yang berbeda pada 57 dari 64 posisi karakter hex. Perubahan satu bit pada input menyebar ke hampir seluruh bit output.
4. **Hash bersifat satu arah (one-way).** Dari nilai hash tidak dapat dikembalikan menjadi teks aslinya. Hash bukan enkripsi; tidak ada kunci untuk membuka kembali.
5. **Hash dipakai untuk memeriksa integritas data.** Jika isi data berubah sedikit saja, nilai hash berubah total. Sifat ini yang dimanfaatkan blockchain untuk mengunci hubungan antarblok: setiap blok menyimpan hash blok sebelumnya.
6. **Risiko tabrakan (collision) sangat kecil.** Dua teks berbeda secara praktis tidak menghasilkan hash SHA-256 yang sama.

Dengan demikian, proses hash pada modul membuktikan bahwa SHA-256 dapat dipakai sebagai "sidik jari digital" suatu data: ringkas, unik, dan mudah diverifikasi, tetapi tidak dapat dibalik.

---

## Tugas 2 — Penjelasan Source Code Blockchain

### `CoreBlockchain.py`

```python
import hashlib
import time

class CoreBlockchain:
    def __init__(self, idx, data, previous_hash):
        self.idx = idx
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.count_hash()

    def count_hash(self):
        block_contents = (
            str(self.idx) +
            str(self.timestamp) +
            str(self.data) +
            str(self.previous_hash) +
            str(self.nonce)
        )
        return hashlib.sha256(block_contents.encode()).hexdigest()
```

**Penjelasan:**

- `import hashlib` menyediakan fungsi hash SHA-256; `import time` menyediakan `time.time()` untuk mencatat waktu pembuatan blok.
- `__init__` adalah konstruktor yang dijalankan saat objek blok dibuat. Parameter `idx`, `data`, dan `previous_hash` diisi dari luar; `timestamp` dan `nonce` diisi otomatis.
- `self.idx` adalah nomor urut blok (0 untuk genesis).
- `self.timestamp` adalah waktu pembuatan blok dalam detik sejak 1 Januari 1970 (Unix time). Nilai ini membuat setiap blok unik meskipun datanya sama.
- `self.data` adalah isi transaksi, misalnya `"Bambang transfer ke Zaky sebesar 5 koin"`.
- `self.previous_hash` adalah hash blok sebelumnya. Inilah yang mengikat blok menjadi rantai.
- `self.nonce` adalah angka yang dapat diubah-ubah. Pada blockchain nyata, nonce dipakai dalam proses *mining* (proof of work) sampai hash memenuhi target tertentu. Pada contoh modul, nonce masih 0 karena belum ada proses mining.
- `self.hash` dihitung sekali saat blok dibuat dengan memanggil `count_hash()`.
- `count_hash()` menggabungkan `idx`, `timestamp`, `data`, `previous_hash`, dan `nonce` menjadi satu string, lalu mengubahnya menjadi byte UTF-8 dan menghitung SHA-256. Hasilnya berupa 64 karakter hex.
- Karena `previous_hash` ikut di-hash, perubahan satu blok akan mengubah hash blok tersebut dan memutus hubungan dengan blok berikutnya. Inilah dasar sifat *tamper-evident* blockchain.

### `UtdiBlockchain.py`

```python
import CoreBlockchain

class UtdiBlockchain:
    def __init__(self):
        self.chain = []
        self.init_genesis_block()

    def init_genesis_block(self):
        first_block = CoreBlockchain.CoreBlockchain(0, "Blok Genesis / Awal", "0")
        self.chain.append(first_block)

    def add_block(self, new_data):
        last_block = self.chain[-1]
        new_block = CoreBlockchain.CoreBlockchain(
            idx=len(self.chain),
            data=new_data,
            previous_hash=last_block.hash
        )
        self.chain.append(new_block)
```

**Penjelasan:**

- `UtdiBlockchain` adalah pengelola rantai blok. Rantai disimpan dalam list `self.chain`.
- `__init__` membuat list kosong lalu memanggil `init_genesis_block()`.
- `init_genesis_block()` membuat blok pertama (genesis) dengan indeks 0, data `"Blok Genesis / Awal"`, dan `previous_hash` `"0"`. Nilai `"0"` menandakan bahwa genesis tidak memiliki blok sebelumnya. Komentar pada modul menulis "Genesis always has 9 for previous block"; ini kemungkinan salah ketik, karena kode yang dijalankan memakai `"0"`.
- `add_block(new_data)` mengambil blok terakhir (`self.chain[-1]`), membuat blok baru dengan indeks `len(self.chain)`, data baru, dan `previous_hash` dari hash blok terakhir. Setelah itu blok baru ditambahkan ke rantai.
- Dengan cara ini, urutan blok dan keterkaitannya terjaga: blok ke-1 menunjuk hash genesis, blok ke-2 menunjuk hash blok ke-1, dan seterusnya.

### `blockchain_demo_01.py`

```python
import UtdiBlockchain

informatika_blockchain = UtdiBlockchain.UtdiBlockchain()
informatika_blockchain.add_block("Bambang transfer ke Zaky sebesar 5 koin")
informatika_blockchain.add_block("Zaky transfer ke Didik sebesar 10 koin")

for block in informatika_blockchain.chain:
    print(f"Blok #{block.idx}")
    print(f"Data: {block.data}")
    print(f"Hash Sebelumnya: {block.previous_hash}")
    print(f"Hash Sekarang  : {block.hash}\n" + "-" * 40)
```

**Penjelasan:**

- Program membuat objek `UtdiBlockchain`, sehingga otomatis terbentuk blok genesis.
- Dua transaksi ditambahkan sebagai blok #1 dan #2.
- Loop menampilkan indeks, data, hash blok sebelumnya, dan hash blok saat ini.
- Hash pada output berbeda dengan contoh di PDF modul karena `timestamp` bergantung pada waktu eksekusi. Hal ini normal dan justru membuktikan bahwa waktu ikut memengaruhi hash. Yang harus sama adalah polanya: hash blok berikutnya selalu sama dengan `previous_hash` blok sebelumnya.

### Uji tambahan — deteksi perubahan data

Skrip `blockchain_demo_02_integrity.py` menghitung ulang hash setiap blok dan memeriksa `previous_hash`. Hasilnya:

```text
[1] Verifikasi rantai asli          -> RANTAI VALID
[2] Data Blok #1 diubah             -> RANTAI TIDAK VALID
[3] Data dikembalikan seperti semula -> RANTAI VALID
```

Ketika data Blok #1 diubah, hash Blok #1 tidak lagi cocok dengan hash yang tersimpan. Perubahan itu juga membuat hubungan Blok #2 ke Blok #1 tidak valid. Inilah bukti bahwa blockchain mendeteksi manipulasi data.

---

## Tugas 3 — Esai

### 1. Istilah

#### a. DApps (Decentralized Applications)

DApps adalah aplikasi yang berjalan di atas jaringan blockchain atau jaringan terdesentralisasi, bukan pada satu server milik perusahaan tertentu. Logika utamanya biasanya berupa *smart contract* yang dieksekusi oleh banyak node, sehingga tidak ada satu pihak yang bisa mengubah aturan secara sepihak. Contohnya Uniswap (pertukaran token), Aave (pinjam-meminjam), dan OpenSea (marketplace NFT). Ciri utama DApps: open source, data dan aturan transparan, serta pengguna mengendalikan aset melalui wallet sendiri.

#### b. NFT (Non-Fungible Token)

NFT adalah token digital yang unik dan tidak dapat dipertukarkan satu-satu dengan token lain. Berbeda dengan token fungible seperti ETH atau USDC yang setiap unitnya bernilai sama, NFT memiliki identitas sendiri. NFT biasanya dipakai untuk menandai kepemilikan karya digital, tiket, item game, atau sertifikat. Di Ethereum, standar yang umum adalah ERC-721 (NFT unik) dan ERC-1155 (multi-token). Perlu dipahami bahwa NFT membuktikan kepemilikan token di blockchain, bukan otomatis membuktikan hak cipta atas karya.

#### c. DEX (Decentralized Exchange)

DEX adalah bursa kripto yang berjalan tanpa perantara terpusat. Pengguna menukar token langsung dari wallet melalui smart contract. Banyak DEX memakai model *automated market maker* (AMM), di mana harga ditentukan oleh rasio cadangan token di *liquidity pool*, bukan oleh order book. Contohnya Uniswap dan Curve. Kelebihan: pengguna memegang kunci aset sendiri (*non-custodial*) dan transparan. Kekurangan: risiko *impermanent loss* bagi penyedia likuiditas, slippage, serta risiko bug pada smart contract.

#### d. Tokenization

Tokenization adalah proses mengubah aset atau hak menjadi token digital di blockchain. Aset yang dimaksud bisa berupa uang, saham, obligasi, properti, komoditas, atau hak atas suatu layanan. Tokenisasi membuat aset dapat dipindahkan, dibagi (fraksi), dan diperdagangkan secara programatik. Contoh sederhana: properti senilai Rp1 miliar dipecah menjadi 1 juta token, sehingga banyak investor bisa memiliki sebagian kecil. Tantangannya adalah aspek hukum, identitas pemilik, dan keterkaitan token dengan aset dunia nyata (*real-world asset*).

#### e. Stablecoins

Stablecoin adalah cryptocurrency yang nilainya dikaitkan (di-*peg*) dengan aset stabil, umumnya dolar AS, emas, atau basket mata uang. Tujuannya mengurangi volatilitas agar bisa dipakai untuk pembayaran, penyimpanan nilai sementara, dan transaksi di DeFi. Jenisnya:
- **Fiat-collateralized**: dijamin cadangan fiat, misalnya USDC dan USDT.
- **Crypto-collateralized**: dijamin kripto lain dengan rasio jaminan berlebih, misalnya DAI.
- **Algorithmic**: menjaga nilai melalui algoritma, tanpa jaminan penuh; risikonya lebih tinggi.

Stablecoin tetap memiliki risiko: kualitas dan transparansi cadangan, risiko regulasi, serta risiko gagal bayar penerbit.

### 2. Peranti pengembangan untuk membangun DApps di Ethereum

Jika saya membangun DApps di Ethereum, saya akan memilih kombinasi berikut:

1. **Solidity** sebagai bahasa pemrograman smart contract. Solidity adalah bahasa yang paling banyak dipakai di Ethereum, dokumentasinya lengkap, dan didukung oleh hampir semua tooling.
2. **Hardhat** sebagai lingkungan pengembangan dan pengujian. Hardhat menyediakan local blockchain (Hardhat Network), compiler, testing framework (Mocha/Chai), script deployment, dan plugin debugging. Saya memilih Hardhat karena alur kerjanya jelas untuk pemula sampai proyek besar, serta mudah diintegrasikan dengan ethers.js.
3. **ethers.js** untuk menghubungkan frontend dengan blockchain. Library ini ringan, dokumentasinya baik, dan mendukung wallet, provider, contract ABI, serta transaksi.
4. **MetaMask** sebagai wallet pengguna sekaligus alat uji di jaringan Sepolia. MetaMask memudahkan pengujian alur connect wallet, tanda tangan transaksi, dan perpindahan network.
5. **Remix IDE** untuk eksperimen cepat dan debugging smart contract langsung di browser. Remix berguna saat mencoba potongan kode kecil sebelum dipindahkan ke Hardhat.
6. **OpenZeppelin Contracts** untuk komponen standar seperti ERC-20, ERC-721, akses kontrol, dan keamanan. Menggunakan library yang sudah diaudit lebih aman daripada menulis semuanya dari nol.
7. **Alchemy atau Infura** sebagai RPC provider agar aplikasi dapat membaca dan menulis ke jaringan Ethereum tanpa menjalankan node sendiri.
8. **Foundry** (opsional) untuk pengujian berbasis Solidity dan fuzzing. Saya memilih Hardhat sebagai alat utama, tetapi Foundry sangat berguna untuk pengujian keamanan dan performa.

Alasannya: kombinasi Solidity + Hardhat + ethers.js + OpenZeppelin memberi alur yang lengkap dari menulis kontrak, menguji, men-deploy, sampai menghubungkan ke frontend. Remix mempercepat eksperimen, sedangkan MetaMask dan Sepolia memungkinkan pengujian transaksi nyata tanpa memakai uang asli.

---

## Referensi

1. Modul 11 — Sistem Terdesentralisasi, Blockchain dan Web 3.0. Universitas Teknologi Digital Indonesia.
2. Python Software Foundation. *hashlib — Secure hashes and message digests*. https://docs.python.org/3/library/hashlib.html
3. Ethereum Foundation. *Ethereum Developer Documentation*. https://ethereum.org/en/developers/docs/
4. Ethereum Foundation. *Decentralized finance (DeFi)*. https://ethereum.org/en/defi/
5. Ethereum Foundation. *Non-fungible tokens (NFT)*. https://ethereum.org/en/nft/
6. Ethereum Foundation. *Stablecoins*. https://ethereum.org/en/stablecoins/
7. MetaMask. *MetaMask Support*. https://support.metamask.io/
8. Chainlink. *Chainlink Faucets*. https://faucets.chain.link/
9. Solidity Team. *Solidity Documentation*. https://docs.soliditylang.org/
10. Nomic Foundation. *Hardhat Documentation*. https://hardhat.org/docs
11. ethers.js. *ethers Documentation*. https://docs.ethers.org/
12. OpenZeppelin. *OpenZeppelin Contracts*. https://docs.openzeppelin.com/contracts/
13. Foundry. *Foundry Book*. https://book.getfoundry.sh/
