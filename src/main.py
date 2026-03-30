import time
from input_reader import find_device, read_events
from hid_report import connect, send_report

def main():
    print("[+] IDX Controller Starting...")

    connect()
    dev = find_device()

    print(f"[+] Using device: {dev.name}")

    for state in read_events(dev):
        send_report(state)
        time.sleep(0.004)  # ~250Hz

if __name__ == "__main__":
    main()