# ============================================================
# MODUL 11 - TUGAS 1
# Demonstrasi pembuatan hash SHA-256 dari suatu string
# ============================================================
# Kode ini mengikuti potongan source code pada Modul 11 halaman 2.
# Tambahan di bagian bawah digunakan untuk membuktikan sifat-sifat
# fungsi hash: deterministik, panjang tetap, dan efek avalanche.

import hashlib


def sha256_hex(text: str) -> str:
    """Mengembalikan hash SHA-256 dari text dalam bentuk hex (64 karakter)."""
    hash_object = hashlib.sha256(text.encode("utf-8"))
    return hash_object.hexdigest()


def tampilkan_hash(text: str) -> str:
    """Menampilkan teks dan hash-nya, lalu mengembalikan hash tersebut."""
    hex_dig = sha256_hex(text)
    print(f'Teks       : "{text}"')
    print(f"SHA-256    : {hex_dig}")
    print(f"Panjang    : {len(hex_dig)} karakter hex")
    print("-" * 70)
    return hex_dig


print("=" * 70)
print("TUGAS 1 - DEMONSTRASI HASH SHA-256")
print("=" * 70)
print()

# --- Persis seperti contoh pada modul ---
print("[1] Contoh dari modul")
h1 = tampilkan_hash("UTDI")
h2 = tampilkan_hash("Fakultas Teknologi Informasi")

# --- Pembuktian sifat deterministik ---
print("[2] Uji deterministik: teks yang sama harus menghasilkan hash yang sama")
h1_ulang = tampilkan_hash("UTDI")
print("Hash UTDI pertama :", h1)
print("Hash UTDI kedua   :", h1_ulang)
print("Sama?             :", h1 == h1_ulang)
print()

# --- Pembuktian efek avalanche ---
print("[3] Uji efek avalanche: perubahan 1 karakter mengubah hampir seluruh hash")
h_utdi = sha256_hex("UTDI")
h_utdi_kecil = sha256_hex("utdi")
print('SHA-256("UTDI") :', h_utdi)
print('SHA-256("utdi") :', h_utdi_kecil)
print("Sama?           :", h_utdi == h_utdi_kecil)

# Hitung berapa karakter hex yang berbeda posisinya
jumlah_beda = sum(a != b for a, b in zip(h_utdi, h_utdi_kecil))
print(f"Karakter hex yang berbeda posisi: {jumlah_beda} dari {len(h_utdi)}")
print()

# --- Pembuktian panjang tetap ---
print("[4] Uji panjang tetap: input sependek/sesepanjang apa pun -> 64 karakter hex")
contoh = ["A", "UTDI", "Fakultas Teknologi Informasi", "x" * 1000]
for teks in contoh:
    h = sha256_hex(teks)
    label = teks if len(teks) <= 40 else teks[:37] + "..."
    print(f"  {label:<42} -> {len(h)} karakter | {h[:20]}...")
print()

print("Selesai. Hash bersifat satu arah: dari hash tidak dapat")
print("dikembalikan menjadi teks aslinya.")
