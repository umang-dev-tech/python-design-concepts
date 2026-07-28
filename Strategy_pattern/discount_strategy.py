from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def discount_strategy(self):
        pass