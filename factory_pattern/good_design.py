from abc import ABC, abstractmethod

class Food(ABC):
    @abstractmethod
    def prepare_order():
        pass


class Pizza(Food):
    def prepare_order(self):
        print("Preparing Pizza")


class Burger(Food):
    def prepare_order(self):
        print("Preparing Burger")


class FoodFactory:
    @staticmethod
    def create_food(food_type) -> Food:
        if food_type == "pizza":
            return Pizza()
        elif food_type == "burger":
            return Burger()
        else:
            print("Invalid Food Type")
            return None

class ResturantService:
        def create_order(self, food_type: str):
            f = FoodFactory.create_food(food_type)
            f.prepare_order()
            return f


resturant_service = ResturantService()
resturant_service.create_order("burge")