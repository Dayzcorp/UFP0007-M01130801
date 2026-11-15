from devices import Computer, Printer


def show_devices(devices):
    for device in devices:
        message = "Needs attention" if device.needs_attention() else "OK"
        print(device.get_device_id(), "-", device.get_name(), "-", message)


devices = [
    Computer("C001", "Lab Computer 1", "Lab A", "online"),
    Printer("P001", "Library Printer", "Library", 10)
]

show_devices(devices)
