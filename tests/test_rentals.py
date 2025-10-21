import unittest
from vehicle_rental_system.rentals.rental import rent_vehicle, return_vehicle
from vehicle_rental_system.customers.customer import Customer, add_customer
from vehicle_rental_system.vehicles.vehicle import Vehicle, add_vehicle

class TestRentals(unittest.TestCase):

    def setUp(self):
        self.database = {"customers": [], "vehicles": [], "rentals": []}
        self.customer = Customer("Test Customer", "test@example.com")
        add_customer(self.database, self.customer)
        self.vehicle = Vehicle("Test Make", "Test Model", 2023, 100.0)
        add_vehicle(self.database, self.vehicle)

    def test_rent_vehicle(self):
        rental = rent_vehicle(self.database, self.customer.id, self.vehicle.id)
        self.assertEqual(len(self.database["rentals"]), 1)
        self.assertFalse(self.database["vehicles"][0]["available"])

    def test_return_vehicle(self):
        rental = rent_vehicle(self.database, self.customer.id, self.vehicle.id)
        return_vehicle(self.database, rental.id)
        self.assertTrue(self.database["vehicles"][0]["available"])
        self.assertIsNotNone(self.database["rentals"][0]["end_date"])

if __name__ == '__main__':
    unittest.main()
