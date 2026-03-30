from input_reader import find_device, read_events
from hid_report import connect, send_report

print("[+] Starting controller")

connect()
dev = find_device()

for state in read_events(dev):
    send_report(state)