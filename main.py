from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from models.electric_car import ElectricCar
from garage import Garage


def main():
    car = Car("Toyota", "Camry", 2020, 4)
    truck = Truck("Volvo", "FH16", 2019, 20)
    moto = Motorcycle("Yamaha", "MT-07", 2021, False)
    ev = ElectricCar("Tesla", "Model 3", 2023, 75, 88)

    car.accelerate(60)
    truck.accelerate(50)
    moto.accelerate(90)
    ev.accelerate(80)

    # 1. Проверка в общем списке vehicles без проверок типа
    vehicles = [car, truck, moto, ev]
    print("--- Движение всех транспортных средств ---")
    for vehicle in vehicles:
        print(vehicle.move())

    # 2. Проверка в Garage без изменения кода самого класса Garage
    garage = Garage()
    for vehicle in vehicles:
        garage.add_vehicle(vehicle)

    print("\n--- Содержимое гаража ---")
    garage.show_all()


if __name__ == "__main__":
    main()
