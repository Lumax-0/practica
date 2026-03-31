class Notifier:
    def send(self, email, order):
        print(f"Email sent to {email}: Order {order['id']}")