#!/bin/bash

echo "[+] Scanning Bluetooth..."
bluetoothctl scan on &
sleep 8
kill $!

mapfile -t devices < <(bluetoothctl devices | awk '{print $2 " " substr($0, index($0,$3))}')

for i in "${!devices[@]}"; do
    echo "$((i+1))) ${devices[$i]}"
done

read -p "Select device: " choice
index=$((choice-1))

MAC=$(echo "${devices[$index]}" | awk '{print $1}')

echo "[+] Selected: $MAC"

sed -i "s/TARGET_MAC = \".*\"/TARGET_MAC = \"$MAC\"/" /root/ds4-pi-controller/src/hid_report.py

echo "[+] Updated successfully!"