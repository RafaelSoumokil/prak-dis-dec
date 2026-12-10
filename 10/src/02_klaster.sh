#!/bin/bash
# Modul 10 - Data Terdistribusi
# Membuat klaster 3 node dengan fault tolerance zone
source "$HOME/env/bash/dbms/yugabyte"

# Node 1 - tidak memakai --join
yugabyted start \
  --advertise_address=127.0.0.1 \
  --base_dir=${HOME}/var/node1 \
  --cloud_location=aws.us-east-2.us-east-2a

# Node 2 - bergabung ke node 1
yugabyted start \
  --advertise_address=127.0.0.2 \
  --base_dir=${HOME}/var/node2 \
  --cloud_location=aws.us-east-2.us-east-2b --join 127.0.0.1

# Node 3 - bergabung ke node 1
yugabyted start \
  --advertise_address=127.0.0.3 \
  --base_dir=${HOME}/var/node3 \
  --cloud_location=aws.us-east-2.us-east-2c --join 127.0.0.1

# Cek status masing-masing node
for n in 1 2 3; do
  yugabyted status --base_dir=${HOME}/var/node$n
done

# Atur penempatan data dengan primary di node 1
yugabyted configure data_placement \
  --base_dir=${HOME}/var/node1 \
  --fault_tolerance=zone

# Web UI tersedia di http://localhost:15433
