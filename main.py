from devices import Computer, Printer


def show_devices(devices):
    if len(devices) == 0:
        print("No devices found.")
        return

    for device in devices:
        message = "Needs attention" if device.needs_attention() else "OK"
        print(device.get_device_id(), "-", device.get_name(), "-", message)


devices = [
    Computer("C001", "Lab Computer 1", "Lab A", "online"),
    Printer("P001", "Library Printer", "Library", 10)
]

while True:
    print("\nCampus Device Monitor")
    print("1. View devices")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_devices(devices)
    elif choice == "2":
        print("Goodbye")
        break
    else:
        print("Invalid option")
