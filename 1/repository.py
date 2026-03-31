class OrderRepository:
    def __init__(self, db):
        self.db = db
        self.orders = []

    def save_order(self, user_id, items, total):
        order = {
            'id': len(self.orders) + 1,
            'user': user_id,
            'items': items,
            'total': total,
            'status': 'new'
        }
        self.orders.append(order)
        return order