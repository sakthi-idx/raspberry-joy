# 🎮 Pi Controller

### DS4-like Bluetooth Gamepad Emulator using Raspberry Pi

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Raspberry%20Pi-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Protocol-Bluetooth%20HID-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge">
</p>

---

## 🚀 Overview

**Pi Controller** transforms a Raspberry Pi into a **Bluetooth game controller** that mimics a **DualShock 4 (DS4)** and connects to Android devices.

It bridges **Linux input devices (`evdev`)** with **Bluetooth HID**, creating a real-time controller pipeline.

---

## 🎥 Demo

> *(Add your demo GIF / video here)*

```id="zv2yhl"
docs/demo.gif
```

---

## ⚡ Features

* 🎮 DS4-style controller over Bluetooth
* 📱 Android-compatible (plug & play)
* 🎯 Custom button mapping (PS layout)
* 🕹️ Smooth analog sticks (normalized)
* 🎚️ Analog triggers (L2 / R2)
* 🔄 Auto reconnect system
* ⚙️ Runs on boot (`systemd`)
* 🧠 Supports non-standard D-pad (axis + hat fixes)

---

## 🧠 Architecture

```id="qbmjvq"
Gamepad Input → evdev → Python Processing → HID Report → Bluetooth (L2CAP) → Android
```

---

## 📁 Project Structure

```id="s1a7nn"
pi-controller/
├── src/
│   ├── main.py
│   ├── input_reader.py
│   └── hid_report.py
│
├── scripts/
│   ├── pair.sh
│   ├── auto_connect.sh
│   └── select_device.sh
│
├── config/
│   └── ds4_sdp.xml
│
├── systemd/
│   └── ds4-controller.service
│
├── run.sh
├── setup.sh
└── requirements.txt
```

---

## 🛠 Requirements

* Raspberry Pi (with Bluetooth)
* Linux (Raspberry Pi OS / DietPi)
* Python 3.9+
* Root privileges

---

## ⚡ Installation

```bash id="m6bhha"
git clone https://github.com/your-username/pi-controller.git
cd pi-controller
bash setup.sh
```

---

## 🔗 Setup

### 1️⃣ Select target device

```bash id="2d6azd"
bash scripts/select_device.sh
```

---

### 2️⃣ Enable pairing

```bash id="u8y5r8"
bash scripts/pair.sh
```

👉 Connect from your phone’s Bluetooth settings

---

### 3️⃣ Run manually (test)

```bash id="1nvw7u"
bash run.sh
```

---

### 4️⃣ Auto-start on boot

```bash id="pfsl9f"
systemctl start ds4-controller
```

---

## 🎮 Controller Mapping

| Button         | Action      |
| -------------- | ----------- |
| Cross          | Primary     |
| Circle         | Back        |
| Triangle       | Menu        |
| Square         | Secondary   |
| L1 / R1        | Shoulder    |
| L2 / R2        | Triggers    |
| L3 / R3        | Stick press |
| Select / Start | System      |
| D-pad          | Directional |

---

## ⚙️ Configuration

Edit device MAC:

```id="f0b7v2"
src/hid_report.py
```

```python id="xps8nr"
TARGET_MAC = "XX:XX:XX:XX:XX:XX"
```

---

## 🧪 Tested On

* Raspberry Pi 3 / 4 / Zero 2 W
* Android 10+
* Generic controllers (Zebronics, etc.)

---

## ⚠️ Limitations

* ❌ No vibration (rumble)
* ❌ No LED support
* ❌ Not a full DS4 hardware clone
* ❌ Some games may detect as generic controller

---

## 🔥 Future Work

* [ ] Full DS4 HID descriptor
* [ ] Rumble feedback
* [ ] LED color support
* [ ] Battery reporting
* [ ] Better Android compatibility

---

## 🧠 Technical Highlights

* Uses **Bluetooth HID profile (0x1124)**
* Implements **custom HID report builder**
* Handles:

  * analog normalization
  * D-pad remapping
  * input event processing
* Real-time streaming (~250Hz)

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Your Name**

---

## ⭐ Support

If you like this project:

⭐ Star it
🍴 Fork it
🚀 Build on top of it

---

## 🏁 Final Result

✔ Raspberry Pi acts as wireless controller
✔ Smooth real-time input
✔ Fully automated system

---

> Built for learning, hacking, and mastering Linux + Bluetooth systems 🚀
