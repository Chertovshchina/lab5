from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

def main():
    car = Car("Toyota", "Camry", 2020, 4)
    truck = Truck("Volvo", "FH16", 2019, 20)
    moto = Motorcycle("Yamaha", "MT-07", 2021, False)

    car.accelerate(60)
    truck.accelerate(50)
    moto.accelerate(90)

    vehicles = [car, truck, moto]

    for vehicle in vehicles:
        print(vehicle.move())
        print(vehicle.get_info())
        print("-" * 40)

if __name__ == "__main__":
    main()
