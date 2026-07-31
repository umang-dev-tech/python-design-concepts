from order import orderClass


class waiterClass(orderClass):
    def take_order(self, order:orderClass):
        order.execute()
