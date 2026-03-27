from evdev import InputDevice, ecodes, list_devices

BUTTON_MAP = {
    304: 0,  # Cross
    305: 1,  # Circle
    307: 2,  # Triangle
    308: 3,  # Square
    310: 4,  # L1
    311: 5,  # R1
    312: 6,  # L2
    313: 7,  # R2
    314: 8,  # Select
    315: 9,  # Start
}

def find_device():
    devices = [InputDevice(p) for p in list_devices()]
    for d in devices:
        if "gamepad" in d.name.lower() or "zeb" in d.name.lower():
            return d
    return devices[0]


def read_events(dev):
    state = {
        "buttons": 0,
        "lx": 128, "ly": 128,
        "rx": 128, "ry": 128,
        "hat": 8
    }

    for event in dev.read_loop():

        if event.type == ecodes.EV_KEY:
            if event.code in BUTTON_MAP:
                bit = BUTTON_MAP[event.code]
                if event.value:
                    state["buttons"] |= (1 << bit)
                else:
                    state["buttons"] &= ~(1 << bit)

        elif event.type == ecodes.EV_ABS:

            if event.code == ecodes.ABS_X:
                state["lx"] = event.value // 256
            elif event.code == ecodes.ABS_Y:
                state["ly"] = event.value // 256
            elif event.code == ecodes.ABS_RX:
                state["rx"] = event.value // 256
            elif event.code == ecodes.ABS_RY:
                state["ry"] = event.value // 256

            elif event.code == ecodes.ABS_HAT0X:
                if event.value == -1: state["hat"] = 6
                elif event.value == 1: state["hat"] = 2
                else: state["hat"] = 8

            elif event.code == ecodes.ABS_HAT0Y:
                if event.value == -1: state["hat"] = 0
                elif event.value == 1: state["hat"] = 4
                else: state["hat"] = 8

        yield dict(state)