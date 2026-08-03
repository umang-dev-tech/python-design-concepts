from transport_mode import TransportMode

class WalkMode(TransportMode):

    def eta(self):
        print("Walk will take 45 min")

    def directions(self):
         print("Go straight")