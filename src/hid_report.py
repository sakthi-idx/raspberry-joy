import socket
import time

TARGET_MAC = "XX:XX:XX:XX:XX:XX"

sock = None

def connect():
    global sock
    sock = socket.socket(
        socket.AF_BLUETOOTH,
        socket.SOCK_SEQPACKET,
        socket.BTPROTO_L2CAP
    )
    sock.connect((TARGET_MAC, 0x13))
    print("[+] Connected")


def build_report(s):
    return bytes([
        0xA1,
        s["lx"], s["ly"], s["rx"], s["ry"],
        (s["buttons"] & 0xFF),
        (s["buttons"] >> 8) & 0xFF,
        s["hat"]
    ])


def send_report(state):
    global sock
    try:
        sock.send(build_report(state))
    except:
        print("[!] reconnecting...")
        time.sleep(2)
        connect()