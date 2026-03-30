#!/bin/bash
set -e

echo "[+] Installing dependencies..."
apt update
apt install -y bluetooth bluez python3 python3-pip evtest

pip3 install evdev

echo "[+] Configure Bluetooth as gamepad..."
sed -i 's/^#*Class = .*/Class = 0x002508/' /etc/bluetooth/main.conf

systemctl restart bluetooth

echo "[+] Installing systemd service..."
cp systemd/ds4-controller.service /etc/systemd/system/

systemctl daemon-reload
systemctl enable ds4-controller

echo "[+] Setup complete!"
echo "[+] Next: run scripts/select_device.sh"