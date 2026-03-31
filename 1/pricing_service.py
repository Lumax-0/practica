class PricingService:
    def __init__(self, tax_rate):
        self.tax_rate = tax_rate

    def calculate_total(self, items, discount_strategy):
        total = 0
        for item in items.values():
            total += item['price'] * item['qty']

        total = discount_strategy.apply(total)
        return total * (1 + self.tax_rate)