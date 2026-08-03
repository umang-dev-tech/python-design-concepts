from enum import Enum

class TransportMode(Enum):
    WALKING = "walking"
    BIKE = "bike"
    Train = "train"


class TransportService:
    def __init__(self, transport_mode:TransportMode):
        self.__transport_mode: TransportMode = transport_mode

    def set_mode(self, new_transport_mode:TransportMode):
        self.__transport_mode = new_transport_mode

    def eta(self):
        if self.__transport_mode == TransportMode.WALKING:
            print("Walking will take 25min")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Bike will take 15 min")
        elif self.__transport_mode == TransportMode.Train:
            print("Train will take 5 min")

    def directions(self):
        if self.__transport_mode == TransportMode.WALKING:
            print("Go Straight and take right turn")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Take flyover")
        elif self.__transport_mode == TransportMode.Train:
            print("Take seat")
