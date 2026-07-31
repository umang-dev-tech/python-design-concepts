from order import orderClass
from pizza import pizzaClass
from pasta import pastaClass
from chef import chefClass
from waiter import waiterClass

chef = chefClass()
pizza = pizzaClass()
pasta = pastaClass()

waiter = waiterClass()
waiter.take_order(pizza)