import unittest
from OrderServiceModule.OrderService import OrderService, OrderNotFound, OrderValidationError


class TestOrderService(unittest.TestCase):
    def setUp(self):
        self.svc = OrderService()

    def test_add_and_get_order(self):
        order_id = self.svc.add_order({"product": "Notebook", "amount": 1500})
        order = self.svc.get_order(order_id)
        self.assertEqual(order.product, "Notebook")
        self.assertEqual(order.amount, 1500)
        self.assertTrue(order.high_value)
        self.assertEqual(order.status, "open")

    def test_invalid_amount(self):
        with self.assertRaises(OrderValidationError):
            self.svc.add_order({"product": "PC", "amount": -5})
    def test_empty_product(self):
        with self.assertRaises(OrderValidationError):
            self.svc.add_order({"product": "", "amount": 100})

    def test_add_multiple_orders(self):
        id1 = self.svc.add_order({"product": "A", "amount": 5})
        id2 = self.svc.add_order({"product": "B", "amount": 10})
        order1 = self.svc.get_order(id1)
        order2 = self.svc.get_order(id2)
        self.assertEqual(order1.product, "A")
        self.assertEqual(order2.product, "B")
        self.assertNotEqual(order1.order_id, order2.order_id)

    def test_high_value_flag(self):
        id1 = self.svc.add_order({"product": "X", "amount": 999})
        id2 = self.svc.add_order({"product": "Y", "amount": 1000})
        self.assertFalse(self.svc.get_order(id1).high_value)
        self.assertTrue(self.svc.get_order(id2).high_value)

    def test_order_not_found(self):
        with self.assertRaises(OrderNotFound):
            self.svc.get_order(99999)

    def test_cancel_nonexistent_order(self):
        with self.assertRaises(OrderNotFound):
            self.svc.cancel_order(123456)

    def test_status_is_cancelled(self):
        id1 = self.svc.add_order({"product": "Book", "amount": 25})
        self.svc.cancel_order(id1)
        order = self.svc.get_order(id1)
        self.assertEqual(order.status, "cancelled")

    def test_missing_amount(self):
        with self.assertRaises(OrderValidationError):
            self.svc.add_order({"product": "NoPrice"})

    def test_duplicate_product_names(self):
        id1 = self.svc.add_order({"product": "Laptop", "amount": 900})
        id2 = self.svc.add_order({"product": "Laptop", "amount": 1100})
        self.assertNotEqual(id1, id2)
        self.assertNotEqual(self.svc.get_order(id1).amount, self.svc.get_order(id2).amount)




if __name__ == "__main__":
    unittest.main()
