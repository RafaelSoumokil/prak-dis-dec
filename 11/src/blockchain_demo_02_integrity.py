# ============================================================
# DEMO TAMBAHAN - UJI INTEGRITAS BLOCKCHAIN
# ============================================================
# Modul 11 hanya menampilkan pembuatan blok. Skrip ini membuktikan
# bahwa perubahan satu blok akan terdeteksi, sehingga sifat
# tamper-evident (tidak mudah diubah) dapat diamati.
#
# Jalankan `python blockchain_demo_02_integrity.py --detail`
# untuk melihat pemeriksaan setiap blok secara rinci.

import hashlib
import sys

import UtdiBlockchain


def hitung_ulang_hash(block):
    """Menghitung ulang hash blok dari isinya (sama dengan count_hash)."""
    block_contents = (
        str(block.idx) +
        str(block.timestamp) +
        str(block.data) +
        str(block.previous_hash) +
        str(block.nonce)
    )
    return hashlib.sha256(block_contents.encode()).hexdigest()


def periksa_blok(chain, i):
    block = chain[i]
    hash_valid = hitung_ulang_hash(block) == block.hash
    if i == 0:
        link_valid = block.previous_hash == "0"
    else:
        link_valid = block.previous_hash == chain[i - 1].hash
    return hash_valid, link_valid


def status_rantai(chain):
    hasil = [periksa_blok(chain, i) for i in range(len(chain))]
    valid = all(h and l for h, l in hasil)
    return valid, hasil


def tampilkan_status(chain, judul, detail=False):
    valid, hasil = status_rantai(chain)
    jumlah_ok = sum(1 for h, l in hasil if h and l)
    if detail:
        print(judul)
        for i, (hash_valid, link_valid) in enumerate(hasil):
            print(f"  Blok #{i}: hash {'OK' if hash_valid else 'TIDAK COCOK'}, "
                  f"hubungan ke blok sebelumnya {'OK' if link_valid else 'TERPUTUS'}")
        print(f"  Kesimpulan: {'RANTAI VALID' if valid else 'RANTAI TIDAK VALID'}")
    else:
        status = "VALID" if valid else "TIDAK VALID"
        print(f"{judul:<26}: {status} ({jumlah_ok}/{len(hasil)} blok OK)")
        if not valid:
            for i, (hash_valid, link_valid) in enumerate(hasil):
                if not hash_valid:
                    print(f"  -> hash Blok #{i} tidak cocok dengan isinya")
                if not link_valid:
                    print(f"  -> hubungan Blok #{i} ke blok sebelumnya terputus")
    return valid, hasil


detail = "--detail" in sys.argv

bc = UtdiBlockchain.UtdiBlockchain()
bc.add_block("Bambang transfer ke Zaky sebesar 5 koin")
bc.add_block("Zaky transfer ke Didik sebesar 10 koin")

print("Isi rantai:")
for block in bc.chain:
    print(f"  Blok #{block.idx}: {block.data}")
print()

tampilkan_status(bc.chain, "[1] Rantai asli", detail)
print()

print('[2] Simulasi manipulasi: data Blok #1 diubah menjadi')
print('    "Bambang transfer ke Zaky sebesar 5000 koin"')
bc.chain[1].data = "Bambang transfer ke Zaky sebesar 5000 koin"
tampilkan_status(bc.chain, "    Hasil verifikasi", detail)
print()

print("[3] Data Blok #1 dikembalikan seperti semula")
bc.chain[1].data = "Bambang transfer ke Zaky sebesar 5 koin"
tampilkan_status(bc.chain, "    Hasil verifikasi", detail)
