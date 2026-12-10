#!/bin/bash
# Modul 10 - Data Terdistribusi
# Mematikan ketiga node YugabyteDB
source "$HOME/env/bash/dbms/yugabyte"

yugabyted stop --base_dir=${HOME}/var/node3
yugabyted stop --base_dir=${HOME}/var/node2
yugabyted stop --base_dir=${HOME}/var/node1
