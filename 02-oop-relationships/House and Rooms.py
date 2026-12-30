class Room:
    def __init__(self, name):
        self.name = name


class House:
    def __init__(self):
        self.rooms = [
            Room("Bedroom"),
            Room("Kitchen"),
            Room("Living Room")
        ]

    def display_rooms(self):
        for room in self.rooms:
            print(room.name)


house = House()
house.display_rooms()