from evdev import InputDevice, ecodes, list_devices

BUTTON_MAP = {
    304: 2,  # Triangle
    305: 1,  # Circle
    307: 0,  # Cross
    308: 3,  # Square
    
    310: 4,  # L1
    311: 5,  # R1
    312: 6,  # L2
    313: 7,  # R2
    
    317: 10, # L3
    318: 11, # R3
    
    314: 8,  # Select
    315: 9,  # Start
}


def find_device():
    devices = [InputDevice(p) for p in list_devices()]

    print("\n[+] Devices:")
    for i, d in enumerate(devices):
        print(f"[{i}] {d.name} -> {d.path}")

    for d in devices:
        if "gamepad" in d.name.lower():
            print(f"[+] Auto-selected: {d.name}")
            return d

    idx = int(input("Select device: "))
    return devices[idx]


# Safe normalize (no crash)
def normalize(val, min_val, max_val):
    if max_val - min_val == 0:
        return 128
    return int((val - min_val) * 255 / (max_val - min_val))


# D-pad conversion
def dpad_to_ds4(x, y):
    mapping = {
        (0, -1): 0,  # Up
        (1, -1): 1,
        (1,  0): 2,
        (1,  1): 3,
        (0,  1): 4,
        (-1, 1): 5,
        (-1, 0): 6,
        (-1,-1): 7,
        (0,  0): 8
    }
    return mapping.get((x, y), 8)


def read_events(dev):

    caps = dev.capabilities().get(ecodes.EV_ABS, [])
    axis_range = {c: (i.min, i.max) for c, i in caps}

    state = {
        "buttons": 0,
        "lx": 128, "ly": 128,
        "rx": 128, "ry": 128,
        "l2": 0, "r2": 0,
        "hat": 8
    }

    hat_x = 0
    hat_y = 0

    print("[+] Reading input...")

    for event in dev.read_loop():

        if event.type == ecodes.EV_KEY:
            if event.code in BUTTON_MAP:
                bit = BUTTON_MAP[event.code]
                if event.value:
                    state["buttons"] |= (1 << bit)
                else:
                    state["buttons"] &= ~(1 << bit)

        elif event.type == ecodes.EV_ABS:

            if event.code in axis_range:
                mn, mx = axis_range[event.code]

                if event.code == ecodes.ABS_X:
                    state["lx"] = normalize(event.value, mn, mx)
                elif event.code == ecodes.ABS_Y:
                    state["ly"] = normalize(event.value, mn, mx)
                elif event.code == ecodes.ABS_RX:
                    state["rx"] = normalize(event.value, mn, mx)
                elif event.code == ecodes.ABS_RY:
                    state["ry"] = normalize(event.value, mn, mx)
                elif event.code == ecodes.ABS_Z:
                    state["l2"] = normalize(event.value, mn, mx)
                elif event.code == ecodes.ABS_RZ:
                    state["r2"] = normalize(event.value, mn, mx)

            elif event.code == ecodes.ABS_HAT0X:
                hat_x = event.value

            elif event.code == ecodes.ABS_HAT0Y:
                hat_y = event.value

            elif event.code == 9:
                val = int(round(event.value))

                axis9_map = {
                    0: 0,  # Up
                    1: 2,  # Right
                    2: 4,  # Down
                    3: 6   # Left
                }

                state["hat"] = axis9_map.get(val, 8)

        if event.code in (ecodes.ABS_HAT0X, ecodes.ABS_HAT0Y):
            state["hat"] = dpad_to_ds4(hat_x, hat_y)

        yield dict(state)