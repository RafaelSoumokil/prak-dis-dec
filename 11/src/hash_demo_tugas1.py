# ============================================================
# MODUL 11 - TUGAS 1 (persis seperti potongan kode pada modul)
# Membuat hash SHA-256 dari suatu string
# ============================================================
import hashlib

text = "UTDI"
hash_object = hashlib.sha256(text.encode("utf-8"))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")

text = "Fakultas Teknologi Informasi"
hash_object = hashlib.sha256(text.encode("utf-8"))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")
