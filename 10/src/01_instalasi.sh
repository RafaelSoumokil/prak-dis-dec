#!/bin/bash
# Modul 10 - Data Terdistribusi
# Instalasi YugabyteDB LTS 2025.2.3.0 di WSL Ubuntu 24.04
set -e

VERSION=2025.2.3.0-b149
FILE=yugabyte-${VERSION}-linux-x86_64.tar.gz
URL=https://downloads.yugabyte.com/releases/2025.2.3.0/${FILE}

# 1. Unduh paket LTS (modul: https://download.yugabyte.com)
mkdir -p "$HOME/master/dbms" "$HOME/software/dbms" "$HOME/var"
cd "$HOME/master/dbms"
[ -f "$FILE" ] || curl -fL --retry 3 -o "$FILE" "$URL"
ls -lh "$FILE"

# 2. Ekstraksi. PENTING: jangan menyalurkan tar ke head, karena ekstraksi
#    akan terhenti lebih awal dan post_install.sh tidak ikut ter-copy.
tar -xvf "$FILE"

# 3. Pindahkan hasil ekstraksi dan buat symlink
mv "$HOME/master/dbms/yugabyte-${VERSION}" "$HOME/software/dbms/"
cd "$HOME/software/dbms"
ln -s "yugabyte-${VERSION}" yugabytedb
ls -la

# 4. Jalankan skrip pasca-instalasi
cd "$HOME/software/dbms/yugabytedb/bin"
./post_install.sh | tail -25

# 5. Batas sumber daya (/etc/security/limits.conf sesuai modul)
#    Di WSL, nilai ini tidak dibaca otomatis oleh PAM, sehingga juga
#    ditaruh di ~/.bashrc (lihat dokumentasi/kendala.md).
cat >> /etc/security/limits.conf <<'EOF'
*                -       core            unlimited
*                -       data            unlimited
*                -       fsize           unlimited
*                -       sigpending      119934
*                -       memlock         64
*                -       rss             unlimited
*                -       nofile          1048576
*                -       msgqueue        819200
*                -       stack           8192
*                -       cpu             unlimited
*                -       nproc           12000
*                -       locks           unlimited
EOF

# 6. File environment variables dan aktivasinya
mkdir -p "$HOME/env/bash/dbms"
cat > "$HOME/env/bash/dbms/yugabyte" <<'EOF'
export PATH="$HOME/software/dbms/yugabytedb/bin:$HOME/software/dbms/yugabytedb/postgres/bin:$HOME/software/dbms/yugabytedb/tools:$PATH"
EOF
source "$HOME/env/bash/dbms/yugabyte"
which yugabyted ysqlsh
