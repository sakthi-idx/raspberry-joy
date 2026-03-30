#!/bin/bash

PHONE_MAC="XX:XX:XX:XX:XX:XX"

while true; do
    if ! bluetoothctl info "$PHONE_MAC" | grep -q "Connected: yes"; then
        echo "[+] Connecting..."
        bluetoothctl connect "$PHONE_MAC"
    fi
    sleep 5
done