#!/bin/bash
set -e

echo "[+] Updating system..."
apt update

echo "[+] Installing dependencies..."
apt install -y bluetooth bluez python3 python3-venv python3-pip \
               python3-dev build-essential libbluetooth-dev evtest

# 🔧 FIX: portable path
cd "$(dirname "$0")"

echo "[+] Creating venv..."
python3 -m venv venv

echo "[+] Activating venv..."
source venv/bin/activate

echo "[+] Installing Python packages..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[+] Configuring Bluetooth HID..."
sed -i 's/^#*Class = .*/Class = 0x002508/' /etc/bluetooth/main.conf

hciconfig hci0 up
hciconfig hci0 piscan

systemctl restart bluetooth

echo "[+] Installing systemd service..."
cp systemd/ds4-controller.service /etc/systemd/system/

systemctl daemon-reexec
systemctl daemon-reload
systemctl enable ds4-controller

echo ""
echo "[+] Setup complete!"
echo ""
echo "Next steps:"
echo "1. bash scripts/select_device.sh"
echo "2. bash scripts/pair.sh"
echo "3. bash run.sh"