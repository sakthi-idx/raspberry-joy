#!/bin/bash
set -e

echo "[+] Updating system..."
apt update

echo "[+] Installing dependencies..."
apt install -y bluetooth bluez python3 python3-venv python3-pip \
               python3-dev build-essential libbluetooth-dev evtest

echo "[+] Creating Python virtual environment..."
cd /root/ds4-pi-controller
python3 -m venv venv

echo "[+] Installing Python packages..."
source venv/bin/activate
pip install --upgrade pip
pip install evdev

echo "[+] Configuring Bluetooth for HID..."
# Set device class to Gamepad
sed -i 's/^#*Class = .*/Class = 0x002508/' /etc/bluetooth/main.conf

# Enable discoverable + pairable
hciconfig hci0 up
hciconfig hci0 piscan

echo "[+] Restarting Bluetooth service..."
systemctl restart bluetooth

echo "[+] Installing systemd service..."
cp /root/ds4-pi-controller/systemd/ds4-controller.service /etc/systemd/system/

systemctl daemon-reexec
systemctl daemon-reload

echo "[+] Enabling auto-start..."
systemctl enable ds4-controller

echo ""
echo "======================================"
echo "[+] Setup complete!"
echo ""
echo "NEXT STEPS:"
echo "1. Find your phone MAC:"
echo "   bluetoothctl scan on"
echo ""
echo "2. Edit MAC in file:"
echo "   nano src/hid_report.py"
echo ""
echo "3. Pair device:"
echo "   bash scripts/pair.sh"
echo ""
echo "4. Run manually first:"
echo "   bash run.sh"
echo ""
echo "5. If working, reboot:"
echo "   reboot"
echo "======================================"