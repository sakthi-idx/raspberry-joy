#!/bin/bash

cd /root/pi-controller

PHONE_MAC=$(grep TARGET_MAC src/hid_report.py | cut -d '"' -f2)

echo "[+] Starting Bluetooth..."
hciconfig hci0 up
hciconfig hci0 piscan

echo "[+] Registering HID profile..."
sdptool add --xml=/root/pi-controller/config/ds4_sdp.xml || true

echo "[+] Auto-connecting..."
(
  while true; do
    bluetoothctl connect "$PHONE_MAC"
    sleep 5
  done
) &

echo "[+] Starting controller..."

if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

python src/main.py