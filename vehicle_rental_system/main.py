import json
from customers.customer import Customer, add_customer, view_customers
from vehicles.vehicle import Vehicle, add_vehicle, view_vehicles
from rentals.rental import rent_vehicle, return_vehicle

DATABASE_FILE = "vehicle_rental_system/database/database.json"

def load_database():
    try:
        with open(DATABASE_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"customers": [], "vehicles": [], "rentals": []}

def save_database(data):
    with open(DATABASE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def main():
    database = load_database()

    while True:
        print("\nVehicle Rental System")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Add Vehicle")
        print("4. View Available Vehicles")
        print("5. Rent a Vehicle")
        print("6. Return a Vehicle")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter customer name: ")
            email = input("Enter customer email: ")
            customer = Customer(name, email)
            add_customer(database, customer)
            save_database(database)
            print("Customer added successfully.")
        elif choice == "2":
            customers = view_customers(database)
            for customer in customers:
                print(customer)
        elif choice == "3":
            make = input("Enter vehicle make: ")
            model = input("Enter vehicle model: ")
            year = int(input("Enter vehicle year: "))
            price_per_day = float(input("Enter price per day: "))
            vehicle = Vehicle(make, model, year, price_per_day)
            add_vehicle(database, vehicle)
            save_database(database)
            print("Vehicle added successfully.")
        elif choice == "4":
            vehicles = view_vehicles(database)
            for vehicle in vehicles:
                print(vehicle)
        elif choice == "5":
            customer_id = input("Enter customer ID: ")
            vehicle_id = input("Enter vehicle ID: ")
            rental = rent_vehicle(database, customer_id, vehicle_id)
            save_database(database)
            print(f"Vehicle rented successfully. Rental ID: {rental.id}")
        elif choice == "6":
            rental_id = input("Enter rental ID: ")
            rental = return_vehicle(database, rental_id)
            save_database(database)
            print("Vehicle returned successfully.")
        elif choice == "7":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
