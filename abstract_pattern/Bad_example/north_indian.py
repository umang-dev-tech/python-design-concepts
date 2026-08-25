from food import Food

class PannerTikka(Food):
    def prepare_food(self):
        print("Preparing Paneer Tikka (North Indian Starter)")

class ButterChicken(Food):
    def prepare_food(self):
        print("Preparing Butter Chicken (North Indian Main Course)")

class GulabJamun(Food):
    def prepare_food(self):
        print("Preparing Gulab Jamun (North Indian Desert)")