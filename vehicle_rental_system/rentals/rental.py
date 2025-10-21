import uuid
from datetime import date

class Rental:
    def __init__(self, customer_id, vehicle_id):
        self.id = str(uuid.uuid4())
        self.customer_id = customer_id
        self.vehicle_id = vehicle_id
        self.start_date = date.today().isoformat()
        self.end_date = None

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "vehicle_id": self.vehicle_id,
            "start_date": self.start_date,
            "end_date": self.end_date
        }

def rent_vehicle(database, customer_id, vehicle_id):
    rental = Rental(customer_id, vehicle_id)
    database["rentals"].append(rental.to_dict())
    for vehicle in database["vehicles"]:
        if vehicle["id"] == vehicle_id:
            vehicle["available"] = False
            break
    return rental

def return_vehicle(database, rental_id):
    for rental in database["rentals"]:
        if rental["id"] == rental_id:
            rental["end_date"] = date.today().isoformat()
            for vehicle in database["vehicles"]:
                if vehicle["id"] == rental["vehicle_id"]:
                    vehicle["available"] = True
                    break
            return rental
