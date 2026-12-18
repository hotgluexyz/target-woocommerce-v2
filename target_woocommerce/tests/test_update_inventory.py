import logging
import unittest

from target_woocommerce.sinks import UpdateInventorySink


class InventorySinkFixture(UpdateInventorySink):
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def get_reference_data(self, stream, fields=None):
        return [{"id": 42, "sku": "TEST-SKU", "stock_quantity": 10}]


class TestUpdateInventory(unittest.TestCase):
    def test_stock_operations(self):
        cases = [
            ("subtract", 2, 8, True),
            ("subtract", 10, 0, False),
            ("set", 2, 2, True),
            ("add", 2, 12, True),
        ]
        for operation, quantity, expected_stock, expected_in_stock in cases:
            with self.subTest(operation=operation, quantity=quantity):
                sink = InventorySinkFixture()
                payload = sink.preprocess_record(
                    {"sku": "TEST-SKU", "operation": operation, "quantity": quantity},
                    {},
                )

                self.assertEqual(payload["stock_quantity"], expected_stock)
                self.assertIs(payload["in_stock"], expected_in_stock)
