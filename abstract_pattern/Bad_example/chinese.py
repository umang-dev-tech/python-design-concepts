from food import Food

class SpringRoll(Food):
    def prepare_food(self):
        print("Preparing Spring Rolls (Chinese  Starter)")

class FriedRice(Food):
    def prepare_food(self):
        print("Preparing Fried Rice (Chinese Main Course)")

class FortuneCookie(Food):
    def prepare_food(self):
        print("Preparing Fortune Cookie (Chinese Desert)")