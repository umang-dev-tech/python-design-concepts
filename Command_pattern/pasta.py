from chef import chefClass

class pastaClass:
    def __init__(self, chef:chefClass):
        self.chef = chef

    def execute(self):
        self.chef.cook_pasta()