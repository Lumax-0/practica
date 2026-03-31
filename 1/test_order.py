import unittest
from unittest.mock import Mock

from order_manager import OrderManager
from discount import NoDiscount

class TestOrderManager(unittest.TestCase):

    def test_create_order(self):
        user_service = Mock()
        inventory_service = Mock()
        pricing_service = Mock()
        repository = Mock()
        notifier = Mock()

        user_service.validate_user.return_value = {'email': 'test@mail.com'}
        pricing_service.calculate_total.return_value = 100
        repository.save_order.return_value = {'id': 1}

        manager = OrderManager(user_service, inventory_service, pricing_service, repository, notifier)

        result = manager.create_order(1, {}, NoDiscount())

        self.assertEqual(result['id'], 1)
        notifier.send.assert_called_once()

if __name__ == '__main__':
    unittest.main()