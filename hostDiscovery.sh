#!/bin/bash

for i in $(seq 2 254); do
    if timeout 1 ping -c 1 -W 1 192.168.89.$i &>/dev/null; then
        echo "[*] Host 192.168.89.$i - ACTIVE"
    fi &
done
wait

