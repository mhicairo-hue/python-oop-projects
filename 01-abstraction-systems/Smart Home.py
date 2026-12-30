from abc import ABC, abstractmethod

class SmartDevice(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class Light(SmartDevice):
    def turn_on(self):
        print(self.name, "light is ON")

    def turn_off(self):
        print(self.name, "light is OFF")

class Fan(SmartDevice):
    def turn_on(self):
        print(self.name, "fan is spinning")

    def turn_off(self):
        print(self.name, "fan stopped")

class AC(SmartDevice):
    def turn_on(self):
        print(self.name, "AC is cooling the room")

    def turn_off(self):
        print(self.name, "AC is OFF")

devices = [Light("Living room"), Fan("Bedroom"), AC("Office")]

for device in devices:
    device.turn_on()

print("---")

for device in devices:
    device.turn_off()