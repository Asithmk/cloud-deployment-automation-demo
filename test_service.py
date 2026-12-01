import unittest

from src.service import UsageRecord, customer_report, summarise_usage


class UsageServiceTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            UsageRecord("customer-a", 120, 10.5),
            UsageRecord("customer-b", 80, 5.0),
            UsageRecord("customer-a", 30, 2.5),
        ]

    def test_summarise_usage(self):
        self.assertEqual(
            summarise_usage(self.records),
            {"customers": 2, "total_requests": 230, "total_storage_mb": 18.0},
        )

    def test_empty_usage(self):
        self.assertEqual(
            summarise_usage([]),
            {"customers": 0, "total_requests": 0, "total_storage_mb": 0.0},
        )

    def test_rejects_negative_usage(self):
        with self.assertRaises(ValueError):
            summarise_usage([UsageRecord("customer-a", -1, 1.0)])

    def test_customer_report_isolated(self):
        self.assertEqual(
            customer_report(self.records, "customer-a"),
            {"customer_id": "customer-a", "requests": 150, "storage_mb": 13.0},
        )
        self.assertEqual(
            customer_report(self.records, "customer-b"),
            {"customer_id": "customer-b", "requests": 80, "storage_mb": 5.0},
        )


if __name__ == "__main__":
    unittest.main()
