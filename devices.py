class Device:
    def __init__(self, device_id, name, location):
        self.__device_id = device_id
        self.__name = name
        self.__location = location

    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_location(self):
        return self.__location

    def set_location(self, location):
        if location != "":
            self.__location = location

    def needs_attention(self):
        return False


class Computer(Device):
    def __init__(self, device_id, name, location, status):
        super().__init__(device_id, name, location)
        self.__status = status

    def get_status(self):
        return self.__status

    def set_status(self, status):
        if status.lower() == "online" or status.lower() == "offline":
            self.__status = status
            return True
        return False

    def to_row(self):
        return ["computer", self.get_device_id(), self.get_name(), self.get_location(), self.__status]

    def needs_attention(self):
        return self.__status.lower() != "online"


class Printer(Device):
    def __init__(self, device_id, name, location, paper_level):
        super().__init__(device_id, name, location)
        self.__paper_level = paper_level

    def get_paper_level(self):
        return self.__paper_level

    def set_paper_level(self, paper_level):
        if 0 <= paper_level <= 100:
            self.__paper_level = paper_level
            return True
        return False

    def to_row(self):
        return ["printer", self.get_device_id(), self.get_name(), self.get_location(), self.__paper_level]

    def needs_attention(self):
        return self.__paper_level < 20
