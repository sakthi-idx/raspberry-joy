import socket
import time

TARGET_MAC = "XX:XX:XX:XX:XX:XX"

sock = None

def connect():
    global sock
    while True:
        try:
            print("[+] Connecting...")
            sock = socket.socket(
                socket.AF_BLUETOOTH,
                socket.SOCK_SEQPACKET,
                socket.BTPROTO_L2CAP
            )
            sock.connect((TARGET_MAC, 0x13))
            print("[+] Connected")
            break
        except:
            print("[!] Retry in 3s...")
            time.sleep(3)


def build_report(s):
    return bytes([
        0xA1,
        s["lx"], s["ly"],
        s["rx"], s["ry"],
        (s["buttons"] & 0xFF) | (s["hat"] & 0x0F),
        (s["buttons"] >> 8) & 0xFF,
        s.get("l2", 0),
        s.get("r2", 0)
    ])


def send_report(state):
    global sock
    try:
        sock.send(build_report(state))
    except:
        print("[!] reconnecting...")
        time.sleep(2)
        connect()