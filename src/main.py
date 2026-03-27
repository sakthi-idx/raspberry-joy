from input_reader import find_device, read_events
from hid_report import connect, send_report

def main():
    print("[+] Starting DS4 Emulator")

    connect()

    dev = find_device()
    print("[+] Using:", dev.name)

    for state in read_events(dev):
        send_report(state)

if __name__ == "__main__":
    main()