class DiscountStrategy:
    def apply(self, total):
        return total

class NoDiscount(DiscountStrategy):
    pass

class Save10(DiscountStrategy):
    def apply(self, total):
        return total * 0.9

class Save20(DiscountStrategy):
    def apply(self, total):
        return total * 0.8