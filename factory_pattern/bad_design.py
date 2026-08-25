from abc import ABC, abstractmethod

class OrderClass(ABC):
    @abstractmethod
    def prepare_order():
        pass


class Pizza(OrderClass):
    def prepare_order(self):
        print("Preparing Pizza")


class Burger(OrderClass):
    def prepare_order(self):
        print("Preparing Burger")


class RestaurantService:
    def create_order(self, order):
        if order == "pizza":
            f = Pizza()
        elif order == "burger":
            f = Burger()

        else:
            print("Invalid food type")
            return None
        
        return f.prepare_order()

        
res = RestaurantService()
res.create_order("pizza")
res.create_order("burge")



