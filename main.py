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


def ask_paper_level(prompt, allow_blank=False):
    while True:
        paper = input(prompt)
        if allow_blank and paper == "":
            return None
        try:
            paper = int(paper)
            if 0 <= paper <= 100:
                return paper
            print("Paper level must be between 0 and 100.")
        except ValueError:
            print("Paper level must be a number.")


def ask_status(prompt, allow_blank=False):
    while True:
        status = input(prompt).lower()
        if allow_blank and status == "":
            return None
        if status == "online" or status == "offline":
            return status
        print("Invalid status. Enter online or offline.")


def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("This field cannot be empty.")


def add_device(devices):
    print("\n1. Computer")
    print("2. Printer")
    while True:
        device_type = input("Choose device type: ").strip()
        if device_type == "1" or device_type == "2":
            break
        print("Invalid device type.")

    device_id = ask_text("Device ID: ")
    if find_device(devices, device_id) is not None:
        print("That device ID already exists.")
        return

    name = ask_text("Name: ")
    location = ask_text("Location: ")

    if device_type == "1":
        status = ask_status("Status (online/offline): ")
        devices.append(Computer(device_id, name, location, status))
        print("Computer added.")

    elif device_type == "2":
        paper = ask_paper_level("Paper level (0-100): ")

        devices.append(Printer(device_id, name, location, paper))
        print("Printer added.")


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
        status = ask_status("New status (online/offline, Enter to keep current): ", True)
        if status is not None:
            device.set_status(status)

    elif isinstance(device, Printer):
        paper = ask_paper_level("New paper level (0-100, Enter to keep current): ", True)
        if paper is not None:
            device.set_paper_level(paper)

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
                if not row:
                    continue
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
