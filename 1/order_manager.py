from discount import DiscountStrategy

class OrderManager:
    def __init__(self, user_service, inventory_service, pricing_service, repository, notifier):
        self.user_service = user_service
        self.inventory_service = inventory_service
        self.pricing_service = pricing_service
        self.repository = repository
        self.notifier = notifier

    def create_order(self, user_id, items, discount_strategy: DiscountStrategy):
        user = self.user_service.validate_user(user_id)
        self.inventory_service.validate_items(items)

        total = self.pricing_service.calculate_total(items, discount_strategy)

        self.inventory_service.update_stock(items)

        order = self.repository.save_order(user_id, items, total)

        self.notifier.send(user['email'], order)

        return order