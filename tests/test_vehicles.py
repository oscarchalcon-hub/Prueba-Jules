import unittest
from vehicle_rental_system.vehicles.vehicle import Vehicle, add_vehicle, view_vehicles

class TestVehicles(unittest.TestCase):

    def setUp(self):
        self.database = {"customers": [], "vehicles": [], "rentals": []}

    def test_add_vehicle(self):
        vehicle = Vehicle("Toyota", "Corolla", 2022, 50.0)
        add_vehicle(self.database, vehicle)
        self.assertEqual(len(self.database["vehicles"]), 1)
        self.assertEqual(self.database["vehicles"][0]["make"], "Toyota")

    def test_view_vehicles(self):
        vehicle = Vehicle("Honda", "Civic", 2023, 60.0)
        add_vehicle(self.database, vehicle)
        vehicles = view_vehicles(self.database)
        self.assertEqual(len(vehicles), 1)
        self.assertEqual(vehicles[0]["make"], "Honda")

if __name__ == '__main__':
    unittest.main()
