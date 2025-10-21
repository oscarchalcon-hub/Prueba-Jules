import uuid

class Vehicle:
    def __init__(self, make, model, year, price_per_day):
        self.id = str(uuid.uuid4())
        self.make = make
        self.model = model
        self.year = year
        self.price_per_day = price_per_day
        self.available = True

    def to_dict(self):
        return {
            "id": self.id,
            "make": self.make,
            "model": self.model,
            "year": self.year,
            "price_per_day": self.price_per_day,
            "available": self.available
        }

def add_vehicle(database, vehicle):
    database["vehicles"].append(vehicle.to_dict())

def view_vehicles(database):
    return [vehicle for vehicle in database["vehicles"] if vehicle["available"]]
