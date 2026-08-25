from abc import ABC, abstractmethod

class Order:
    @abstractmethod
    def execute(self):
        pass