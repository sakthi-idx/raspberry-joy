#!/bin/bash

echo "[+] Scanning..."
timeout 10 bluetoothctl scan on

devices=$(bluetoothctl devices)

echo "$devices" | nl
read -p "Select device: " num

MAC=$(echo "$devices" | sed -n "${num}p" | awk '{print $2}')

sed -i "s/TARGET_MAC = .*/TARGET_MAC = \"$MAC\"/" src/hid_report.py
sed -i "s/PHONE_MAC=.*/PHONE_MAC=\"$MAC\"/" scripts/auto_connect.sh

echo "[+] Saved $MAC"