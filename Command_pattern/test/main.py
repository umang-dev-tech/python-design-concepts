from order import Order
from pizza import Pizza
from chef import Chef
from waiter import Waiter

chef = Chef()
pizza = Pizza(chef)

waiter = Waiter()
waiter.take_order(pizza)