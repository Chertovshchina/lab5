from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from garage import Garage

def main():
    garage = Garage()

    car1 = Car("Toyota", "Camry", 2020, 4)
    car2 = Car("Toyota", "RAV4", 2022, 5)
    truck = Truck("Volvo", "FH16", 2019, 20)
    moto = Motorcycle("Yamaha", "MT-07", 2021, False)

    car1.accelerate(60)
    truck.accelerate(50)

    garage.add_vehicle(car1)
    garage.add_vehicle(car2)
    garage.add_vehicle(truck)
    garage.add_vehicle(moto)

    print("Все транспортные средства в гараже:")
    garage.show_all()

    print("\nПоиск по марке 'Toyota':")
    found = garage.find_by_brand("Toyota")
    for item in found:
        print(item.get_info())

    garage.remove_vehicle(truck)
    print("\nПосле удаления грузовика:")
    garage.show_all()

if __name__ == "__main__":
    main()
