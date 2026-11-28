import csv
from devices import Computer, Printer

FILENAME = "devices.csv"


def show_devices(devices):
    if len(devices) == 0:
        print("No devices found.")
        return

    for device in devices:
        message = "Needs attention" if device.needs_attention() else "OK"
        print(device.get_device_id(), "-", device.get_name(), "-", message)


def find_device(devices, device_id):
    for device in devices:
        if device.get_device_id().lower() == device_id.lower():
            return device
    return None


def add_device(devices):
    print("\n1. Computer")
    print("2. Printer")
    device_type = input("Choose device type: ")

    device_id = input("Device ID: ")
    if find_device(devices, device_id) is not None:
        print("That device ID already exists.")
        return

    name = input("Name: ")
    location = input("Location: ")

    if device_type == "1":
        status = input("Status (online/offline): ")
        devices.append(Computer(device_id, name, location, status))
        print("Computer added.")

    elif device_type == "2":
        paper = input("Paper level (0-100): ")
        if not paper.isdigit():
            print("Paper level must be a number.")
            return

        paper = int(paper)
        if paper < 0 or paper > 100:
            print("Paper level must be between 0 and 100.")
            return

        devices.append(Printer(device_id, name, location, paper))
        print("Printer added.")

    else:
        print("Invalid device type.")


def search_device(devices):
    device_id = input("Enter device ID: ")
    device = find_device(devices, device_id)

    if device is None:
        print("Device not found.")
    else:
        message = "Needs attention" if device.needs_attention() else "OK"
        print(device.get_device_id(), "-", device.get_name(), "-", device.get_location(), "-", message)


def update_device(devices):
    device_id = input("Enter device ID to update: ")
    device = find_device(devices, device_id)

    if device is None:
        print("Device not found.")
        return

    location = input("New location (press Enter to keep current): ")
    if location != "":
        device.set_location(location)

    if isinstance(device, Computer):
        status = input("New status (online/offline): ")
        if status != "" and not device.set_status(status):
            print("Invalid status.")
            return

    elif isinstance(device, Printer):
        paper = input("New paper level (0-100): ")
        if paper != "":
            if not paper.isdigit():
                print("Paper level must be a number.")
                return
            if not device.set_paper_level(int(paper)):
                print("Paper level must be between 0 and 100.")
                return

    print("Device updated.")


def save_devices(devices):
    with open(FILENAME, "w", newline="") as f:
        writer = csv.writer(f)
        for device in devices:
            writer.writerow(device.to_row())


def device_from_row(row):
    if row[0] == "computer":
        return Computer(row[1], row[2], row[3], row[4])
    elif row[0] == "printer":
        return Printer(row[1], row[2], row[3], int(row[4]))


def load_devices():
    devices = []
    try:
        with open(FILENAME, "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                device = device_from_row(row)
                if device is not None:
                    devices.append(device)
    except FileNotFoundError:
        print("No saved devices yet.")
    return devices


devices = load_devices()

while True:
    print("\nCampus Device Monitor")
    print("1. View devices")
    print("2. Add device")
    print("3. Search device")
    print("4. Update device")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_devices(devices)
    elif choice == "2":
        add_device(devices)
    elif choice == "3":
        search_device(devices)
    elif choice == "4":
        update_device(devices)
    elif choice == "5":
        save_devices(devices)
        print("Goodbye")
        break
    else:
        print("Invalid option")
