import uuid

class Customer:
    def __init__(self, name, email):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

def add_customer(database, customer):
    database["customers"].append(customer.to_dict())

def view_customers(database):
    return database["customers"]
