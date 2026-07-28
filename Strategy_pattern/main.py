from discount_service import DiscountService
from diwali import Diwali
from new_discount import NewDiscount
from holi import Holi


diwali = Diwali()
holi = Holi()
newdiscount = NewDiscount()

ds = DiscountService(diwali)
ds.process()

ds.set_strategy(holi)
ds.process()