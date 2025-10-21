import unittest
import json
from vehicle_rental_system.customers.customer import Customer, add_customer, view_customers

class TestCustomers(unittest.TestCase):

    def setUp(self):
        self.database = {"customers": [], "vehicles": [], "rentals": []}

    def test_add_customer(self):
        customer = Customer("John Doe", "john.doe@example.com")
        add_customer(self.database, customer)
        self.assertEqual(len(self.database["customers"]), 1)
        self.assertEqual(self.database["customers"][0]["name"], "John Doe")

    def test_view_customers(self):
        customer = Customer("Jane Doe", "jane.doe@example.com")
        add_customer(self.database, customer)
        customers = view_customers(self.database)
        self.assertEqual(len(customers), 1)
        self.assertEqual(customers[0]["name"], "Jane Doe")

if __name__ == '__main__':
    unittest.main()
