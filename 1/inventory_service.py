class InventoryService:
    def __init__(self, inventory):
        self.inventory = inventory

    def validate_items(self, items):
        for item_id, qty in items.items():
            if item_id not in self.inventory:
                raise Exception(f'Item {item_id} not found')
            if self.inventory[item_id]['stock'] < qty:
                raise Exception(f'Insufficient stock for {item_id}')

    def update_stock(self, items):
        for item_id, qty in items.items():
            self.inventory[item_id]['stock'] -= qty