#/usr/bin/python3

from transport_service import TransportService
from bike_mode import BikeMode
from walk_mode import WalkMode
b = BikeMode()
w = WalkMode()


transport_service = TransportService(b)
transport_service.eta()
transport_service.directions()