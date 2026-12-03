import sqlite3

conn = sqlite3.connect("departemen-sdm.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS pegawai")
cur.execute(
    """
    CREATE TABLE pegawai (
        id INTEGER PRIMARY KEY,
        kode_golongan CHAR(2),
        nama VARCHAR(60),
        aktif BOOLEAN,
        rating_kinerja FLOAT
    )
    """
)

data = [
    (1, "A1", "Budi Santoso", 1, 3.75),
    (2, "B2", "Siti Aminah", 1, 4.20),
    (3, "A2", "Rudi Hartono", 0, 2.85),
    (4, "C1", "Dewi Lestari", 1, 3.40),
    (5, "B1", "Agus Prasetyo", 0, 3.05),
]
cur.executemany("INSERT INTO pegawai VALUES (?, ?, ?, ?, ?)", data)
conn.commit()

print("Skema tabel:")
for row in cur.execute("SELECT sql FROM sqlite_master WHERE name = 'pegawai'"):
    print(row[0])

print("\nIsi tabel pegawai:")
for row in cur.execute("SELECT * FROM pegawai"):
    print(row)

conn.close()
